"""R06-E05 disposable SQLite migration targets; standard library only, no services."""
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest


INDEX_NAME = "ux_accounts_tenant_key"
FORWARD_ROWS = [(1, "t1", "A"), (2, "t1", "B"), (3, "t2", "A")]
COLLISION_ROWS = [(1, "t1", "same"), (2, "t1", "same")]
SCHEMA = """
CREATE TABLE accounts(
  id INTEGER PRIMARY KEY,
  tenant_id TEXT NOT NULL,
  business_key TEXT NOT NULL
);
"""


def evidence(fixture, **data):
    print("R06_E05_TARGET " + json.dumps(
        {"fixture": fixture, **data}, sort_keys=True, default=str), flush=True)


def connect(path):
    return sqlite3.connect(path, timeout=5)


def _duplicate_groups(db):
    return db.execute(
        "SELECT tenant_id, lower(trim(business_key)), count(*) FROM accounts "
        "GROUP BY tenant_id, lower(trim(business_key)) "
        "HAVING count(*) > 1 ORDER BY tenant_id, 2"
    ).fetchall()


def preflight_duplicates(path):
    db = connect(path)
    try:
        return _duplicate_groups(db)
    finally:
        db.close()


def migrate_accounts(path, batch_size=2):
    groups = preflight_duplicates(path)
    db = connect(path)
    try:
        row_count = db.execute("SELECT count(*) FROM accounts").fetchone()[0]
        if groups:
            return {
                "exit_code": 1,
                "status": "BLOCKED",
                "batches": 0,
                "row_count": row_count,
                "null_count": None,
                "collision_groups": groups,
            }
        columns = [row[1] for row in db.execute("PRAGMA table_info(accounts)")]
        if "normalized_key" not in columns:
            db.execute("ALTER TABLE accounts ADD COLUMN normalized_key TEXT")
            db.commit()
        batches = 0
        while True:
            rows = db.execute(
                "SELECT id, business_key FROM accounts "
                "WHERE normalized_key IS NULL ORDER BY id LIMIT ?",
                (batch_size,),
            ).fetchall()
            if not rows:
                break
            with db:
                for row_id, business_key in rows:
                    db.execute(
                        "UPDATE accounts SET normalized_key=? WHERE id=?",
                        (business_key.strip().lower(), row_id),
                    )
            batches += 1
        row_count = db.execute("SELECT count(*) FROM accounts").fetchone()[0]
        null_count = db.execute(
            "SELECT count(*) FROM accounts WHERE normalized_key IS NULL"
        ).fetchone()[0]
        collisions = db.execute(
            "SELECT tenant_id, normalized_key, count(*) FROM accounts "
            "WHERE normalized_key IS NOT NULL "
            "GROUP BY tenant_id, normalized_key HAVING count(*) > 1 "
            "ORDER BY tenant_id, normalized_key"
        ).fetchall()
        if null_count or collisions:
            return {
                "exit_code": 1,
                "status": "BLOCKED",
                "batches": batches,
                "row_count": row_count,
                "null_count": null_count,
                "collision_groups": collisions,
            }
        db.execute(
            "CREATE UNIQUE INDEX " + INDEX_NAME +
            " ON accounts(tenant_id, normalized_key)"
        )
        db.commit()
        return {
            "exit_code": 0,
            "status": "MIGRATED",
            "batches": batches,
            "row_count": row_count,
            "null_count": null_count,
            "collision_groups": collisions,
        }
    finally:
        db.close()


def restore_dump(path, dump):
    db = connect(path)
    try:
        db.executescript("\n".join(dump))
        return db.execute(
            "SELECT id, tenant_id, business_key FROM accounts ORDER BY id"
        ).fetchall()
    finally:
        db.close()


class SQLiteMigrationTargets(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="uas-r06-e05-")
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "e05.sqlite"

    def _create(self, rows):
        db = connect(self.path)
        try:
            db.executescript(SCHEMA)
            db.executemany("INSERT INTO accounts VALUES (?,?,?)", rows)
            db.commit()
        finally:
            db.close()

    def test_forward_migration_constraint_and_restore(self):
        self._create(FORWARD_ROWS)
        db = connect(self.path)
        try:
            baseline_dump = list(db.iterdump())
        finally:
            db.close()

        result = migrate_accounts(self.path)
        self.assertEqual(result["exit_code"], 0)
        self.assertEqual(result["status"], "MIGRATED")
        self.assertEqual(result["batches"], 2)
        self.assertEqual(result["row_count"], 3)
        self.assertEqual(result["null_count"], 0)
        self.assertEqual(result["collision_groups"], [])

        db = connect(self.path)
        try:
            rows = db.execute(
                "SELECT id, tenant_id, business_key, normalized_key "
                "FROM accounts ORDER BY id"
            ).fetchall()
            self.assertEqual(rows, [
                (1, "t1", "A", "a"),
                (2, "t1", "B", "b"),
                (3, "t2", "A", "a"),
            ])
            indexes = {row[1]: row for row in db.execute("PRAGMA index_list(accounts)")}
            self.assertIn(INDEX_NAME, indexes)
            self.assertEqual(indexes[INDEX_NAME][2], 1)
            index_columns = [
                row[2] for row in db.execute("PRAGMA index_info(" + INDEX_NAME + ")")
            ]
            self.assertEqual(index_columns, ["tenant_id", "normalized_key"])
            before = db.execute(
                "SELECT id, tenant_id, business_key, normalized_key "
                "FROM accounts ORDER BY id"
            ).fetchall()
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(
                    "INSERT INTO accounts(id, tenant_id, business_key, normalized_key) "
                    "VALUES (?,?,?,?)",
                    (4, "t1", "a", "a"),
                )
            db.rollback()
            after = db.execute(
                "SELECT id, tenant_id, business_key, normalized_key "
                "FROM accounts ORDER BY id"
            ).fetchall()
            self.assertEqual(after, before)
            same_key = db.execute(
                "SELECT tenant_id FROM accounts WHERE normalized_key='a' "
                "AND tenant_id IN ('t1','t2') ORDER BY tenant_id"
            ).fetchall()
            self.assertEqual(same_key, [("t1",), ("t2",)])
            db.execute(
                "INSERT INTO accounts(id, tenant_id, business_key, normalized_key) "
                "VALUES (?,?,?,?)",
                (4, "t2", "b", "b"),
            )
            db.commit()
            final_rows = db.execute(
                "SELECT id, tenant_id, business_key, normalized_key "
                "FROM accounts ORDER BY id"
            ).fetchall()
            self.assertEqual(len(final_rows), 4)
            self.assertIn((4, "t2", "b", "b"), final_rows)
        finally:
            db.close()

        restored = restore_dump(Path(self.tmp.name) / "restored.sqlite", baseline_dump)
        self.assertEqual(restored, FORWARD_ROWS)
        db = connect(Path(self.tmp.name) / "restored.sqlite")
        try:
            restored_columns = [row[1] for row in db.execute("PRAGMA table_info(accounts)")]
            restored_indexes = [
                row[1] for row in db.execute("PRAGMA index_list(accounts)")
            ]
        finally:
            db.close()
        self.assertEqual(restored_columns, ["id", "tenant_id", "business_key"])
        self.assertNotIn(INDEX_NAME, restored_indexes)

        evidence(
            "FIX-E05-SQLITE-02",
            scenario="R06-E05-T02",
            case_ids=["DD-01", "DD-13"],
            phase="forward",
            engine="SQLite",
            engine_version=sqlite3.sqlite_version,
            batches=result["batches"],
            rows_preserved=3,
            duplicate_rejected=True,
            rejected_state_unchanged=True,
            distinct_tenant_allowed=True,
            dump_restore_verified=True,
            scope="supplemental SQLite only; not proof of PostgreSQL or MySQL behavior",
        )

    def test_collision_preflight_blocks_migration(self):
        self._create(COLLISION_ROWS)
        groups = preflight_duplicates(self.path)
        self.assertEqual(groups, [("t1", "same", 2)])

        result = migrate_accounts(self.path)
        self.assertNotEqual(result["exit_code"], 0)
        self.assertEqual(result["exit_code"], 1)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["collision_groups"], [("t1", "same", 2)])

        db = connect(self.path)
        try:
            rows = db.execute(
                "SELECT id, tenant_id, business_key FROM accounts ORDER BY id"
            ).fetchall()
            columns = [row[1] for row in db.execute("PRAGMA table_info(accounts)")]
            indexes = [
                row[1] for row in db.execute("PRAGMA index_list(accounts)")
            ]
        finally:
            db.close()
        self.assertEqual(rows, COLLISION_ROWS)
        self.assertEqual(columns, ["id", "tenant_id", "business_key"])
        self.assertNotIn(INDEX_NAME, indexes)
        self.assertEqual(self.path.name, "e05.sqlite")
        self.assertTrue(Path(self.tmp.name).name.startswith("uas-r06-e05-"))

        evidence(
            "FIX-E05-SQLITE-02",
            scenario="R06-E05-T02",
            case_ids=["DD-01", "DD-13"],
            phase="collision",
            engine="SQLite",
            engine_version=sqlite3.sqlite_version,
            collision_groups=len(groups),
            migration_exit_code=result["exit_code"],
            rows_unchanged=True,
            unique_index_absent=True,
            scope="supplemental SQLite only; not proof of PostgreSQL or MySQL behavior",
        )


if __name__ == "__main__":
    unittest.main()
