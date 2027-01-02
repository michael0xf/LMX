#!/usr/bin/env python3
"""Fetch the pinned NT GCC base ZIP and Debian trixie static link inputs.

Use nt-inputs.py OUT [--sources] on Linux with curl and dpkg-deb. A populated
OUT is checked offline. This does not install packages or run their binaries.
The original GCC 4.7.2 sources remain in LMX-x86-tool-sources-r1.zip.
"""
import argparse
import hashlib
from pathlib import Path
import subprocess
import tarfile
from tempfile import TemporaryDirectory


RELEASE = 'https://github.com/michael0xf/LMX/releases/download/lmx-downloads/'
DEBIAN = 'https://deb.debian.org/debian/pool/main/'
BASE = ('gcc472n1.zip', 22113770, '022d6b1986811aa404904b10d40a8c5d3efacdda65274a44b93fcbbe0c525ff0')

# From trixie main/binary-amd64/Packages.xz and main/source/Sources.xz,
# checked against Debian's signed InRelease dated 2026-11-21. The -runtime
# package contains DLLs. libatomic.a and the GCC support objects are in -posix.
# The i686 pthread.h symlink resolves into the mingw-w64-common tree.
DEBS = (
    ('g/gcc-mingw-w64/gcc-mingw-w64-i686-posix_14.2.0-19+27+b1_amd64.deb', 37155800,
     '31bbc7a215925deb972df1f5a8923e4b9ce3633903e0b30a908eb11dc82cdba6'),
    ('g/gcc-mingw-w64/gcc-mingw-w64-base_14.2.0-19+27+b1_amd64.deb', 194268,
     '8d2c64b886ab4a435a78ddc4cd3b510f149b65fbd6be8472e8f460627562718a'),
    ('m/mingw-w64/mingw-w64-i686-dev_12.0.0-5_all.deb', 4180268,
     'ddd5f65c29014ae67b89df146a8016f38056a9d8eadbccd17cae4c00ccd01528'),
    ('m/mingw-w64/mingw-w64-common_12.0.0-5_all.deb', 5792084,
     '97dce5d0d8aff1cade4786ad4ef5078345477a598829afcac2e7f2fbc5399990'),
)

# gcc-mingw-w64 is the Debian cross-build recipe. It consumes gcc-14-source,
# so ship the corresponding upstream GCC tree and Debian patches as well.
SOURCES = (
    ('g/gcc-mingw-w64/gcc-mingw-w64_27.dsc', 7737,
     '492f2ba821e43a3d40817841bd32caa5d49673fe66921bf5ba9c8b81c391dfea'),
    ('g/gcc-mingw-w64/gcc-mingw-w64_27.tar.xz', 36248,
     'c1bf57cbe5f952ee5a7fa8b3e91dd031474e5ce61f468628f48b00e5bcbe8e30'),
    ('g/gcc-14/gcc-14_14.2.0-19.dsc', 47347,
     '7db1e202cce66617e9134a662c877a3a773de5b612fd52179815877e0ecfb847'),
    ('g/gcc-14/gcc-14_14.2.0.orig.tar.gz', 94299633,
     'e162a5ef3f0077ecae598c6556908d2ab80841532df3398072a96a6df6e6aa29'),
    ('g/gcc-14/gcc-14_14.2.0-19.debian.tar.xz', 2577016,
     '31cbab4bafa48aa1c540497bd8098cbcf98e673778f927651ed944709f687781'),
    ('m/mingw-w64/mingw-w64_12.0.0-5.dsc', 2689,
     '534adcd192d222180ebdda13c8efa9270dcc94a560739944e8d91ea8b3f85ea1'),
    ('m/mingw-w64/mingw-w64_12.0.0.orig.tar.bz2', 10474283,
     'cc41898aac4b6e8dd5cffd7331b9d9515b912df4420a3a612b5ea2955bbeed2f'),
    ('m/mingw-w64/mingw-w64_12.0.0.orig.tar.bz2.asc', 269,
     'f9b696450b5ed2ad5bd840903c724f935bcd88b61a8838c9e33f09ae00e2e4b7'),
    ('m/mingw-w64/mingw-w64_12.0.0-5.debian.tar.xz', 162596,
     '27513ca9c5730bc58eadda089022979b40fa1a5c05893ca3e339345d8c832dba'),
)


def check(path, size, expected):
    if path.is_symlink() or not path.is_file() or path.stat().st_size != size:
        raise ValueError(f'Wrong file type or size: {path}')
    digest = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            digest.update(block)
    if digest.hexdigest() != expected:
        raise ValueError(f'SHA-256 mismatch: {path}')


def fetch(folder, base, record):
    name, size, digest = record
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / Path(name).name
    if path.exists() or path.is_symlink():
        check(path, size, digest)
    else:
        with TemporaryDirectory(dir=folder) as work:
            temp = Path(work) / path.name
            subprocess.run(['curl', '-q', '-fsSL', '--proto', '=https', '--proto-redir', '=https',
                            '--retry', '3', '--connect-timeout', '25', '--max-time', '1200',
                            '--max-filesize', str(size), '-o', temp, base + name], check=True)
            check(temp, size, digest)
            temp.replace(path)
    print(f'{digest}  {path}', flush=True)
    return path


def notice(deb, folder):
    package = deb.name.split('_', 1)[0]
    member = f'usr/share/doc/{package}/copyright'
    data = None
    with subprocess.Popen(['dpkg-deb', '--fsys-tarfile', deb], stdout=subprocess.PIPE) as process:
        with tarfile.open(fileobj=process.stdout, mode='r|') as archive:
            for item in archive:
                if item.name.removeprefix('./') == member and item.isfile():
                    data = archive.extractfile(item).read()
        process.stdout.read()  # Consume tar padding before checking the exit status.
        if process.wait() or not data:
            raise ValueError(f'Missing or unreadable {member} in {deb.name}')
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (package + '.txt')
    if path.exists() or path.is_symlink():
        check(path, len(data), hashlib.sha256(data).hexdigest())
    else:
        with path.open('xb') as output:
            output.write(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path, metavar='OUT')
    parser.add_argument('--sources', action='store_true', help='also fetch the Debian source packages')
    args = parser.parse_args()
    fetch(args.out, RELEASE, BASE)
    for record in DEBS:
        deb = fetch(args.out / 'debs', DEBIAN, record)
        if deb.name.startswith(('gcc-mingw-w64-base_', 'mingw-w64-i686-dev_')):
            notice(deb, args.out / 'notices')
    if args.sources:
        for record in SOURCES:
            fetch(args.out / 'sources', DEBIAN, record)


if __name__ == '__main__':
    main()
