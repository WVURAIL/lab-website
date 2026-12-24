#!/usr/bin/env python3
"""Test how the lesson site is put together."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

import assemble


class Assemble(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def checkout(self, name, files):
        folder = self.root / name
        subprocess.run(['git', 'init', '--quiet', str(folder)], check=True)
        for path, text in files.items():
            (folder / path).parent.mkdir(parents=True, exist_ok=True)
            (folder / path).write_text(text)
        return folder

    def test_repository_files_stay_out(self):
        part = self.checkout('lessons', {'README.md': 'about', '.github/workflows/check.yml': 'on:',
                                         '_posts/2020-01-01-horn.md': 'horn', '.gitignore': '*.tmp',
                                         'images/horn.tmp': 'ignored'})
        self.assertEqual(set(assemble.part_files(part)), {'_posts/2020-01-01-horn.md'})

    def test_style_comes_from_the_top_of_the_repository(self):
        top = self.checkout('site', {'assets/wvu-design-system/site.min.css': 'body{}', 'assets/js/tools.js': 'x',
                                     'favicon-wvu.ico': 'icon', 'favicon.ico': 'icon', 'dspira/index.html': 'page'})
        self.assertEqual(set(assemble.style_files(top)), {'assets/wvu-design-system/site.min.css', 'favicon-wvu.ico'})
        self.assertTrue({'favicon-wvu.ico', 'assets/wvu-design-system/site.min.css',
                         'assets/wvu-design-system/navigation.min.js'} <= set(assemble.style_files()))

    def test_new_files_count_before_they_are_committed(self):
        part = self.checkout('lessons', {'_posts/2020-01-01-horn.md': 'horn', '_posts/2020-01-02-can.md': 'can'})
        subprocess.run(['git', '-C', str(part), 'add', '.'], check=True)
        (part / 'pages').mkdir()
        (part / 'pages/new.md').write_text('new')
        (part / '_posts/2020-01-01-horn.md').unlink()
        self.assertEqual(set(assemble.part_files(part)), {'pages/new.md', '_posts/2020-01-02-can.md'})

    def test_page_at_the_top_is_refused(self):
        part = self.checkout('lessons', {'_posts/2020-01-01-horn.md': 'horn', 'README.md': '# About\n'})
        (part / 'tide.md').write_text('---\ntitle: Tides\n---\n')
        with self.assertRaisesRegex(SystemExit, 'tide.md is at the top'):
            assemble.part_files(part)

    def test_only_a_copy_of_the_branch_is_accepted(self):
        part = {'name': 'lessons', 'branch': 'new-site', 'repository': 'WVURAIL/dspira-lessons'}
        original = self.checkout('original', {'_config.yml': 'title: old', '_posts/2020-01-01-horn.md': 'horn'})
        right = self.checkout('right', {'_posts/2020-01-01-horn.md': 'horn'})
        (self.root / 'zip/_posts').mkdir(parents=True)
        self.assertEqual(assemble.own_copy(right, part), right)
        for folder, message in ((original, 'switch new-site'), (right / '_posts', 'not a Git copy'),
                                (self.root / 'zip', 'not a Git copy'), (self.root / 'none', 'There is no folder')):
            with self.assertRaisesRegex(SystemExit, message):
                assemble.own_copy(folder, part)

    def test_damaged_download_never_touches_the_repository_around_it(self):
        outside = self.checkout('site', {'page.md': 'saved'})
        for command in (['add', '.'], ['-c', 'user.name=T', '-c', 'user.email=t@example.com', 'commit', '--quiet', '-m', 'one']):
            subprocess.run(['git', '-C', str(outside), *command], check=True)
        (outside / 'page.md').write_text('not saved yet')
        (outside / 'parts/lessons/.git').mkdir(parents=True)
        part = {'name': 'lessons', 'branch': 'new-site', 'repository': 'WVURAIL/dspira-lessons'}
        with mock.patch.object(assemble.time, 'sleep'), self.assertRaisesRegex(SystemExit, 'is damaged, delete'):
            assemble.download(part, outside / 'parts')
        self.assertEqual((outside / 'page.md').read_text(), 'not saved yet')

    def test_same_file_twice_is_refused(self):
        with self.assertRaisesRegex(SystemExit, 'pages/a.md is in both course and lessons'):
            assemble.combine([('course', {'pages/a.md': Path('a')}), ('lessons', {'pages/a.md': Path('b')})])

    def test_sources_file_is_never_a_part(self):
        with self.assertRaisesRegex(SystemExit, 'Delete it from course'):
            assemble.combine([('course', {assemble.SOURCES: Path('a')})])

    def test_second_run_updates_and_removes(self):
        part = self.checkout('lessons', {'pages/a.md': 'one', 'pages/b.md': 'two', '_posts/2020-01-01-horn.md': 'horn'})
        out = self.root / 'out'
        files = assemble.part_files(part)
        self.assertEqual(assemble.write(out, files, {'pages/a.md': 'address'}), (3, 0))
        (out / '_site').mkdir()
        (out / '_site/index.html').write_text('built')
        (part / 'pages/a.md').write_text('changed')
        (part / 'pages/b.md').unlink()
        self.assertEqual(assemble.write(out, assemble.part_files(part), {}), (1, 1))
        self.assertEqual((out / 'pages/a.md').read_text(), 'changed')
        self.assertFalse((out / 'pages/b.md').exists())
        self.assertTrue((out / '_site/index.html').exists())
        self.assertEqual(json.loads((out / assemble.SOURCES).read_text()), {})

    def test_interrupted_run_is_cleaned_up_by_the_next(self):
        part = self.checkout('lessons', {'pages/a.md': 'one', 'pages/b.md': 'two', '_posts/2020-01-01-horn.md': 'horn'})
        out = self.root / 'out'
        assemble.write(out, assemble.part_files(part), {})
        (part / 'pages/b.md').rename(part / 'pages/c.md')
        with mock.patch.object(assemble.shutil, 'copyfile', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            assemble.write(out, assemble.part_files(part), {})
        assemble.write(out, assemble.part_files(part), {})
        self.assertEqual({path.name for path in (out / 'pages').iterdir()}, {'a.md', 'c.md'})

    def test_file_can_become_a_folder_and_back(self):
        out, one = self.root / 'out', self.root / 'one'
        one.write_text('1')
        for files in ({'images/x': one}, {'images/x/y': one}, {'images/x': one}):
            assemble.write(out, files, {})
            self.assertEqual([str(p.relative_to(out)) for p in (out / 'images').rglob('*') if p.is_file()], list(files))

    def test_other_folder_is_left_alone(self):
        out = self.root / 'out'
        out.mkdir()
        (out / 'thesis.txt').write_text('mine')
        with self.assertRaisesRegex(SystemExit, 'Choose another folder'):
            assemble.write(out, {}, {})
        self.assertEqual((out / 'thesis.txt').read_text(), 'mine')


if __name__ == '__main__':
    unittest.main()
