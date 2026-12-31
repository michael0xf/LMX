"""Stage pinned Alpine RV64 libraries for linking and QEMU only."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys

from musl_runtime import checked_file, copy_apk


def stage(dest, cache):
    cache.mkdir(parents=True, exist_ok=True)
    lib = dest / 'lib'
    lib.mkdir(parents=True)

    def unpack(line):
        digest, repo, name, *members = line.split()
        url = f'https://dl-cdn.alpinelinux.org/alpine/v3.24/{repo}/riscv64/{name}'
        apk = checked_file(url, digest, cache)
        files = dict(item.split('=', 1) for item in members)
        if not files and '-dev-' not in name:
            raise ValueError(f'No libraries selected from {name}')
        copy_apk(apk, lib if files else dest, files)

    rows = Path(__file__).with_name('graphics-apks.txt').read_text().splitlines()
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(unpack, rows))


if __name__ == '__main__':
    stage(Path(sys.argv[1]), Path(sys.argv[2]))
