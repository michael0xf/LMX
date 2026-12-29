"""Run with python3 -B url_codec.py COMMANDER."""
import sys
import urllib.parse
from pathlib import Path
from tempfile import TemporaryDirectory

from terminal import Terminal

F2, F4, ESC = '\033OQ', '\033OS', '\033'


def exercise(exe, root):
    left, right = root / 'Left', root / 'Right'
    left.mkdir(); right.mkdir()
    src = left / 'query.txt'
    original = 'name Михаил & note=a+b/c?'.encode('utf-8')
    src.write_bytes(original)
    ui = Terminal(exe, root)
    ui.resize(156, 36)

    def open_panel():
        ui.send('\033y\007')
        ui.send('url-кодирование\t\r\r')
        return ui.wait('Результат', 8)

    try:
        ui.wait('query.txt', 30)
        ui.send('\033[B')
        open_panel()
        ui.send(F2)
        ui.wait('Сохранено', 8)
        encoded = (right / 'query.txt.url.txt').read_text()
        assert urllib.parse.unquote(encoded) == original.decode('utf-8')
        assert ' ' not in encoded and '+' not in encoded

        ui.send(F4)
        ui.wait('Декодирование', 6)
        ui.send(F2)
        ui.wait('Сохранено', 8)
        assert (right / 'query.txt.decoded.txt').read_bytes() == original
        assert src.read_bytes() == original
        ui.send(ESC)
        ui.wait('query.txt', 6)
    finally:
        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as temp:
        exercise(Path(sys.argv[1]).resolve(), Path(temp))
    print('PASS URL encoding, decoding, UTF-8 and source preservation')
