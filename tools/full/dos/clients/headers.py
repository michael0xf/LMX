"""Pass generated DJGPP headers between CI jobs without any objects or libraries."""
import argparse
import gzip
from pathlib import Path, PurePosixPath
import shutil
import tarfile

COLLECTION = Path('bare/recipe/collection')
GENERATED = (
    'extensions/text_hash_extra/generated',
    'extensions/media/generated',
    'generated/mpdecimal',
    'extensions/storage_extra/fatfs_profile',
    'extensions/storage_extra/tinycbor_profile/src',
    'extensions/geospatial/h3/src/h3lib/include',
    'extensions/acoustic/jansson/include',
    'extensions/network_extra/event/include',
    'extensions/network_extra/generated/libevent/include',
    *(f'extensions/databases/mongo-c-driver-{tree}/src/{library}/src'
      for tree in ('source', 'build') for library in ('libbson', 'libmongoc', 'common')),
)
PORTS = ('apr/include/libxml2', 'mpi', 'science/config', 'netlib/include',
         'thrlib/sokol', 'thrlib/generated', 'watt/inc')
ROOTS = tuple(COLLECTION / path for path in GENERATED) + tuple(map(Path, PORTS))


def is_header(path):
    # Watt-32's sys/werrno.h includes a DJGPP-generated errno definition file.
    return path.suffix.lower() == '.h' or str(path) == 'watt/inc/sys/djgpp.err'


def destination(root, name):
    path = PurePosixPath(name)
    if (path.is_absolute() or name != str(path) or '..' in path.parts or '\\' in name or
            ':' in name or not is_header(path) or not any(d in path.parents for d in ROOTS)):
        raise ValueError(f'Unexpected header path {name!r}')
    target = root / path
    if not target.resolve().is_relative_to(root):
        raise ValueError(f'Header outside working directory: {name!r}')
    return target


def pack(work, archive):
    work = Path(work).resolve(strict=True)
    headers = []
    for folder in ROOTS:
        base = work / folder
        if not base.resolve(strict=True).is_relative_to(work):
            raise ValueError(f'External include directory {folder}')
        count = len(headers)
        for source in sorted(base.rglob('*')):
            if source.is_symlink() and not source.resolve(strict=True).is_relative_to(work):
                raise ValueError(f'External symbolic link {source}')
            if not is_header(source.relative_to(work)):
                continue
            name = source.relative_to(work).as_posix()
            if not destination(work, name).is_file():
                raise ValueError(f'Invalid header {name}')
            headers.append((source, name))
        if len(headers) == count:
            raise ValueError(f'No headers in {folder}')
    with open(archive, 'wb') as raw, gzip.GzipFile(fileobj=raw, filename='', mode='wb', mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode='w|') as out:
            for source, name in headers:
                item = tarfile.TarInfo(name)
                item.size = source.stat().st_size
                with source.open('rb') as stream:
                    out.addfile(item, stream)
    return len(headers)


def unpack(archive, work):
    work = Path(work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    entries = {}
    with tarfile.open(archive, 'r:gz') as src:
        for item in src:
            if not item.isfile() or item.name in entries:
                raise ValueError(f'Unexpected tar entry {item.name!r}')
            path = destination(work, item.name)
            if path.is_symlink():
                raise ValueError(f'Cannot overwrite a symbolic link: {item.name!r}')
            entries[item.name] = (path, item)
        if not entries or any(not any(folder in Path(name).parents for name in entries)
                              for folder in ROOTS):
            raise ValueError('Missing include directory in headers archive')
        for path, item in entries.values():
            path.parent.mkdir(parents=True, exist_ok=True)
            with src.extractfile(item) as stream, path.open('wb') as out:
                shutil.copyfileobj(stream, out)
    return len(entries)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('operation', choices=('pack', 'unpack'))
    cli.add_argument('source', type=Path)
    cli.add_argument('target', type=Path)
    args = cli.parse_args()
    fn = pack if args.operation == 'pack' else unpack
    print(f'{args.operation}: {fn(args.source, args.target)} headers')
