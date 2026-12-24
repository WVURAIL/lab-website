"""Copy the built LightWork memos to /lightwork/, after checking that each link in their pages and PDFs has a target."""
import argparse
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


def assemble(build, target):
    if target.exists():
        raise FileExistsError(target)
    files = {}
    for file in sorted(build.rglob('*')):
        if file.is_symlink():
            raise ValueError('Unexpected symbolic link in memo build')
        if file.is_file():
            files[relative(file, build)] = file
    if 'index.html' not in files:
        raise FileNotFoundError('LightWork index missing')
    linked = set()
    for name, file in files.items():
        for href in links(file, name):
            dest = local_url(href, name)
            if dest is None:
                continue
            if dest.endswith('/'):
                dest += 'index.html'
            if dest not in files:
                raise ValueError(f'{name} links to missing LightWork file {dest}')
            linked.add(dest)
    shutil.copytree(build, target)
    print(f'Published {len(files)} files. Checked {len(linked)} distinct targets.')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('build', type=Path)
    cli.add_argument('target', type=Path)
    args = cli.parse_args()
    assemble(args.build, args.target)
