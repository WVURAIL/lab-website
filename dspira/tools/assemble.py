#!/usr/bin/env python3
"""Put the lesson site together from its parts.

This folder holds what the pages share: the menus, the front pages and the
checks. WVU's stylesheet and icon are at the top of this repository, because
the lab's own pages use them too. The teaching material is on the new-site
branch of three repositories, which _data/parts.json lists. This script copies
all of it into one folder, and Jekyll builds that folder.

    python3 dspira/tools/assemble.py
    python3 dspira/tools/assemble.py --lessons ../dspira-lessons

The first command downloads the three branches. The second uses your own copy
of one of them. Both write _dspira/ at the top of the repository. Run the
command again after a change. It needs only Python and Git. Without internet,
add --offline to use the branches from the last run.
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

FRAME = Path(__file__).resolve().parents[1]
REPOSITORY = FRAME.parent
RECORD = '.assembled.json'   # the files this script wrote, kept in the output folder
SOURCES = '_data/sources.json'
STYLE = 'assets/wvu-design-system/', 'favicon-wvu.ico'   # at the top of this repository, for the lab's pages and the lessons


def git(*args, cwd=None, tries=1, advice=''):
    for left in reversed(range(tries)):
        done = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True)
        if done.returncode == 0:
            return done.stdout
        if left:
            time.sleep(5)
    sys.exit(f"git {' '.join(args)} failed:\n{done.stderr.strip()}\n{advice}".rstrip())


def listed(folder):
    """Files under a folder of a Git checkout, new ones included and ignored ones left out."""
    names = git('ls-files', '-z', '--cached', '--others', '--exclude-standard', cwd=folder)
    return sorted({name for name in names.split('\0') if name and (folder / name).is_file()})


def frame_files(folder=FRAME):
    return {name: folder / name for name in listed(folder)}


def style_files(folder=REPOSITORY):
    return {name: folder / name for name in listed(folder) if name.startswith(STYLE)}


def part_files(folder):
    """A part's site files. Its top-level files and .github belong to its repository, not the site."""
    names = listed(folder)
    for name in names:
        page = '/' not in name and name.endswith(('.md', '.html'))
        if page and (folder / name).read_bytes().lstrip(b'\xef\xbb\xbf').startswith(b'---'):
            sys.exit(f'{name} is at the top of the branch, where the site leaves it out. '
                     'Move a lesson to _posts and any other page to pages.')
    if not any(name.startswith('_posts/') for name in names):
        sys.exit(f'{folder} has no lessons. Delete it and run this again.')
    return {name: folder / name for name in names if '/' in name and not name.startswith('.')}


def own_copy(folder, part):
    """Check that a folder named on the command line can be the right branch."""
    clone = f"git clone --branch {part['branch']} --single-branch https://github.com/{part['repository']}.git"
    if not folder.is_dir():
        sys.exit(f'There is no folder {folder}. To get your copy:\n  {clone}')
    if (folder / '_config.yml').exists():
        sys.exit(f"{folder} is on main, the original site. To switch it:\n  git -C {folder} switch {part['branch']}")
    if not (folder / '.git').exists() or not (folder / '_posts').is_dir():
        sys.exit(f"{folder} is not a Git copy of the {part['branch']} branch of {part['repository']}. To get one:\n  {clone}")
    return folder


def download(part, cache, offline=False):
    """Get the newest commit of a part's branch."""
    folder = cache / part['name']
    address = f"https://github.com/{part['repository']}.git"
    advice = (f'Without internet, add --offline to use the copies from the last run.\n'
              f'If a copy is damaged, delete {cache} and run this again.')
    # Named, so that Git never acts on the repository around a damaged copy.
    here = ('--git-dir=.git', '--work-tree=.')
    if offline:
        if not (folder / '.git').exists():
            sys.exit(f"There is no copy of {part['repository']} from an earlier run. Run this once without --offline.")
    elif (folder / '.git').exists():
        git(*here, 'fetch', '--quiet', '--depth', '1', address, part['branch'], cwd=folder, tries=3, advice=advice)
        git(*here, 'reset', '--quiet', '--hard', 'FETCH_HEAD', cwd=folder, advice=advice)
        git(*here, 'clean', '--quiet', '-d', '--force', cwd=folder, advice=advice)
    else:
        folder.parent.mkdir(parents=True, exist_ok=True)
        git('clone', '--quiet', '--depth', '1', '--single-branch', '--branch', part['branch'],
            address, str(folder), tries=3, advice=advice)
    return folder


def combine(groups):
    """Join the parts. Two of them must never hold the same file."""
    files, owner = {}, {}
    for name, group in groups:
        for path, source in group.items():
            if path in files:
                sys.exit(f'{path} is in both {owner[path]} and {name}. If you named a folder, check that it '
                         'is the right one. Otherwise rename the newer file.')
            files[path], owner[path] = source, name
    if SOURCES in files:
        sys.exit(f'{SOURCES} is written by this script. Delete it from {owner[SOURCES]}.')
    return files, owner


def write(out, files, sources):
    """Copy what changed and remove what is gone, so a running preview only rebuilds that."""
    record = out / RECORD
    if out.exists() and any(out.iterdir()) and not record.is_file():
        sys.exit(f'{out} is not empty and this script did not write it. Choose another folder with --out.')
    out.mkdir(parents=True, exist_ok=True)
    try:
        before = json.loads(record.read_text()) if record.is_file() else []
    except ValueError:
        sys.exit(f'{record} is damaged. Delete {out} and run this again.')

    def note(paths):
        new = out / (RECORD + '.new')
        new.write_text(json.dumps(sorted(paths), indent=0) + '\n')
        new.replace(record)

    now = {*files, SOURCES}
    note({*before, *now})   # the old files too, so that the next run cleans up after an interrupted one
    removed = [path for path in before if path not in now and (out / path).is_file()]
    for path in removed:
        (out / path).unlink()
        for folder in (out / path).parents:
            if folder == out or any(folder.iterdir()):
                break
            folder.rmdir()
    copied = 0
    for path, source in files.items():
        target = out / path
        if target.is_file() and target.read_bytes() == source.read_bytes():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        copied += 1
    text = json.dumps(sources, indent=0, sort_keys=True) + '\n'
    if not (out / SOURCES).is_file() or (out / SOURCES).read_text() != text:
        (out / SOURCES).parent.mkdir(exist_ok=True)
        (out / SOURCES).write_text(text)
    note(now)
    return copied, len(removed)


def main():
    settings = json.loads((FRAME / '_data/parts.json').read_text())
    frame, parts = settings['frame'], settings['parts']
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--out', type=Path, default=REPOSITORY / '_dspira', help='where to put the site (default: _dspira)')
    for part in parts:
        parser.add_argument('--' + part['name'], type=Path, metavar='FOLDER',
                            help=f"your copy of the {part['branch']} branch of {part['repository']}")
    parser.add_argument('--offline', action='store_true', help='use the branches from the last run')
    args = parser.parse_args()

    groups = [('the shared files', frame_files()), ('the style files', style_files())]
    home = f"https://github.com/{frame['repository']}/blob/{frame['branch']}/"
    address = {'the shared files': f"{home}{frame['folder']}/", 'the style files': home}
    for part in parts:
        own = getattr(args, part['name'].replace('-', '_'))
        folder = own_copy(own.resolve(), part) if own else download(part, REPOSITORY / '.dependencies/parts', args.offline)
        name = part['repository']
        groups.append((name, part_files(folder)))
        address[name] = f"https://github.com/{part['repository']}/blob/{part['branch']}/"
        revision = git('rev-parse', '--short', 'HEAD', cwd=folder).strip()
        print(f"{name}: {len(groups[-1][1])} files from {'your folder ' + str(folder) if own else 'commit ' + revision}")
    files, owner = combine(groups)
    print(f'Shared files: {len(groups[0][1]) + len(groups[1][1])}')
    copied, removed = write(args.out.resolve(), files, {path: address[owner[path]] + path for path in files})
    print(f'{args.out}: {len(files)} files, {copied} copied and {removed} removed this time.')


if __name__ == '__main__':
    main()
