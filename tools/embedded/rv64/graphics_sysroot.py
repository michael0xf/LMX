"""Stage the RV64 build of the shared Alpine GUI runtime and its notices."""
from pathlib import Path
import sys

from musl_runtime import stage_runtime


def stage(dest, cache):
    pins = {}
    for row in Path(__file__).with_name('graphics-apks.txt').read_text().splitlines():
        digest, repo, name = row.split()
        if (repo, name) in pins:
            raise ValueError(f'Duplicate RV64 APK: {name}')
        pins[repo, name] = digest
    stage_runtime(dest, cache, 'riscv64', pins)


if __name__ == '__main__':
    stage(Path(sys.argv[1]), Path(sys.argv[2]))
