"""Offline contract checks for the explicit public advisory probe."""
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from urllib.error import HTTPError
from urllib.request import ProxyHandler, build_opener
from unittest.mock import patch
from tools.dependency_advisory import read_pins, pypi_result, osv_results, advisory_ids, fetch_json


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

    def test_actual_redirect_is_rejected_before_second_request(self):
        hits = []

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_GET(self):
                hits.append(self.path)
                if self.path == "/start":
                    self.send_response(302)
                    self.send_header("Location", "/unexpected")
                    self.end_headers()
                else:
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(b"{}")

        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_port}/start"
            # Positive control: standard default redirect handling really follows.
            with build_opener(ProxyHandler({})).open(url, timeout=3) as response:
                self.assertNotEqual(response.geturl(), url)
            self.assertEqual(hits, ["/start", "/unexpected"])
            hits.clear()
            # Disable proxies only for this disposable loopback test.
            with patch("tools.dependency_advisory.build_opener",
                       side_effect=lambda *h: build_opener(ProxyHandler({}), *h)):
                with self.assertRaises(HTTPError) as caught:
                    fetch_json(url)
                self.assertEqual(caught.exception.code, 302)
                caught.exception.close()
            self.assertEqual(hits, ["/start"])
            print("R05_SECURITY redirect: default=2 requests; hardened=1 request")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)

    def test_ambiguous_or_malformed_json_fails_closed(self):
        class Response:
            status = 200

            def geturl(self):
                return "https://example.invalid/fixture"

            def __enter__(self):
                return self

            def __exit__(self, *args):
                pass

            def read(self, limit):
                return self.raw

        response = Response()
        with patch("tools.dependency_advisory.build_opener") as opener:
            opener.return_value.open.return_value = response
            for raw in (b'{"result":1,"result":2}', b'{"x":NaN}',
                        b'{"x":Infinity}', b'{"x":1e9999}', b'{"x":', b'[' * 2000 + b']' * 2000):
                response.raw = raw
                with self.assertRaises(ValueError, msg=f"invalid response of {len(raw)} bytes accepted"):
                    fetch_json(response.geturl())
            response.raw = b'{"result":1}'
            self.assertEqual(fetch_json(response.geturl()), {"result": 1})
        print("R05_SECURITY strict JSON: six malformed responses rejected")

    @patch("tools.dependency_advisory.build_opener")
    def test_import_and_parsing_do_not_use_network(self, network):
        read_pins("x==1.2")
        osv_results({"results": [{}]}, 1)
        network.assert_not_called()


if __name__ == "__main__":
    unittest.main()
