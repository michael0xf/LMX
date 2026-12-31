"""Watch the ANSI busy ring during a real checksum operation in a PTY."""
import os
from pathlib import Path
import re
import select
import sys
from tempfile import TemporaryDirectory
import time

from keyboard_terminal import CLEAR, Terminal

DOT = b'\x1b[44;38;2;'
WHITE = re.compile(rb'\x1b\[(\d+);(\d+)H\x1b\[44;38;2;255;255;255m' + '●'.encode())


def exercise(exe):
    with TemporaryDirectory() as name:
        root = Path(name)
        ui = Terminal(exe, root)
        try:
            ui.send(expect='Left.txt', timeout=45)
            assert DOT not in ui.raw
            # A sparse file gives the checksum loop enough work to span
            # several animation ticks without storing its contents.
            with (root / 'Left/Left.txt').open('wb') as f:
                f.truncate(256 << 20)
            ui.send('\x1b[B', 'Left.txt')
            os.write(ui.master, b'application: "CHECKSUMS"\r')
            # Terminal.send retains only the final frame. Observe the
            # intermediate overlays, including those between redraws.
            deadline = time.monotonic() + 45
            data = bytearray()
            while time.monotonic() < deadline:
                if select.select([ui.master], [], [], 0.2)[0]:
                    data.extend(os.read(ui.master, 65536))
                elif b'CRC32' in data:
                    break
            last = data.rsplit(CLEAR, 1)[-1]
            assert b'CRC32' in last and DOT not in last, last[-380:]
            phases = set()
            for ring in re.findall(rb'\x1b7(.*?)\x1b8', data, re.S):
                if DOT in ring:
                    assert ring.count(DOT) == 8, ring
                    bright = WHITE.findall(ring)
                    assert len(bright) == 1, ring
                    phases.add(bright[0])
            assert 1 < len(phases) <= 8, phases
            ui.send('\x1b', 'Left.txt')
            assert DOT not in ui.raw
        finally:
            ui.close()
    print(f'PASS terminal busy ring, {len(phases)} positions and a clean final frame')


if __name__ == '__main__':
    exercise(Path(sys.argv[1]).resolve())
