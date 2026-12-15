"""Offline contract tests for wheel inspection; synthetic ZIPs only."""
import hashlib
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

from tools.dependency_artifacts import inspect_wheel, safe_member


class WheelEvidenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "example-1.0-py3-none-any.whl"
        self.prefix = "example-1.0.dist-info/"

    def fixture(self, extra=None, metadata=None):
        md = metadata or ("Metadata-Version: 2.4\nName: example\nVersion: 1.0\n"
                          "License-Expression: MIT\nLicense-File: LICENSE\n\n")
        with ZipFile(self.path, "w") as archive:
            archive.writestr(self.prefix + "METADATA", md)
            archive.writestr(self.prefix + "licenses/LICENSE", "synthetic test license")
            for name, content in (extra or {}).items():
                archive.writestr(name, content)
        return {"info": {"name": "example", "version": "1.0", "yanked": False},
                "urls": [{"filename": self.path.name, "packagetype": "bdist_wheel",
                          "yanked": False, "size": self.path.stat().st_size,
                          "digests": {"sha256": hashlib.sha256(self.path.read_bytes()).hexdigest()}}]}

    def test_wheel_identity_and_license_hash(self):
        row = inspect_wheel(self.path, "example", "1.0", self.fixture())
        self.assertEqual(row["license_expression"], "MIT")
        self.assertEqual(len(row["license_files"]), 1)
        self.assertEqual(row["license_files"][0]["sha256"],
                         hashlib.sha256(b"synthetic test license").hexdigest())

    def test_modified_digest_rejected(self):
        release = self.fixture()
        release["urls"][0]["digests"]["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            inspect_wheel(self.path, "example", "1.0", release)

    def test_unsafe_member_rejected(self):
        release = self.fixture({"../outside": "synthetic"})
        with self.assertRaises(ValueError):
            inspect_wheel(self.path, "example", "1.0", release)
        self.assertFalse(safe_member("C:/test"))
        self.assertFalse(safe_member("x/../test"))

    def test_missing_declared_license_rejected(self):
        release = self.fixture(metadata="Metadata-Version: 2.4\nName: example\n"
                               "Version: 1.0\nLicense-File: missing\n\n")
        with self.assertRaises(ValueError):
            inspect_wheel(self.path, "example", "1.0", release)

    def test_wrong_embedded_identity_rejected(self):
        release = self.fixture(metadata="Metadata-Version: 2.4\nName: wrong\n"
                               "Version: 1.0\n\n")
        with self.assertRaises(ValueError):
            inspect_wheel(self.path, "example", "1.0", release)


if __name__ == "__main__":
    unittest.main()
