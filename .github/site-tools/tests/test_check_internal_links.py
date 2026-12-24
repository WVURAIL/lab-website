import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "check_internal_links", Path(__file__).resolve().parents[1] / "scripts/check_internal_links.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class InternalLinksTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.site = Path(self.temp.name)

    def write(self, path, text=""):
        file = self.site / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")

    def check(self):
        return module.check_site(self.site, "https://rail.wvu.edu/dspira/")[2]

    def test_combined_sites_and_relative_assets(self):
        self.write("index.html", '<a href="/dspira/course/">Lessons</a>')
        self.write("course/index.html",
                   '<a href="../">Front page</a><img src="images/a%20b.png">'
                   '<a href="lesson?mode=read#section">Lesson</a>')
        self.write("course/lesson.html", "<h1>Lesson</h1>")
        self.write("course/images/a b.png")
        self.assertFalse(self.check())

    def test_links_outside_the_folder_are_left_alone(self):
        self.write("course/index.html",
                   '<a href="/dspira/lightwork/">Broken</a>'
                   '<a href="/lightwork/">Live project</a>')
        self.assertEqual(self.check(), {
            "/dspira/lightwork/": {"course/index.html"}})

    def test_missing_asset_and_redirect_are_checked_on_deep_pages(self):
        self.write("education/cohorts/2017/index.html",
                   "<img src='/dspira/images/missing.png'>"
                   '<meta http-equiv="refresh" content="0; URL=/dspira/missing/">')
        self.assertEqual(set(self.check()), {
            "/dspira/images/missing.png", "/dspira/missing/"})

    def test_host_and_path_boundaries(self):
        self.write("index.html",
                   '<a href="https://example.com/dspira/missing/">External</a>'
                   '<a href="/dspira-other/">Other project</a>'
                   '<a href="mailto:lab@example.com">Email</a>'
                   '<a href="/dspira">Front page</a>'
                   '<a href="https://rail.wvu.edu/dspira/missing/">Missing</a>')
        self.assertEqual(set(self.check()), {"/dspira/missing/"})

    def test_empty_build_fails(self):
        with self.assertRaisesRegex(ValueError, "No HTML pages"):
            self.check()


if __name__ == "__main__":
    unittest.main()
