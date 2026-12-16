"""Assemble the lab's /lightwork/ publication from the validated memo build.

The dedicated wvurail.org site keeps the complete set of original names.
On the university host copy each current file, plus the older names that
the HTML or PDFs actually reference. Leave the original build unchanged.
"""
import argparse
import json
import shutil
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote

from bs4 import BeautifulSoup
from pypdf import PdfReader


def relative(path, parent):
    return path.resolve().relative_to(parent.resolve()).as_posix()


def local_url(raw, document):
    url = urlsplit(urljoin('https://rail.wvu.edu/lightwork/' + document, raw))
    if url.hostname != 'rail.wvu.edu':
        return None
    if url.path == '/lightwork':
        return 'index.html'
    if not url.path.startswith('/lightwork/'):
        return None
    path = unquote(url.path[len('/lightwork/'):])
    if path.startswith('/') or '..' in Path(path).parts:
        raise ValueError('Unsafe memo path in ' + document)
    return path or 'index.html'


def links(file, name):
    if file.suffix == '.pdf':
        for page in PdfReader(file).pages:
            for annotation in page.get('/Annots', []):
                action = annotation.get_object().get('/A')
                if action and (uri := action.get_object().get('/URI')):
                    yield str(uri)
    if file.suffix == '.html':
        for tag in BeautifulSoup(file.read_bytes(), 'html.parser').find_all(True):
            for attribute in ('src', 'href'):
                if tag.get(attribute):
                    yield tag[attribute]


def assemble(build, manifest, target):
    if target.exists():
        raise FileExistsError(target)
    names = json.loads(manifest.read_text(encoding='utf-8'))
    older = {n: names['files'][n] for n in names['published_files']}
    copies = {}
    for file in sorted(build.rglob('*')):
        if file.is_symlink():
            raise ValueError('Unexpected symbolic link in memo build')
        if file.is_file():
            copies[relative(file, build)] = file
    for old, canonical in older.items():
        if old == canonical or copies[old].read_bytes() != copies[canonical].read_bytes():
            raise ValueError('Inconsistent memo alias ' + old)
    keep = set(copies) - set(older)
    if 'index.html' not in keep:
        raise FileNotFoundError('LightWork index missing')
    required = set()
    for name in sorted(keep):
        for href in links(copies[name], name):
            dest = local_url(href, name)
            if dest is None:
                continue
            if dest.endswith('/'):
                dest += 'index.html'
            if dest not in copies:
                raise ValueError(f'{name} links to missing LightWork file {dest}')
            required.add(dest)
    keep.update(required)
    for name in sorted(keep):
        out = target / name
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(copies[name], out)
    print('Required legacy filenames:', sorted(required & set(older)))
    print(f'Published {len(keep)} files. Checked {len(required)} distinct targets.')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('build', type=Path)
    cli.add_argument('manifest', type=Path)
    cli.add_argument('target', type=Path)
    args = cli.parse_args()
    assemble(args.build, args.manifest, args.target)
