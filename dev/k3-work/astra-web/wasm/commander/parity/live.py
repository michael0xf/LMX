#!/usr/bin/env python3
"""Drive an unpacked Linux Commander kit with a PTY and private Xvfb displays.

Run with Node.js 24, Python 3, python3-tk, xvfb, xauth and xdotool installed.
The default runs the terminal, bundled X11 client and Tk host separately.
"""
import argparse
from contextlib import contextmanager
import fcntl
import os
from pathlib import Path
import pty
import select
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
import termios
import time

NAME = 'livefolder'
F7, F10 = b'\033[18~', b'\033[21~'


@contextmanager
def session(kit, driver, device):
    with tempfile.TemporaryDirectory(prefix='lmx-live-') as tmp:
        root = Path(tmp).resolve()
        left, right = root / 'Left', root / 'Right'
        for folder in (left, right):
            folder.mkdir()
            (folder / (folder.name + '.txt')).write_text('Commander\n')
        env = dict(HOME=str(root), LMX_APP_DIR=str(root), TERM='xterm-256color',
                   LANG='C.UTF-8', PATH=os.environ['PATH'])
        gui = driver != 'terminal'
        if gui:
            env.update(DISPLAY=os.environ['DISPLAY'], XAUTHORITY=os.environ['XAUTHORITY'],
                       LMX_WASI_WINDOW=driver, LMX_PYTHON=os.environ.get('LMX_PYTHON', sys.executable))
        args = ['node', '--no-addons', kit / 'commander.mjs', '--gui' if gui else '--terminal', left, right]
        with subprocess.Popen(args, cwd=root, env=env, stdin=subprocess.DEVNULL if gui else device,
                              stdout=device, stderr=device, start_new_session=True) as child:
            try:
                yield child, left / NAME
                status = child.wait(timeout=15)
                if status:
                    raise RuntimeError(f'{driver} exited with status {status}')
                if not (left / NAME).is_dir() or (right / NAME).exists():
                    raise AssertionError(f'{driver}: F7 did not create the directory on the active panel')
                for folder in (left, right):
                    if (folder / (folder.name + '.txt')).read_text() != 'Commander\n':
                        raise AssertionError(f'{driver}: changed unrelated file in {folder.name}')
            finally:
                # Termination is error recovery only. A passing run exits by F10.
                if child.poll() is None:
                    try:
                        os.killpg(child.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    child.wait()


def terminal(kit):
    master, slave = pty.openpty()
    try:
        fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack('HHHH', 36, 160, 0, 0))
        original = termios.tcgetattr(slave)
        with session(kit, 'terminal', slave) as (child, created):
            def expect(*markers):
                stop = time.monotonic() + 25
                output = b''
                while not all(marker in output for marker in markers):
                    left = stop - time.monotonic()
                    if left <= 0 or not select.select([master], [], [], min(left, 0.25))[0]:
                        if left > 0 and child.poll() is None:
                            continue
                        raise AssertionError(f'Expected {markers}, last output {output[-1400:]!r}')
                    output = (output + os.read(master, 65536))[-1048576:]

            expect(b'Left.txt', b'Right.txt')
            os.write(master, F7)
            expect(b'Folder name')
            os.write(master, NAME.encode() + b'\r')
            expect(b'Y Confirm')
            if created.exists():
                raise AssertionError('Created a folder before confirmation')
            os.write(master, b'y')
            expect(b'Done', NAME.encode())
            os.write(master, F10)
            expect(b'\033[?1049l')
        if termios.tcgetattr(slave) != original:
            raise AssertionError('Terminal settings changed after exit')
    finally:
        os.close(master)
        os.close(slave)
    print('PTY: two panels, F7 confirmation, directory creation, F10 and terminal restoration passed', flush=True)


def gui(kit, driver):
    def xdo(*args):
        return subprocess.run(['xdotool', *args], capture_output=True, text=True, timeout=5, check=True)

    with tempfile.TemporaryFile() as log:
        try:
            with session(kit, driver, log) as (child, created):
                deadline = time.monotonic() + 35
                while time.monotonic() < deadline and child.poll() is None:
                    try:
                        matches = xdo('search', '--onlyvisible', '--name', '^LMX Commander$').stdout.split()
                    except subprocess.CalledProcessError as error:
                        if error.returncode != 1:
                            raise
                        matches = []
                    if matches:
                        break
                    time.sleep(.1)
                else:
                    raise AssertionError(f'{driver}: Commander did not open its window')
                if len(matches) != 1:
                    raise AssertionError(f'{driver}: expected one Commander window, found {matches}')
                # The private X server has no window manager. XTEST sends real
                # keyboard events to the focused window and its Tk children.
                xdo('windowfocus', '--sync', matches[0])
                xdo('sleep', '0.5', 'key', 'F7')
                xdo('type', '--delay', '90', NAME)
                xdo('key', '--delay', '150', 'Return', 'y')
                deadline = time.monotonic() + 20
                while not created.is_dir():
                    if time.monotonic() >= deadline or child.poll() is not None:
                        raise AssertionError(f'{driver}: directory creation failed')
                    time.sleep(.1)
                xdo('key', 'F10')
        except Exception:
            log.seek(max(0, log.tell() - 4096))
            print(log.read().decode('utf-8', 'replace'), file=sys.stderr)
            raise
    print(f'{driver}: visible window, keyboard, directory creation and clean F10 exit passed', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kit', type=Path, help='Root of the unpacked production ZIP')
    parser.add_argument('--mode', choices=['all', 'terminal', 'x11', 'tk'], default='all')
    parser.add_argument('--on-private-display', action='store_true', help=argparse.SUPPRESS)
    args = parser.parse_args()
    kit = args.kit.resolve(strict=True)
    if not (kit / 'commander.mjs').is_file():
        parser.error(f'Missing {kit / "commander.mjs"}')
    if args.on_private_display:
        if args.mode not in ('x11', 'tk') or not os.environ.get('XAUTHORITY'):
            parser.error('Expected an isolated Xvfb session')
        return gui(kit, args.mode)
    if args.mode in ('all', 'terminal'):
        terminal(kit)
    for driver in ('x11', 'tk'):
        if args.mode not in ('all', driver):
            continue
        missing = [name for name in ('xvfb-run', 'Xvfb', 'xauth', 'xdotool') if not shutil.which(name)]
        if missing:
            parser.error(f'Missing graphical test dependencies: {", ".join(missing)}')
        subprocess.run(['xvfb-run', '-a', '-s', '-screen 0 1600x1000x24 -nolisten tcp',
                        sys.executable, '-B', Path(__file__).resolve(), kit,
                        '--mode', driver, '--on-private-display'], check=True)


if __name__ == '__main__':
    main()
