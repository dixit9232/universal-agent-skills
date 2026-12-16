"""Offline contract checks for the explicit public advisory probe."""
import unittest
from unittest.mock import patch
from tools.dependency_advisory import read_pins, pypi_result, osv_results, advisory_ids


class DependencyAdvisoryTests(unittest.TestCase):
    def test_pins_are_exact_and_unique(self):
        self.assertEqual(read_pins("# comment\nFoo_Bar==1.2.3\n"), [("foo-bar", "1.2.3")])
        for text in ("", "x>=1.2", "x==1.2\nX==1.2", "-r file", "x==1.2 --hash=abc"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                read_pins(text)

    def test_release_identity_and_empty_array(self):
        response = {"info": {"name": "Foo_Bar", "version": "1.2", "yanked": False},
                    "vulnerabilities": []}
        self.assertEqual(pypi_result(response, "foo-bar", "1.2"),
                         {"ids": [], "yanked": False})
        for name, version in (("other", "1.2"), ("foo-bar", "1.3")):
            with self.assertRaises(ValueError):
                pypi_result(response, name, version)
        del response["vulnerabilities"]
        with self.assertRaises(ValueError):
            pypi_result(response, "foo-bar", "1.2")

    def test_osv_order_and_pagination(self):
        self.assertEqual(osv_results({"results": [{}, {"vulns": [{"id": "GHSA-test"}]}]}, 2),
                         [[], ["GHSA-test"]])
        for response in ({"results": []}, {"results": [{"next_page_token": "more"}]},
                         {"results": [{"unexpected": True}]}, {}):
            with self.subTest(response=response), self.assertRaises(ValueError):
                osv_results(response, 1)

    def test_advisory_ids_sanitized(self):
        self.assertEqual(advisory_ids([{"id": "CVE-2026-1234"}, {"id": "CVE-2026-1234"}]),
                         ["CVE-2026-1234"])
        for rows in (None, [{}], [{"id": "bad\n::warning::"}]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                advisory_ids(rows)

    @patch("tools.dependency_advisory.build_opener")
    def test_import_and_parsing_do_not_use_network(self, network):
        read_pins("x==1.2")
        osv_results({"results": [{}]}, 1)
        network.assert_not_called()


if __name__ == "__main__":
    unittest.main()
