"""Run one explicit command under the configured common lock; never grant a permit."""
from __future__ import annotations
import argparse
import os
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo_root', type=Path)
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if not args.command:
        parser.error('an explicit command is required')
    root = args.repo_root.resolve()
    sys.path.insert(0, str(root))
    from tools.lmx_dev.runner import Runner, Unavailable, machine_lock
    config_path = Path(os.environ.get('LMX_DEV_CONFIG') or root / 'build/lmx_dev/config.json')
    try:
        config = Runner(root, config_path).load()
    except Unavailable as error:
        print('UNAVAILABLE: ' + str(error), file=sys.stderr)
        return 3
    try:
        with machine_lock(Path(config['lock']), [Path(p) for p in config.get('busy_markers', [])]):
            return subprocess.call(args.command)
    except Unavailable:
        return 75


if __name__ == '__main__':
    raise SystemExit(main())
