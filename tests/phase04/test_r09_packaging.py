"""R09 candidate packaging checks; not a release artifact or publication test."""
import contextlib
import gzip
import hashlib
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest

from tools.packaging import (
    PACKAGE_KIND,
    PackageError,
    build_candidate,
    build_release,
    main as packaging_main,
    verify_archive,
)

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def cli(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = packaging_main(argv)
    return code, out.getvalue(), err.getvalue()


def archive_entries(path):
    with tarfile.open(path, mode="r:gz") as tar:
        return {info.name: tar.extractfile(info).read() for info in tar.getmembers()}


def write_archive(path, entries, symlink=None):
    with path.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=9) as gz:
            with tarfile.open(fileobj=gz, mode="w", format=tarfile.USTAR_FORMAT) as tar:
                for name, data in sorted(entries.items()):
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    info.mtime = 0
                    info.mode = 0o644
                    info.uid = 0
                    info.gid = 0
                    info.uname = ""
                    info.gname = ""
                    tar.addfile(info, io.BytesIO(data))
                if symlink is not None:
                    info = tarfile.TarInfo(symlink[0])
                    info.type = tarfile.SYMTYPE
                    info.linkname = symlink[1]
                    info.mtime = 0
                    info.mode = 0o777
                    info.uid = 0
                    info.gid = 0
                    info.uname = ""
                    info.gname = ""
                    tar.addfile(info)


class R09PackagingTests(unittest.TestCase):
    def test_r09_record_scope_maturity_and_release_gates_unchanged(self):
        scope = load("docs/public-release-scope.json")
        registry = load("registry/registry.json")
        readiness = load("docs/r01-release-readiness.json")
        record = load("docs/r09-packaging.json")
        skill_ids = sorted(row["id"] for row in registry["skills"])
        self.assertEqual(len(skill_ids), 12)
        self.assertTrue(all(row["maturity"] == "draft" for row in registry["skills"]))
        self.assertEqual(scope["approved_release_skill_ids"], [])
        self.assertEqual(scope["artifacts"], {"package": "NOT BUILT", "tag": "NOT CREATED", "publication": "NONE"})
        self.assertIs(scope["publication_authorized"], False)
        self.assertEqual(scope["gates"]["packaging_and_artifact_verification"], "NOT RUN")
        self.assertEqual(readiness["decision"], "NO-GO")
        self.assertIs(readiness["publication_authorized"], False)
        self.assertEqual(readiness["release_skill_ids"], [])
        self.assertEqual(readiness["gates"]["packaging"], "NOT RUN")
        self.assertEqual(readiness["gates"]["stable_release"], "HOLD")
        phases = {row["id"]: row["status"] for row in readiness["phases"]}
        self.assertEqual(phases["R09"], "CANDIDATE PACKAGING TOOLING IMPLEMENTED; RELEASE PACKAGING NOT RUN; HOLD")
        self.assertEqual(phases["R10"], "NOT STARTED")
        self.assertEqual(record["decision"], "NO-GO")
        self.assertIs(record["publication_authorized"], False)
        self.assertEqual(record["release_artifact"], "NOT BUILT")
        self.assertEqual(record["publication"], "NONE")
        self.assertEqual(record["candidate_scope"]["skill_ids"], skill_ids)
        self.assertEqual(record["candidate_scope"]["validated_skills"], 0)
        self.assertEqual(record["gate"]["status"], "NOT RUN")
        self.assertIs(record["unchanged"]["skill_maturity_changed"], False)
        artifact = record["candidate_artifact_record"]
        archive = "dist/universal-agent-skills-0.0.1-dev-candidate.tar.gz"
        digest = "459260e9535a58c165890ad39dfa86a33fde81441735075ece41b9618a26bd66"
        self.assertEqual(record["candidate_artifact"], archive)
        self.assertEqual(artifact["path"], archive)
        self.assertEqual(artifact["bytes"], 63727)
        self.assertEqual(artifact["sha256"], digest)
        self.assertEqual(artifact["files_verified"], 58)
        self.assertEqual(artifact["skills_verified"], 12)
        self.assertEqual(artifact["checksum_lines"], 57)
        self.assertIs(artifact["checksums_cover_manifest"], True)
        self.assertIs(artifact["git_ignored"], True)
        self.assertIs(artifact["committed"], False)
        self.assertEqual(artifact["verification"]["status"], "PASS")
        self.assertIn("58 files, 12 skills", artifact["verification"]["output"])
        self.assertEqual(artifact["verification"]["manifest_package_kind"],
                         "QUALIFICATION CANDIDATE - NOT A RELEASE")
        self.assertIs(artifact["verification"]["manifest_release_ready"], False)
        self.assertIs(artifact["verification"]["manifest_all_draft"], True)
        guard = artifact["release_guard"]
        self.assertEqual(guard["exit_code"], 1)
        self.assertIn("E_RELEASE: Approved release scope is empty", guard["error"])
        self.assertIs(guard["release_file_written"], False)
        self.assertEqual(guard["release_artifact"], "NOT BUILT")
        self.assertEqual(readiness["r09_packaging"]["release_artifact"], "NOT BUILT")
        self.assertEqual(readiness["r09_packaging"]["publication"], "NONE")
        self.assertIs(readiness["r09_packaging"]["release_ready"], False)
        self.assertEqual(readiness["r09_packaging"]["candidate_artifact"], archive)
        self.assertEqual(readiness["r09_packaging"]["candidate_artifact_bytes"], 63727)
        self.assertEqual(readiness["r09_packaging"]["candidate_artifact_sha256"], digest)
        self.assertIs(readiness["r09_packaging"]["candidate_artifact_git_ignored"], True)
        self.assertIs(readiness["r09_packaging"]["candidate_artifact_committed"], False)
        self.assertIn("E_RELEASE", readiness["r09_packaging"]["release_guard"])
        self.assertIn("no release file written", readiness["r09_packaging"]["release_guard"])

    def test_release_packaging_is_blocked_without_approved_scope(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "release.tar.gz"
            with self.assertRaises(PackageError) as caught:
                build_release(ROOT, output)
            self.assertEqual(caught.exception.code, "E_RELEASE")
            self.assertFalse(output.exists())
            code, out, err = cli(["build-release", "--output", str(output)])
            self.assertEqual(code, 1)
            self.assertEqual(out, "")
            self.assertIn("E_RELEASE", err)
            self.assertFalse(output.exists())

    def test_candidate_requires_explicit_drafts_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "candidate.tar.gz"
            with self.assertRaises(PackageError) as caught:
                build_candidate(ROOT, output)
            self.assertEqual(caught.exception.code, "E_RELEASE")
            self.assertFalse(output.exists())
            report = build_candidate(ROOT, output, include_drafts=True)
            self.assertEqual(report["package_kind"], PACKAGE_KIND)
            self.assertIs(report["release_ready"], False)
            self.assertEqual(len(report["skill_ids"]), 12)
            self.assertEqual(len(report["draft_skills"]), 12)
            first = output.read_bytes()
            with self.assertRaises(PackageError) as caught:
                build_candidate(ROOT, output, include_drafts=True)
            self.assertEqual(caught.exception.code, "E_CONFLICT")
            self.assertEqual(output.read_bytes(), first)

    def test_candidate_archive_is_deterministic_and_has_expected_content(self):
        with tempfile.TemporaryDirectory() as temporary:
            first_path = Path(temporary) / "first.tar.gz"
            second_path = Path(temporary) / "second.tar.gz"
            first_report = build_candidate(ROOT, first_path, include_drafts=True)
            second_report = build_candidate(ROOT, second_path, include_drafts=True)
            self.assertEqual(first_path.read_bytes(), second_path.read_bytes())
            self.assertEqual(first_report["archive_sha256"], second_report["archive_sha256"])
            entries = archive_entries(first_path)
            names = list(entries)
            self.assertEqual(names, sorted(names))
            with tarfile.open(first_path, mode="r:gz") as tar:
                for info in tar.getmembers():
                    self.assertTrue(info.isreg())
                    self.assertEqual(info.mtime, 0)
                    self.assertEqual((info.mode, info.uid, info.gid), (0o644, 0, 0))
                    self.assertEqual((info.uname, info.gname), ("", ""))
            self.assertIn("LICENSE", entries)
            self.assertIn("NOTICE", entries)
            self.assertIn("CANDIDATE-NOTICE.txt", entries)
            self.assertIn(b"NOT A RELEASE", entries["CANDIDATE-NOTICE.txt"])
            self.assertIn("PACKAGE-MANIFEST.json", entries)
            self.assertIn("SHA256SUMS", entries)
            manifest = json.loads(entries["PACKAGE-MANIFEST.json"])
            registry = load("registry/registry.json")
            skill_ids = sorted(row["id"] for row in registry["skills"])
            self.assertEqual(manifest["package_kind"], PACKAGE_KIND)
            self.assertIs(manifest["release_ready"], False)
            self.assertIs(manifest["published"], False)
            self.assertEqual(manifest["scope"]["candidate_skill_ids"], skill_ids)
            self.assertEqual(manifest["scope"]["approved_release_skill_ids"], [])
            self.assertEqual(manifest["scope"]["decision"], "NO-GO")
            self.assertEqual([row["id"] for row in manifest["skills"]], skill_ids)
            self.assertTrue(all(row["maturity"] == "draft" for row in manifest["skills"]))
            self.assertEqual((manifest["required_dependency_edges"], manifest["conditional_dependency_edges"]), (7, 1))
            positions = {skill_id: index for index, skill_id in enumerate(manifest["dependency_order"])}
            self.assertEqual(sorted(positions), skill_ids)
            for row in manifest["skills"]:
                for dep in row["required_dependencies"]:
                    self.assertLess(positions[dep], positions[row["id"]])
            for path in entries:
                self.assertNotIn("skill.yaml", path)
                self.assertNotIn("/tests/", path)
                self.assertNotIn("cases.json", path)
                self.assertNotIn("rubric", path.lower())
            for skill_id in skill_ids:
                self.assertIn(f"skills/{skill_id}/SKILL.md", entries)
                self.assertTrue(any(name.startswith(f"skills/{skill_id}/references/") for name in entries))
            file_rows = manifest["files"]
            self.assertEqual([row["path"] for row in file_rows], sorted(row["path"] for row in file_rows))
            self.assertEqual({row["path"] for row in file_rows}, set(entries) - {"PACKAGE-MANIFEST.json", "SHA256SUMS"})
            for row in file_rows:
                self.assertEqual(row["bytes"], len(entries[row["path"]]))
                self.assertEqual(row["sha256"], sha256(entries[row["path"]]))
            sums = entries["SHA256SUMS"].decode("utf-8").splitlines()
            self.assertEqual(len(sums), len(entries) - 1)
            for line in sums:
                digest, path = line[:64], line[66:]
                self.assertEqual(digest, sha256(entries[path]))

    def test_verify_and_clean_extraction_with_cli(self):
        with tempfile.TemporaryDirectory() as temporary:
            archive = Path(temporary) / "candidate.tar.gz"
            extract_dir = Path(temporary) / "extracted"
            report = build_candidate(ROOT, archive, include_drafts=True)
            entries = archive_entries(archive)
            verified = verify_archive(archive, extract_to=extract_dir)
            self.assertTrue(verified["verified"])
            self.assertEqual(verified["archive_sha256"], report["archive_sha256"])
            self.assertEqual(len(verified["skill_ids"]), 12)
            self.assertEqual(verified["files_verified"], len(entries))
            extracted = {p.relative_to(extract_dir).as_posix(): p.read_bytes()
                         for p in extract_dir.rglob("*") if p.is_file()}
            self.assertEqual(extracted, entries)
            second = Path(temporary) / "extracted2"
            code, out, err = cli(["verify", "--archive", str(archive),
                                  "--extract", str(second)])
            self.assertEqual(code, 0)
            self.assertEqual(err, "")
            self.assertIn("PASS: candidate package verified", out)
            self.assertIn("NOT A RELEASE", out)
            output = Path(temporary) / "cli-candidate.tar.gz"
            code, out, err = cli(["build-candidate", "--output", str(output),
                                  "--include-drafts"])
            self.assertEqual(code, 0)
            self.assertEqual(err, "")
            self.assertIn("CANDIDATE: 12 candidate skills", out)
            self.assertTrue(output.is_file())
            with self.assertRaises(PackageError) as caught:
                verify_archive(archive, extract_to=second)
            self.assertEqual(caught.exception.code, "E_CONFLICT")

    def test_verify_rejects_tampering_traversal_and_links(self):
        with tempfile.TemporaryDirectory() as temporary:
            archive = Path(temporary) / "candidate.tar.gz"
            build_candidate(ROOT, archive, include_drafts=True)
            entries = archive_entries(archive)
            tampered = dict(entries)
            tampered["LICENSE"] = tampered["LICENSE"] + b"tampered"
            tampered_path = Path(temporary) / "tampered.tar.gz"
            write_archive(tampered_path, tampered)
            with self.assertRaises(PackageError) as caught:
                verify_archive(tampered_path)
            self.assertEqual(caught.exception.code, "E_SCHEMA")
            traversal = dict(entries)
            traversal["../escape.txt"] = b"no"
            traversal_path = Path(temporary) / "traversal.tar.gz"
            write_archive(traversal_path, traversal)
            with self.assertRaises(PackageError) as caught:
                verify_archive(traversal_path)
            self.assertEqual(caught.exception.code, "E_PATH")
            link_path = Path(temporary) / "link.tar.gz"
            write_archive(link_path, entries, symlink=("skills/link", "/etc/passwd"))
            with self.assertRaises(PackageError) as caught:
                verify_archive(link_path)
            self.assertEqual(caught.exception.code, "E_PATH")

    def test_docs_and_exact_inputs_checklist_are_present(self):
        packaging_doc = (ROOT / "docs/r09-packaging.md").read_text(encoding="utf-8")
        inputs_doc = (ROOT / "docs/release-evidence/R06-E05/inputs-needed.md").read_text(encoding="utf-8")
        for text in (packaging_doc, inputs_doc):
            self.assertIn("NO-GO", text)
            self.assertIn("NOT RUN", text)
        archive = "dist/universal-agent-skills-0.0.1-dev-candidate.tar.gz"
        digest = "459260e9535a58c165890ad39dfa86a33fde81441735075ece41b9618a26bd66"
        for phrase in ("build-candidate", "build-release", "verify",
                       "QUALIFICATION CANDIDATE - NOT A RELEASE", "0/12", "0/7", "tools.packaging",
                       archive, digest, "63,727 bytes", "E_RELEASE"):
            self.assertIn(phrase, packaging_doc)
        for phrase in ("R-SKILL", "R-EDGE", "independence", "pg_config", "initdb", "pg_ctl", "psql",
                       "pg_dump", "mysqld", "mysql", "mysqldump", "mysqladmin", "R-SUBJ",
                       "R06-E05-G01", "R06-E05-G05"):
            self.assertIn(phrase, inputs_doc)


if __name__ == "__main__":
    unittest.main()
