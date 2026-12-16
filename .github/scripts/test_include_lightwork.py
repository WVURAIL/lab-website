"""Regression checks for the compact university copy."""
import json
import tempfile
import unittest
from pathlib import Path

from include_lightwork import assemble, local_url


class MemoAssembly(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.src = root / 'full'
        self.src.mkdir()
        self.dst = root / 'lab'
        self.manifest = root / 'manifest.json'
        self.manifest.write_text(json.dumps({
            'files': {'old.txt': 'new.txt', 'extra.txt': 'new.txt'},
            'published_files': ['old.txt', 'extra.txt'],
        }))
        for name in ('old.txt', 'extra.txt', 'new.txt'):
            (self.src / name).write_bytes(b'Original bytes')
        (self.src / 'index.html').write_text('<a href="/lightwork/old.txt?x=1#p1">Download</a>')

    def build(self):
        assemble(self.src, self.manifest, self.dst)

    def test_retains_referenced_name_and_does_not_touch_standalone_files(self):
        self.build()
        self.assertTrue((self.src / 'extra.txt').exists())
        self.assertFalse((self.dst / 'extra.txt').exists())
        for name in ('old.txt', 'new.txt'):
            self.assertEqual((self.dst / name).read_bytes(), b'Original bytes')
        with self.assertRaises(FileExistsError):
            self.build()

    def test_fails_on_unknown_download(self):
        (self.src / 'index.html').write_text('<a href="missing.pdf">Missing</a>')
        with self.assertRaisesRegex(ValueError, 'missing.pdf'):
            self.build()

    def test_rejects_divergent_alias(self):
        (self.src / 'old.txt').write_bytes(b'different')
        with self.assertRaisesRegex(ValueError, 'Inconsistent memo alias'):
            self.build()

    def test_rejects_escaped_paths_and_leaves_other_hosts_alone(self):
        with self.assertRaises(ValueError):
            local_url('/lightwork/%2E%2E/private', 'index.html')
        self.assertIsNone(local_url('https://wvurail.org/lightwork/old.txt', 'index.html'))
        self.assertEqual(local_url('http://rail.wvu.edu/lightwork', 'memos/x.pdf'), 'index.html')
