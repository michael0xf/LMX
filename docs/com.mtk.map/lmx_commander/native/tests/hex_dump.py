"""Run with python3 -B hex_dump.py COMMANDER."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from terminal import Terminal

F2, ESC = '\033OQ', '\033'


def exercise(exe, root):
    left, right = root / 'Left', root / 'Right'
    left.mkdir(); right.mkdir()
    src = left / 'bytes.bin'
    original = bytes(range(32)) + b'LMX\xff'
    src.write_bytes(original)
    ui = Terminal(exe, root)
    ui.resize(156, 36)
    try:
        ui.wait('bytes.bin', 30)
        ui.send('\033[B')
        ui.send('\033y\007')
        ui.send('hex-дамп\t\r\r')
        frame = ui.wait('Hex dump', 8)
        assert '00000000' in frame and '00 01 02' in frame
        ui.send(F2)
        ui.wait('Сохранено', 8)
        dump = (right / 'bytes.bin.hex.txt').read_text()
        assert dump.startswith('00000000  00 01 02')
        assert '00000010' in dump and '4C 4D 58 FF' in dump
        assert 'LMX.' in dump, dump
        assert src.read_bytes() == original
        ui.send(ESC)
        ui.wait('bytes.bin', 6)
    finally:
        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as temp:
        exercise(Path(sys.argv[1]).resolve(), Path(temp))
    print('PASS hex dump offsets, bytes, ASCII and source preservation')
