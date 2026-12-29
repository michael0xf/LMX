"""Exercise byte counts, cancellation and file replacement through a real PTY."""
from collections import Counter
from pathlib import Path
import os
import re
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from terminal import Terminal

OPEN = '\033y\007гистограмма\t\r\r'
F4, F5, ESC = '\033OS', '\033[15~', '\033'


def run(exe, root):
    source = root / 'Left' / 'binary'
    peer = root / 'Right'
    source.parent.mkdir()
    peer.mkdir()
    data = bytes(range(256)) * 256 + b'\xff\x00\x00'
    source.write_bytes(data)
    stamp = source.stat().st_mtime_ns
    t = Terminal(exe, root)
    try:
        t.resize(148, 35)
        t.wait('binary', timeout=45)
        t.send(OPEN)
        t.wait('Выберите доступный локальный файл')
        t.send(ESC)
        t.wait('binary')
        t.send('\033[B' + OPEN)
        frame = t.wait('Разных 256')
        counts = {}
        for _ in range(16):
            for key, n in re.findall(r'^\s*([0-9A-F]{2})  (\d+)  [0-9.]+%', frame, re.M):
                counts[int(key, 16)] = int(n)
            if 'Байт FF' in frame:
                break
            t.send('\033[6~')
            frame = t.wait('Байт ')
        assert counts == Counter(data) and sum(counts.values()) == len(data), (counts, frame)
        assert source.read_bytes() == data and source.stat().st_mtime_ns == stamp
        source.write_bytes(b'')
        t.wait('Файл изменён')
        t.send(F5)
        t.wait('Разных 0')
        t.send(F4)
        t.wait('Нет встреченных байтов')
        t.send(F4)
        t.wait('00  0  0.00%')
        with source.open('wb') as stream:
            stream.truncate(1 << 33)
        t.send(F5)
        until = monotonic() + 8
        while monotonic() < until:
            if t.read_output(.1) and 'Подсчёт ·' in t.frame():
                break
        else:
            raise AssertionError('No progress on a large input')
        t.send(ESC)
        t.wait('Подсчёт прерван')
        source.write_bytes(b'Z')
        t.send(F5)
        t.wait('Разных 1')
        t.send(F4)
        t.wait('5A  1  100.00%')
        t.send(ESC)
        t.wait('binary')
        assert source.read_bytes() == b'Z' and not list(peer.iterdir())
    finally:
        t.close()


def compare(exe, root):
    a, b = root / 'Left/a.bin', root / 'Right/b.bin'
    for path, data in ((a, b'AABA'), (b, b'ABBA')):
        path.parent.mkdir()
        path.write_bytes(data)
    stamps = [p.stat().st_mtime_ns for p in (a, b)]
    t = Terminal(exe, root)
    try:
        t.resize(156, 36)
        t.wait('b.bin', timeout=45)
        t.send('\033[B\t\033[B\t' + OPEN)
        t.wait('Разных 2', occurrences=2)
        t.send(F4)
        frame = t.wait('Только встреченные')
        bars = re.findall(r'4[12]  \d  \d+\.\d+% +(#+)', frame)
        assert len(bars) == 4, frame
        # Left counts are 3:1. Both right counts are at their own peak.
        assert len(bars[0]) // 3 == len(bars[2]) and bars[0] == bars[1] == bars[3], frame
        for value in ('41  3  75.00%', '41  2  50.00%', '42  1  25.00%', '42  2  50.00%'):
            assert value in frame, frame
        t.send('\033[18~')
        t.wait('Байт 42')
        t.send('\025\033OR')
        frame = t.wait('Гистограмма · a.bin')
        assert 'b.bin' not in frame, frame
        t.send('\t')
        t.wait('Гистограмма · b.bin')
        assert b.read_bytes() == b'ABBA' and b.stat().st_mtime_ns == stamps[1]
        # Replace only the peer. Neither size nor mtime reveals this change.
        new = b.with_suffix('.new')
        new.write_bytes(b'BAAA')
        os.utime(new, ns=(stamps[1], stamps[1]))
        new.replace(b)
        frame = t.wait('Файл изменён')
        assert '50.00%' not in frame, frame
        t.send(F5)
        t.wait('Разных 2')
        t.send(F4)
        frame = t.wait('Только встреченные')
        assert '41  3  75.00%' in frame and '42  1  25.00%' in frame, frame
        t.send('\033[18~')
        t.wait('Других различий')
        assert a.read_bytes() == b'AABA' and b.read_bytes() == b'BAAA'
        assert [p.stat().st_mtime_ns for p in (a, b)] == stamps
        assert all(list(p.parent.iterdir()) == [p] for p in (a, b))
        t.send(ESC)
        t.wait('a.bin')
    finally:
        t.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('python3 histogram.py /path/to/lmx_commander')
    with TemporaryDirectory() as tmp:
        run(Path(sys.argv[1]).resolve(), Path(tmp))
    with TemporaryDirectory() as tmp:
        compare(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS all 256 bins, boundary, empty file, replacement, cancel, retry and peer replacement')
