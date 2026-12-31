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


def private_alsa(data):
    # Host conf.d hooks can require external binary plugins built for another
    # libc. Keep user files, /etc/asound.conf and card-specific configuration.
    paths = {b'"/var/lib/alsa/conf.d"', b'"/usr/etc/alsa/conf.d"', b'"/etc/alsa/conf.d"'}
    result = []
    for line in data.splitlines(keepends=True):
        if line.strip() in paths:
            paths.remove(line.strip())
        else:
            result.append(line)
    if paths:
        raise ValueError(f'Review ALSA plugin paths in the new package: {paths}')
    return b'# LMX: use packaged plugins and user configuration.\n' + b''.join(result)


def stage_runtime(work, cache, arch='x86_64', pins=None, *, xcb_only=False):
    """Share package versions, SONAMEs and notices across Alpine architectures.

    The main manifest pins x86_64 APKs. A second architecture supplies an
    explicit subset of (repository, versioned filename) -> SHA-256 pins.
    """
    if pins is None and arch != 'x86_64':
        raise ValueError(f'No APK pins for {arch}')
    selected = dict(pins) if pins is not None else None
    runtime = work / 'runtime'
    notices = runtime / 'licenses'
    notices.mkdir(parents=True)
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
            # The terminal's task switcher uses XCB without SDL or a font stack.
            if xcb_only and name not in {'musl', 'libxcb', 'libxau', 'libxdmcp', 'libbsd', 'libmd'}:
                continue
            filename = f'{name}-{version}.apk'
            if selected is not None:
                if (repo, filename) not in selected:
                    continue
                digest = selected.pop((repo, filename))
            url = f'https://dl-cdn.alpinelinux.org/alpine/v3.24/{repo}/{arch}/{filename}'
            packages.append((kind, digest, url, fields))

    if selected:
        raise ValueError(f'No matching Alpine package in musl-runtime.tsv: {sorted(selected)}')
    origins = sorted({fields[3] for kind, _, _, fields in packages if kind == 'apk'})

    def prepare(item):
        kind, digest, url, fields = item
        repo, name, version = fields[:3]
        archive = checked_file(url, digest, cache)
        if kind == 'build':
            files = {f'lib/ld-musl-{arch}.so.1': 'libc.so'} if name == 'musl' else {}
            copy_apk(archive, work, files)
            return ''
        origin, revision, license_id, exports = fields[3:]
        libraries = {}
        for pair in exports.split():
            soname, filename = pair.split(':')
            libraries['usr/lib/' + filename] = soname
        copy_apk(archive, runtime, libraries)
        if name == 'alsa-lib':
            # Ship the presets from the same package as the loaded client.
            with tarfile.open(archive, 'r:gz') as tar:
                for member in tar:
                    path = Path(member.name)
                    if (member.isfile() and path.parts[:3] == ('usr', 'share', 'alsa')
                            and '..' not in path.parts and path.suffix == '.conf'):
                        out = runtime / path.relative_to('usr/share')
                        out.parent.mkdir(parents=True, exist_ok=True)
                        data = tar.extractfile(member).read()
                        if out == runtime / 'alsa/alsa.conf':
                            data = private_alsa(data)
                        out.write_bytes(data)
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
        list(pool.map(notice, origins))
    label = {'x86_64': 'x86-64', 'riscv64': 'RISC-V 64'}.get(arch, arch)
    profile = 'XCB' if xcb_only else 'graphical'
    intro = (f'Linux {label} {profile} runtime\n\n'
             'The shared libraries below are distributed as built by Alpine Linux v3.24. '
             'The files in this directory contain the upstream license notices. Each entry '
             'lists the release archive and the corresponding Alpine build instructions, '
             'including downstream patches. The libraries are loaded dynamically and may be '
             'replaced with ABI-compatible builds.\n\n')
    tail = ('Portions of this software are copyright © 1996–2026 The FreeType Project '
            '(www.freetype.org). All rights reserved.\n\n'
            'libncfont.so and libnc_image.so were built from the LMX repository.\n'
            'https://github.com/michael0xf/LMX/tree/main/docs/com.mtk.map/lmx_commander/native/gui\n'
            'The additional license files in this directory cover the image codecs.\n')
    (notices / 'linux-runtime.txt').write_text(
        intro + '\n'.join(filter(None, records)) + '\n' + ('' if xcb_only else tail), encoding='utf-8')


def main(work):
    stage_runtime(work, Path(os.getenv('LMX_MUSL_CACHE') or work / 'cache'))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
