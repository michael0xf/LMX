"""Fetch the pinned Alpine GUI libraries and their upstream license notices."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys
import tarfile
from tempfile import NamedTemporaryFile


def checked_file(url, expected, cache):
    path = cache / url.rsplit('/', 1)[1]
    if path.is_file():
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f'SHA-256 mismatch in cache: {path}')
        return path
    with NamedTemporaryFile(dir=cache, delete=False) as tmp:
        new = Path(tmp.name)
    try:
        ca = ['--cacert', os.environ['SSL_CERT_FILE']] if os.getenv('SSL_CERT_FILE') else []
        subprocess.run(['curl', '-fsSL', '--retry', '2', '--max-time', '180',
                        *ca, '-o', new, url], check=True)
        if sha256(new.read_bytes()).hexdigest() != expected:
            raise ValueError(f'SHA-256 mismatch: {url}')
        new.replace(path)
    finally:
        new.unlink(missing_ok=True)
    return path


def licenses(archive, paths):
    parts = {}
    with tarfile.open(archive, 'r|*') as tar:
        for member in tar:
            rel = member.name.partition('/')[2]
            if member.isfile() and rel in paths:
                raw = tar.extractfile(member).read()
                try:
                    text = raw.decode('utf-8')
                except UnicodeDecodeError:
                    text = raw.decode('latin-1')
                parts[rel] = f'--- {rel} ---\n\n{text.rstrip()}\n'
    return '\n'.join(parts[p] for p in paths)


def copy_apk(archive, dest, libraries):
    # Copy selected regular files only. Do not run package scripts or extract links.
    with tarfile.open(archive, 'r:gz') as tar:
        if not libraries:
            for entry in tar:
                path = Path(entry.name)
                if (entry.isfile() and path.parts[:2] == ('usr', 'include')
                        and '..' not in path.parts and path.suffix == '.h'):
                    header = dest / path.relative_to('usr')
                    header.parent.mkdir(parents=True, exist_ok=True)
                    header.write_bytes(tar.extractfile(entry).read())
        for src, name in libraries.items():
            member = tar.getmember(src)
            if not member.isfile():
                raise ValueError(f'Expected a regular file: {src}')
            (dest / name).write_bytes(tar.extractfile(member).read())
            (dest / name).chmod(0o755)


def main(work):
    runtime = work / 'runtime'
    notices = runtime / 'licenses'
    notices.mkdir(parents=True)
    cache = Path(os.getenv('LMX_MUSL_CACHE') or work / 'cache')
    cache.mkdir(parents=True, exist_ok=True)
    packages, sources = [], {}
    for line in Path(__file__).with_name('musl-runtime.tsv').read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        kind, digest, *fields = line.split('\t')
        if kind == 'src':
            origin, filename, names = fields
            url = 'https://distfiles.alpinelinux.org/distfiles/v3.24/' + filename
            sources[origin] = (url, digest, names.split())
        else:
            repo, name, version = fields[:3]
            url = f'https://dl-cdn.alpinelinux.org/alpine/v3.24/{repo}/x86_64/{name}-{version}.apk'
            packages.append((kind, digest, url, fields))

    def prepare(item):
        kind, digest, url, fields = item
        repo, name, version = fields[:3]
        archive = checked_file(url, digest, cache)
        if kind == 'build':
            files = {'lib/ld-musl-x86_64.so.1': 'libc.so'} if name == 'musl' else {}
            copy_apk(archive, work, files)
            return ''
        origin, revision, license_id, exports = fields[3:]
        libraries = {}
        for pair in exports.split():
            soname, filename = pair.split(':')
            libraries['usr/lib/' + filename] = soname
        copy_apk(archive, runtime, libraries)
        return '\n'.join((f'{name} {version} ({license_id})', ', '.join(libraries.values()),
                          f'Notices: alpine-{origin}.txt', f'Source: {sources[origin][0]}',
                          f'Build: https://gitlab.alpinelinux.org/alpine/aports/-/tree/{revision}/{repo}/{origin}',
                          f'Package: {url}', f'APK SHA-256: {digest}', ''))

    def notice(origin):
        url, digest, paths = sources[origin]
        content = licenses(checked_file(url, digest, cache), paths)
        (notices / f'alpine-{origin}.txt').write_text(content, encoding='utf-8')

    with ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(prepare, packages))
        list(pool.map(notice, sources))
    intro = ('Linux x86-64 graphical runtime\n\n'
             'The shared libraries below are distributed as built by Alpine Linux v3.24. '
             'The files in this directory contain the upstream license notices. Each entry '
             'lists the release archive and the corresponding Alpine build instructions, '
             'including downstream patches. The libraries are loaded dynamically and may be '
             'replaced with ABI-compatible builds.\n\n'
             'Portions of this software are copyright © 1996–2026 The FreeType Project '
             '(www.freetype.org). All rights reserved.\n\n')
    tail = ('libncfont.so and libnc_image.so were built from the LMX repository.\n'
            'https://github.com/michael0xf/LMX/tree/main/docs/com.mtk.map/lmx_commander/native/gui\n'
            'The additional license files in this directory cover the image codecs.\n')
    (notices / 'linux-runtime.txt').write_text(
        intro + '\n'.join(filter(None, records)) + '\n' + tail, encoding='utf-8')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
