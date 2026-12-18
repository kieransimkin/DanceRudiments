#!/usr/bin/env python3
"""Check author links and usage assets in source and real package archives.

Music: https://kieransimkin.co.uk/my-songs/
Reads archives without extracting or executing them. No network required.
"""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import tarfile
import zipfile

PROJECT_URL = 'https://kieransimkin.co.uk/danceflow/dancerudiments/'
MUSIC_URL = 'https://kieransimkin.co.uk/my-songs/'
ROOT = Path(__file__).resolve().parents[1]
IMAGES = ('visualizer-amen-desktop.png', 'visualizer-midi-score.png', 'visualizer-mobile.png')
BRANDING = ('logo.svg', 'logo-monochrome.svg', 'logo.png', 'README.md')
# Source input trees used by CMake, npm and the Python sdist. Keep the source
# preflight at least as strict as archive validation for nested first-party
# READMEs; optional payloads and build caches are outside these source trees.
SOURCE_README_TREES = ('bindings', 'cmake', 'collections', 'docs', 'examples',
                       'harness', 'include', 'motion-packages', 'packaging',
                       'python', 'src', 'tests', 'tools')


def require_link(text: str, label: str) -> None:
    if MUSIC_URL not in text:
        raise ValueError(f'{label}: missing author music link')


def is_first_party_document(name: str) -> bool:
    # Preserve upstream attribution; do not rebrand third-party source docs.
    return 'sources' not in PurePosixPath(name).parts


def check_source_readmes(root: Path) -> None:
    for tree in SOURCE_README_TREES:
        for directory, children, filenames in os.walk(root / tree):
            children[:] = sorted(child for child in children if child != 'sources')
            for filename in sorted(filenames):
                if filename.lower() == 'readme.md':
                    path = Path(directory) / filename
                    require_link(path.read_text(encoding='utf-8'),
                                 path.relative_to(root).as_posix())


def check_source(root: Path = ROOT) -> None:
    for name in ('README.md', 'AUTHORS.md', 'pyproject.toml', 'package.json',
                 'package-lock.json', 'CMakeLists.txt', 'conanfile.py',
                 'packaging/CPP_BINARY_README.md', 'docs/bindings.md'):
        require_link((root / name).read_text(encoding='utf-8'), name)
    package = json.loads((root / 'package.json').read_text(encoding='utf-8'))
    if package['homepage'] != PROJECT_URL or package['author']['url'] != MUSIC_URL:
        raise ValueError('npm project homepage or author music URL is incorrect')
    require_link(package['description'], 'npm description')
    check_source_readmes(root)
    for image in IMAGES:
        if not (root / 'docs/images' / image).is_file():
            raise ValueError(f'Missing README screenshot: {image}')
    for filename in BRANDING:
        if not (root / 'docs/branding' / filename).is_file():
            raise ValueError(f'Missing branding file: {filename}')
    require_link((root / 'docs/branding/README.md').read_text(encoding='utf-8'), 'docs/branding/README.md')
    for family in ('atlas', 'continuum', 'club', 'dancefloor'):
        require_link((root / f'tools/build_{family}_collection.py').read_text(encoding='utf-8'), family+' README generator')
    print('Source: author metadata, first-party READMEs and screenshots verified')


def check_archive(path: Path) -> None:
    """Check a wheel, source tarball, npm tarball or native release ZIP."""
    path = Path(path)
    if path.suffix in ('.whl', '.zip'):
        with zipfile.ZipFile(path) as archive:
            names = [n for n in archive.namelist() if not n.endswith('/')]
            selected = {n: archive.read(n) for n in names if PurePosixPath(n).name.lower() in
                        ('readme.md', 'authors.md', 'package.json', 'pyproject.toml', 'metadata', 'pkg-info', 'package-info.txt')}
    elif path.name.endswith(('.tar.gz', '.tgz')):
        with tarfile.open(path, 'r:gz') as archive:
            members = [m for m in archive.getmembers() if m.isfile()]
            names = [m.name for m in members]
            selected = {m.name: archive.extractfile(m).read() for m in members
                        if PurePosixPath(m.name).name.lower() in
                        ('readme.md', 'authors.md', 'package.json', 'pyproject.toml', 'metadata', 'pkg-info', 'package-info.txt')}
    else:
        raise ValueError(f'Unsupported archive: {path}')
    if not any(n.endswith('/README.md') or n == 'README.md' for n in names):
        raise ValueError(f'{path}: no packaged README')
    for suffix in ('AUTHORS.md', 'docs/bindings.md', *('docs/images/'+n for n in IMAGES),
                   *('docs/branding/'+n for n in BRANDING)):
        if not any(n == suffix or n.endswith('/'+suffix) for n in names):
            raise ValueError(f'{path}: missing {suffix}')
    if not any(n.endswith('examples/bindings/python/quickstart.py') for n in names):
        raise ValueError(f'{path}: missing runnable binding examples')
    for name, data in selected.items():
        if is_first_party_document(name):
            require_link(data.decode('utf-8'), str(path)+':'+name)
    if path.suffix == '.whl' and not any(n.endswith('.dist-info/METADATA') for n in names):
        raise ValueError('Wheel is missing distribution metadata')
    if path.suffix == '.whl':
        development = [name for name in names if
                       'include' in PurePosixPath(name).parts
                       or name.endswith(('.a', '.lib'))
                       or '/cmake/' in name]
        if development:
            raise ValueError('Python wheel contains C++ development files: '+development[0])
    if path.name.endswith('.tar.gz'):
        for name in names:
            relative = '/'.join(PurePosixPath(name).parts[1:])
            if (relative in ('harness/index.html', 'harness/beats.json')
                    or relative.startswith('harness/kandi-boom/assets/')):
                raise ValueError('Python source archive contains a browser demo payload: '+relative)
    print(f'{path.name}: author links, packaged READMEs, examples and screenshots verified')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', nargs='+', type=Path)
    args = parser.parse_args()
    try:
        if args.archive:
            for path in args.archive:
                check_archive(path)
        else:
            check_source()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, tarfile.TarError) as error:
        parser.exit(1, str(error)+'\n')


if __name__ == '__main__':
    main()
