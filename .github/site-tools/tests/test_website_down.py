"""Both link checkers: a missing page is broken, a website that is down as a whole is not settled."""
import http.server
import importlib.util
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def serve(front_page):
    """A small website: the front page answers with this status, /there with 200, everything else with 404."""
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response({"/": front_page, "/there": 200}.get(self.path, 404))
            self.end_headers()

        do_HEAD = do_GET

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


class WebsiteDownTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        lab = load("lab_links", ".github/scripts/check_outside_links.py")
        lessons = load("lesson_links", "dspira/tools/check_links.py")
        cls.modules = (lab, lessons)
        cls.checkers = (lambda url: lab.check(url)[0].upper(), lambda url: lessons.check_url(url)[0])
        cls.up, cls.down = serve(200), serve(404)

    @classmethod
    def tearDownClass(cls):
        for server in (cls.up, cls.down):
            server.shutdown()
            server.server_close()

    def address(self, server, path):
        return f"http://127.0.0.1:{server.server_port}{path}"

    def test_missing_page_is_broken(self):
        for check in self.checkers:
            self.assertEqual(check(self.address(self.up, "/gone")), "BROKEN")

    def test_page_that_opens_is_ok(self):
        for check in self.checkers:
            self.assertEqual(check(self.address(self.up, "/there")), "OK")

    def test_website_that_is_down_is_not_settled(self):
        for check in self.checkers:
            self.assertEqual(check(self.address(self.down, "/gone")), "CHECK")
            self.assertEqual(check(self.address(self.down, "/")), "CHECK")

    def test_our_own_sites_always_count(self):
        for module in self.modules:
            self.assertFalse(module.website_is_down("https://rail.wvu.edu/not-a-page"))


if __name__ == "__main__":
    unittest.main()
