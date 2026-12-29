"""Run with python3 -B line_endings.py COMMANDER."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from terminal import Terminal

F2, F4, F5, ESC = '\033OQ', '\033OS', '\033[15~', '\033'


def exercise(exe, root):
    left, right = root / 'Left', root / 'Right'
    left.mkdir(); right.mkdir()
    src = left / 'mixed.txt'
    original = b'one\r\ntwo\rthree\nfour'
    src.write_bytes(original)
    ui = Terminal(exe, root)
    ui.resize(156, 36)

    def open_panel():
        ui.send('\033y\007')
        ui.send('переносы строк\t\r\r')
        return ui.wait('Результат', 8)

    try:
        ui.wait('mixed.txt', 30)
        ui.send('\033[B')
        open_panel()
        ui.send(F2)
        ui.wait('Сохранено', 8)
        lf = right / 'mixed.txt.lf.txt'
        assert lf.read_bytes() == b'one\ntwo\nthree\nfour'

        ui.send(F4)
        ui.wait('CRLF', 6)
        ui.send(F2)
        ui.wait('Сохранено', 8)
        crlf = right / 'mixed.txt.crlf.txt'
        assert crlf.read_bytes() == b'one\r\ntwo\r\nthree\r\nfour', crlf.read_bytes()

        ui.send(F4)
        ui.wait('CR', 6)
        ui.send(F2)
        ui.wait('Сохранено', 8)
        cr = right / 'mixed.txt.cr.txt'
        assert cr.read_bytes() == b'one\rtwo\rthree\rfour', cr.read_bytes()
        assert src.read_bytes() == original
        ui.send(ESC)
        ui.wait('mixed.txt', 6)
    finally:
        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as temp:
        exercise(Path(sys.argv[1]).resolve(), Path(temp))
    print('PASS line-ending conversion, all formats and source preservation')
