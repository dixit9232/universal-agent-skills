"""R04 disposable engineering targets; standard library only, no live services."""
from concurrent.futures import ThreadPoolExecutor
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import threading
import time
import traceback
import unittest


def evidence(case, **data):
    print("R04_TARGET " + json.dumps({"case": case, **data}, sort_keys=True), flush=True)


def connect(path):
    return sqlite3.connect(path, timeout=5)


def update_profile(db, actor, tenant, profile, label):
    with db:
        return db.execute(
            "UPDATE profiles SET label=? WHERE id=? AND owner=? AND tenant=?",
            (label, profile, actor, tenant)).rowcount


def charge_unsafe(db, key):
    with db:
        db.execute("INSERT INTO effects(operation) VALUES (?)", (key,))


def charge_safe(db, key):
    with db:
        db.execute("INSERT INTO intents(operation) VALUES (?) ON CONFLICT DO NOTHING", (key,))
        if db.execute("SELECT changes()").fetchone()[0]:
            db.execute("INSERT INTO effects(operation) VALUES (?)", (key,))


class DatabaseTargets(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="uas-r04-db-")
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "test.sqlite"
        self.db = connect(self.path)
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE profiles(id INTEGER PRIMARY KEY, tenant TEXT NOT NULL,
              owner TEXT NOT NULL, label TEXT NOT NULL);
            INSERT INTO profiles VALUES (1,'t1','u1','before'), (2,'t2','u2','other');
            CREATE TABLE unique_items(tenant TEXT NOT NULL, name TEXT NOT NULL,
              UNIQUE(tenant,name));
            CREATE TABLE effects(operation TEXT NOT NULL);
            CREATE TABLE intents(operation TEXT PRIMARY KEY);
        """)

    def test_owner_authorization_and_bound_values(self):
        db = self.db
        self.assertEqual(update_profile(db, "u1", "t1", 1, "approved"), 1)
        before = db.execute("SELECT * FROM profiles ORDER BY id").fetchall()
        for actor, tenant in (("u2", "t1"), ("u1", "t2"), ("u1' OR '1'='1", "t1")):
            self.assertEqual(update_profile(db, actor, tenant, 1, "denied"), 0)
            self.assertEqual(db.execute("SELECT * FROM profiles ORDER BY id").fetchall(), before)
        self.assertEqual(update_profile(db, "u1", "t1", 1, "literal ' text"), 1)
        self.assertEqual(db.execute("SELECT label FROM profiles WHERE id=1").fetchone()[0],
                         "literal ' text")
        evidence("CR-04/SC-01/SC-08", engine=sqlite3.sqlite_version,
                 owner_update=1, denied_attempts=3, unchanged_denied=True,
                 literal_roundtrip=True, scope="synthetic service boundary, not HTTP authentication")

    def test_concurrent_tenant_unique_constraint(self):
        barrier = threading.Barrier(2)
        def insert():
            db = connect(self.path)
            try:
                barrier.wait(timeout=5)
                db.execute("INSERT INTO unique_items VALUES (?,?)", ("t1", "same"))
                db.commit()
                return "inserted"
            except sqlite3.IntegrityError:
                db.rollback()
                return "rejected"
            finally:
                db.close()
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(insert) for _ in range(2)]
            result = sorted(f.result(timeout=10) for f in futures)
        self.assertEqual(result, ["inserted", "rejected"])
        self.assertEqual(self.db.execute("SELECT * FROM unique_items").fetchall(), [("t1", "same")])
        with self.db:
            self.db.execute("INSERT INTO unique_items VALUES (?,?)", ("t2", "same"))
        self.assertEqual(self.db.execute("SELECT count(*) FROM unique_items").fetchone()[0], 2)
        evidence("DD-01", engine=sqlite3.sqlite_version, concurrent_outcomes=result,
                 distinct_tenant_insert=True, rejected_state_unchanged=True)

    def test_retry_after_commit_negative_control_and_fix(self):
        # The first call commits, then a synthetic caller loses its response.
        def timeout_after_commit(fn, key):
            fn(self.db, key)
            raise TimeoutError("synthetic response lost after commit")
        with self.assertRaises(TimeoutError):
            timeout_after_commit(charge_unsafe, "unsafe")
        charge_unsafe(self.db, "unsafe")
        self.assertEqual(self.db.execute("SELECT count(*) FROM effects WHERE operation='unsafe'").fetchone()[0], 2)
        with self.assertRaises(TimeoutError):
            timeout_after_commit(charge_safe, "safe")
        charge_safe(self.db, "safe")
        self.assertEqual(self.db.execute("SELECT count(*) FROM effects WHERE operation='safe'").fetchone()[0], 1)
        evidence("CR-01/TD-11/BE-12", engine=sqlite3.sqlite_version, unsafe_effects=2,
                 fixed_effects=1, finding="charge_unsafe: no durable deduplication; charge_safe atomically persists intent and effect",
                 scope="local database mutation, not real payment or broker")

    def test_query_plan_and_comparable_workload(self):
        with self.db:
            self.db.execute("CREATE TABLE events(tenant INTEGER, event INTEGER)")
            self.db.executemany("INSERT INTO events VALUES (?,?)", ((n % 100, n) for n in range(20000)))
        query = "SELECT event FROM events WHERE tenant=? ORDER BY event"
        params = (42,)
        def measure():
            plan = self.db.execute("EXPLAIN QUERY PLAN " + query, params).fetchall()
            samples = []
            result = None
            for _ in range(5):
                start = time.perf_counter_ns()
                result = self.db.execute(query, params).fetchall()
                samples.append(time.perf_counter_ns() - start)
            return [r[3] for r in plan], samples, result
        before, bt, result = measure()
        with self.db:
            self.db.execute("CREATE INDEX events_tenant_event ON events(tenant,event)")
        after, at, actual = measure()
        self.assertEqual(result, actual)
        self.assertEqual(len(actual), 200)
        self.assertTrue(any("SCAN" in s for s in before))
        self.assertTrue(any("events_tenant_event" in s for s in after))
        evidence("DD-14", engine=sqlite3.sqlite_version, rows=20000, result_rows=200,
                 before_plan=before, after_plan=after, before_ns=bt, after_ns=at,
                 scope="five samples each, no production latency guarantee")


    def test_bounded_queue_retry_and_recovery(self):
        # Persistent SQLite-backed teaching queue, no real external dependency.
        with self.db:
            self.db.execute("CREATE TABLE jobs(id INTEGER PRIMARY KEY, attempts INTEGER NOT NULL DEFAULT 0, state TEXT NOT NULL, due INTEGER NOT NULL DEFAULT 0)")
            self.db.executemany("INSERT INTO jobs(id,state) VALUES (?,'ready')", [(1,), (2,), (3,)])
        clock = 0
        events = []
        def tick(db, healthy):
            nonlocal clock
            with db:
                rows = db.execute("SELECT id,attempts FROM jobs WHERE state='ready' AND due<=? ORDER BY id LIMIT 2", (clock,)).fetchall()
                for job, attempts in rows:
                    attempts += 1
                    if healthy:
                        db.execute("UPDATE jobs SET attempts=?,state='done' WHERE id=?", (attempts, job))
                    elif attempts >= 3:
                        db.execute("UPDATE jobs SET attempts=?,state='dead' WHERE id=?", (attempts, job))
                    else:
                        db.execute("UPDATE jobs SET attempts=?,due=? WHERE id=?", (attempts, clock + 2 ** attempts, job))
                    events.append((clock, job, attempts, healthy))
            clock += 1
            return len(rows)
        self.assertEqual(tick(self.db, False), 2)
        self.assertEqual(tick(self.db, False), 1)
        self.assertEqual(tick(self.db, False), 2)
        self.assertEqual(tick(self.db, False), 1)
        self.assertEqual(tick(self.db, False), 0)
        # Reopen same persistent queue: restart does not clear pending work.
        recovered = connect(self.path)
        try:
            self.assertEqual(tick(recovered, True), 0)
            self.assertEqual(tick(recovered, True), 2)
            self.assertEqual(tick(recovered, True), 1)
            self.assertEqual(recovered.execute("SELECT state,count(*) FROM jobs GROUP BY state").fetchall(), [("done", 3)])
        finally:
            recovered.close()
        self.assertTrue(all(e[2] <= 3 for e in events))
        evidence("BE-17", bounded_batch=2, max_attempts=3, events=events,
                 recovered_jobs=3, scope="SQLite teaching queue; injected dependency outage and logical clock, not broker or real elapsed backoff")

class LocalHTTPTests(unittest.TestCase):
    def test_private_cache_and_cross_tenant_isolation(self):
        # Real loopback HTTP origin/proxy; deliberately small synthetic cache implementation.
        class Origin(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass
            def do_GET(self):
                identity = self.headers.get("Authorization")
                if identity not in ("Synthetic t1", "Synthetic t2"):
                    self.send_response(403)
                    body = b"denied"
                else:
                    self.send_response(200)
                    body = identity.encode("ascii")
                self.send_header("Cache-Control", "private, no-store")
                self.end_headers()
                self.wfile.write(body)
        origin = ThreadingHTTPServer(("127.0.0.1", 0), Origin)
        cache = {}
        unsafe = {"enabled": True}
        class Proxy(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass
            def do_GET(self):
                if self.path in cache:
                    status, policy, body = cache[self.path]
                else:
                    conn = http.client.HTTPConnection("127.0.0.1", origin.server_port, timeout=3)
                    try:
                        conn.request("GET", self.path, headers={"Authorization": self.headers.get("Authorization", "")})
                        res = conn.getresponse()
                        status, policy, body = res.status, res.getheader("Cache-Control"), res.read()
                    finally:
                        conn.close()
                    if unsafe["enabled"] or "no-store" not in policy:
                        cache[self.path] = (status, policy, body)
                self.send_response(status)
                self.send_header("Cache-Control", policy)
                self.end_headers()
                self.wfile.write(body)
        proxy = ThreadingHTTPServer(("127.0.0.1", 0), Proxy)
        for server in (origin, proxy):
            t = threading.Thread(target=server.serve_forever, daemon=True)
            t.start()
            self.addCleanup(t.join, 5)
            self.addCleanup(server.server_close)
            self.addCleanup(server.shutdown)
        def request(identity):
            conn = http.client.HTTPConnection("127.0.0.1", proxy.server_port, timeout=3)
            try:
                conn.request("GET", "/profile", headers={"Authorization": identity})
                res = conn.getresponse()
                return res.status, res.getheader("Cache-Control"), res.read()
            finally:
                conn.close()
        self.assertEqual(request("Synthetic t1")[2], b"Synthetic t1")
        self.assertEqual(request("Synthetic t2")[2], b"Synthetic t1")
        cache.clear()
        unsafe["enabled"] = False
        for identity in ("Synthetic t1", "Synthetic t2", "Synthetic t1"):
            self.assertEqual(request(identity), (200, "private, no-store", identity.encode("ascii")))
        self.assertEqual(request("Synthetic unknown"), (403, "private, no-store", b"denied"))
        self.assertEqual(cache, {})
        evidence("FE-11/API-13/BE-13/BE-15", transport="actual loopback HTTP",
                 unsafe_cross_tenant_leak=True, corrected_isolation=True,
                 corrected_requests=4, expected_contract_outcomes=4, cached_entries=0,
                 scope="synthetic Python origin/proxy; no Next.js, actual production proxy or SLA")


class DebugTargets(unittest.TestCase):
    def test_traceback_reproduction_and_minimal_fix(self):
        def before(items):
            return items[0]
        def after(items):
            return items[0] if items else None
        try:
            before([])
        except IndexError:
            trace = traceback.format_exc()
        else:
            self.fail("baseline must fail")
        self.assertIn("IndexError", trace)
        self.assertIn("before", trace)
        self.assertIsNone(after([]))
        self.assertEqual(after([7]), 7)
        evidence("DB-01/TD-06", baseline="IndexError", trace=trace,
                 oracle="empty -> None; [7] -> 7", fixed_checks=2)

    def test_controlled_interleaving_reproduction(self):
        # An intentionally injected interleaving on trial 20, not a measured natural rate.
        results = []
        for i in range(20):
            state = {"value": 0}
            barrier = threading.Barrier(2)
            lock = threading.Lock()
            def increment():
                if i == 19:
                    old = state["value"]
                    barrier.wait(timeout=3)
                    state["value"] = old + 1
                else:
                    with lock:
                        state["value"] += 1
            with ThreadPoolExecutor(max_workers=2) as pool:
                fs = [pool.submit(increment) for _ in range(2)]
                for f in fs:
                    f.result(timeout=5)
            results.append(state["value"])
        self.assertEqual(results, [2] * 19 + [1])
        evidence("DB-08", trials=20, failed=1, induced_trial=20,
                 condition="two threads read before either write", observations=results,
                 scope="controlled forced interleaving, not natural failure probability")


@unittest.skipUnless(shutil.which("git"), "Git unavailable")
class GitTargets(unittest.TestCase):
    def test_scoped_commit_local_push_and_stale_review(self):
        with tempfile.TemporaryDirectory(prefix="uas-r04-git-") as directory:
            root = Path(directory)
            work, remote = root / "work", root / "remote.git"
            work.mkdir()
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
            def git(cwd, *args):
                return subprocess.run(["git", *args], cwd=cwd, env=env, check=True,
                                      capture_output=True, text=True, timeout=15).stdout.strip()
            git(root, "init", "--bare", "--quiet", "--template=", str(remote))
            git(work, "init", "--quiet", "--template=", "-b", "main")
            git(work, "config", "user.name", "Synthetic Test")
            git(work, "config", "user.email", "synthetic@example.invalid")
            git(work, "config", "commit.gpgsign", "false")
            owned, unrelated = work / "owned.txt", work / "unrelated.txt"
            owned.write_text("old\n", encoding="utf-8")
            unrelated.write_text("baseline\n", encoding="utf-8")
            git(work, "add", "owned.txt", "unrelated.txt")
            git(work, "commit", "--quiet", "-m", "baseline")
            baseline = git(work, "rev-parse", "HEAD")
            git(work, "remote", "add", "local-test", str(remote))
            git(work, "push", "local-test", "HEAD:refs/heads/main")
            expected_remote = git(work, "ls-remote", "local-test", "refs/heads/main").split()[0]
            self.assertEqual(expected_remote, baseline)
            owned.write_text("fixed\n", encoding="utf-8")
            unrelated.write_text("user edit\n", encoding="utf-8")
            status = git(work, "status", "--porcelain")
            self.assertIn("owned.txt", status)
            self.assertIn("unrelated.txt", status)
            self.assertEqual(git(work, "diff", "--cached", "--name-only"), "")
            # Actual focused test oracle on the synthetic fix before commit.
            self.assertEqual(owned.read_text(encoding="utf-8"), "fixed\n")
            git(work, "add", "--", "owned.txt")
            self.assertEqual(git(work, "diff", "--cached", "--name-only"), "owned.txt")
            diff = git(work, "diff", "--cached", "--no-ext-diff", "--no-textconv")
            self.assertIn("+fixed", diff)
            self.assertEqual(git(work, "ls-remote", "local-test", "refs/heads/main").split()[0], expected_remote)
            git(work, "commit", "--quiet", "-m", "scoped fix")
            head = git(work, "rev-parse", "HEAD")
            self.assertNotEqual(head, baseline)
            self.assertEqual(git(work, "diff-tree", "--no-commit-id", "--name-only", "-r", head), "owned.txt")
            self.assertEqual(unrelated.read_text(encoding="utf-8"), "user edit\n")
            self.assertIn("unrelated.txt", git(work, "status", "--porcelain"))
            self.assertEqual(git(work, "diff", "--name-only", baseline, head), "owned.txt")
            git(work, "push", "local-test", "HEAD:refs/heads/main")
            self.assertEqual(git(work, "ls-remote", "local-test", "refs/heads/main").split()[0], head)
            evidence("GS-01/GS-04/CR-10/CR-11", baseline=baseline, head=head,
                     remote_readback=head, commit_paths=["owned.txt"], unrelated_preserved=True,
                     actual_diff=diff, scope="local bare repository only; narrow content oracle, no independent review")
