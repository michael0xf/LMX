"""Run the SDL keyboard scenario with the test build from gui/check.sh.

python3 -B tests/machine_sdl.py CAPTURES/bin/lmx_commander TREE/product/lmx
"""
from pathlib import Path
from subprocess import run
import os
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from machine_console import win_env
from check_machine import network, policy


def check(commander, owner, root):
    left, right = root / 'Left', root / 'Right'
    left.mkdir()
    right.mkdir()
    (left / 'near.txt').touch()
    (right / 'local.txt').touch()
    with network(owner, root) as (share, doc, config):
        policy(doc, 'see read write')
        remote = share / 'order.lmx'
        original = b'order:\r\n    id: "SDL-728"\r\n' + b'# line of text for a transfer\r\n' * 560
        remote.write_bytes(original)
        env = dict(config, SDL_VIDEO_DRIVER='dummy', LMX_SDL_MACHINE='1',
                   LMX_LEFT='Left', LMX_RIGHT='Right', HOME=str(root), TMPDIR=str(root),
                   LC_ALL='en_US.UTF-8' if sys.platform == 'darwin' else 'C.UTF-8',
                   PATH='/usr/bin:/bin')
        if os.name == 'nt':
            env = win_env(root, env)
        run([commander], cwd=root, env=env, check=True, timeout=120)
        expected = '# правка\r\n'.encode() + original
        assert remote.read_bytes() == expected, 'F4 did not publish the edited bytes on the owner'
        assert (left / 'order.lmx').read_bytes() == expected, 'F5 did not copy the saved version'
        assert sorted(p.name for p in right.iterdir()) == ['local.txt']
        assert not list(root.glob('.lmx-part-*')), 'private preview still exists'
        print('PASS SDL Alt+F2 remote panel, F3 opposite, F4/F2 UTF-8 save and F5 download')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve())
