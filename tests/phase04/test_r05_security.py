"""R05 synthetic defensive HTTP target; no external services or real credentials."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import hmac
import http.client
import json
import threading
import unittest


def unique_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("duplicate key")
        value[key] = item
    return value


def invalid_number(value):
    raise ValueError("non-JSON number")


class SecurityTargets(unittest.TestCase):
    def setUp(self):
        state = self.state = {("t1", "1"): ("u1", "original"),
                              ("t2", "2"): ("u2", "other")}
        logs = self.events = []
        # Synthetic session lookup only; not a production authentication implementation.
        self.tokens = {"u1": "SYNTHETIC_CSRF_1", "u2": "SYNTHETIC_CSRF_2"}
        sessions = {"session=TEST_A": ("t1", "u1", self.tokens["u1"]),
                    "session=TEST_B": ("t2", "u2", self.tokens["u2"])}
        lock = threading.Lock()

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                # Never use raw URL, headers, bodies or user supplied values in logs.
                pass

            def finish_request(self, code, reason):
                logs.append({"method": self.command, "route": "profile",
                             "status": code, "reason": reason})
                body = json.dumps({"result": "ok" if code == 200 else "rejected"}).encode()
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def do_GET(self):
                self.finish_request(405, "method")

            def do_POST(self):
                # Drain a bounded body before any early rejection so the socket
                # closes cleanly instead of resetting while the client reads.
                raw_length = self.headers.get("Content-Length", "")
                if not raw_length.isascii() or not raw_length.isdecimal():
                    return self.finish_request(400, "input")
                length = int(raw_length)
                if length > 4096:
                    return self.finish_request(413, "size")
                raw_body = self.rfile.read(length)
                session = sessions.get(self.headers.get("Cookie"))
                if session is None:
                    return self.finish_request(401, "session")
                tenant, actor, csrf = session
                supplied = self.headers.get("X-CSRF-Token", "").encode("latin1")
                if not hmac.compare_digest(supplied, csrf.encode("ascii")):
                    return self.finish_request(403, "csrf")
                if self.path not in ("/profiles/1", "/profiles/2"):
                    return self.finish_request(404, "object")
                if self.headers.get("Content-Type") != "application/json":
                    return self.finish_request(415, "media")
                try:
                    if not 1 <= length <= 1024:
                        return self.finish_request(413, "size")
                    payload = json.loads(raw_body,
                                         object_pairs_hook=unique_object,
                                         parse_constant=invalid_number)
                    if (not isinstance(payload, dict) or set(payload) != {"label"}
                            or not isinstance(payload["label"], str)
                            or not 1 <= len(payload["label"]) <= 40
                            or any(ord(c) < 32 for c in payload["label"])):
                        raise ValueError("shape")
                except (ValueError, UnicodeError, RecursionError):
                    return self.finish_request(400, "input")
                # Trusted tenant and owner must match the same mutable object.
                key = (tenant, self.path.rsplit("/", 1)[-1])
                with lock:
                    prior = state.get(key)
                    if prior is None or prior[0] != actor:
                        code, reason = 404, "object"
                    else:
                        state[key] = (actor, payload["label"])
                        code, reason = 200, "updated"
                return self.finish_request(code, reason)

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.worker = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.worker.start()
        self.addCleanup(self.worker.join, 5)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def request(self, body=b'{"label":"changed"}', session="session=TEST_A",
                token="SYNTHETIC_CSRF_1", path="/profiles/1", method="POST",
                content_type="application/json"):
        headers = {"Content-Type": content_type}
        if session is not None:
            headers["Cookie"] = session
        if token is not None:
            headers["X-CSRF-Token"] = token
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=3)
        try:
            conn.request(method, path, body=body, headers=headers)
            response = conn.getresponse()
            raw = response.read()
            self.assertEqual(response.getheader("Cache-Control"), "no-store")
            self.assertEqual(json.loads(raw),
                             {"result": "ok" if response.status == 200 else "rejected"})
            return response.status, raw
        finally:
            conn.close()

    def test_authenticated_owner_and_wrong_tenant(self):
        before = dict(self.state)
        self.assertEqual(self.request(session=None)[0], 401)
        self.assertEqual(self.request(session="session=TEST_B",
                                      token=self.tokens["u2"])[0], 404)
        self.assertEqual(self.request(path="/profiles/2")[0], 404)
        self.assertEqual(self.state, before)
        self.assertEqual(self.request()[0], 200)
        self.assertEqual(self.state[("t1", "1")], ("u1", "changed"))
        self.assertEqual(self.state[("t2", "2")], before[("t2", "2")])
        print("R05_SECURITY HTTP ownership: three denied unchanged, owner allowed")

    def test_session_bound_csrf_and_safe_method(self):
        before = dict(self.state)
        for token in (None, "invalid", self.tokens["u2"]):
            self.assertEqual(self.request(token=token)[0], 403)
            self.assertEqual(self.state, before)
        self.assertEqual(self.request(method="GET")[0], 405)
        self.assertEqual(self.state, before)
        self.assertEqual(self.request()[0], 200)
        print("R05_SECURITY HTTP CSRF: three rejected, GET unchanged, valid mutation accepted")

    def test_strict_input_and_recovery(self):
        before = dict(self.state)
        invalid = (b'{"label":false}', b'{"label":""}', b'{"label":"a","label":"b"}',
                   b'{"label":"a","owner":"u2"}', b'{"label":NaN}',
                   b'{"label":', b'{"label":"\\n"}', b'[]',
                   json.dumps({"label": "a" * 41}).encode())
        for body in invalid:
            with self.subTest(size=len(body)):
                self.assertEqual(self.request(body=body)[0], 400)
                self.assertEqual(self.state, before)
        self.assertEqual(self.request(body=b"x" * 1025)[0], 413)
        self.assertEqual(self.request(content_type="text/plain")[0], 415)
        self.assertEqual(self.state, before)
        self.assertEqual(self.request(body=b'{"label":"recovered"}')[0], 200)
        self.assertEqual(self.state[("t1", "1")], ("u1", "recovered"))
        print("R05_SECURITY HTTP input: 11 rejected unchanged, valid recovery accepted")

    def test_early_rejections_drain_body_without_connection_reset(self):
        before = dict(self.state)
        for _ in range(10):
            self.assertEqual(self.request(session=None)[0], 401)
            self.assertEqual(self.request(token="invalid")[0], 403)
            self.assertEqual(self.request(content_type="text/plain")[0], 415)
        self.assertEqual(self.request(body=b"x" * 1025)[0], 413)
        self.assertEqual(self.state, before)
        self.assertEqual(self.request()[0], 200)
        print("R08_FOLLOWUP early rejections drain body without connection reset")

    def test_secret_safe_diagnostics(self):
        marker = "SYNTHETIC_PRIVATE_MARKER_719"
        before = dict(self.state)
        status, body = self.request(body=json.dumps({"label": "x", "private": marker}).encode())
        self.assertEqual(status, 400)
        self.assertNotIn(marker.encode(), body)
        self.assertEqual(self.request(token=marker)[0], 403)
        self.assertEqual(self.request(path="/profiles/" + marker)[0], 404)
        self.assertEqual(self.state, before)
        raw = json.dumps(self.events)
        for value in (marker, "TEST_A", self.tokens["u1"]):
            self.assertNotIn(value, raw)
        self.assertEqual([event["reason"] for event in self.events], ["input", "csrf", "object"])
        self.assertTrue(all(set(e) == {"method", "route", "status", "reason"}
                            for e in self.events))
        print("R05_SECURITY HTTP logs: three safe reasons, no synthetic credentials or private marker")
