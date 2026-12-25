"""ZIP list through two real panels. zipfile only creates the fixtures."""
from pathlib import Path
import os
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile

sys.dont_write_bytecode = True
from terminal import Terminal

ESC, DOWN, HOME, END = '\033', '\033[B', '\033[H', '\033[F'
ARCHIVE = '\033y' + DOWN * 4 + '\r'


def run(exe):
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        left, right = root / 'Left', root / 'Right'
        left.mkdir()
        right.mkdir()
        with ZipFile(left / 'a.zip', 'w', compression=ZIP_DEFLATED) as archive:
            for entry in ['touch ran', 'inside/', 'inside/Микс.txt', '../untouched']:
                archive.writestr(entry, b'body is private')
        with ZipFile(right / 'b.ZIP', 'w') as archive:
            for i in range(40):
                archive.writestr(f'row-{i:02d}', b'no extraction')
        with ZipFile(left / 'b.zip', 'w'):
            pass
        (left / 'c.zip').write_bytes(b'not a ZIP')
        (left / 'd.zip').symlink_to('a.zip')
        os.mkfifo(left / 'e.zip')
        with ZipFile(left / 'f.zip', 'w') as archive:
            archive.writestr('hide\033[2J', b'control')
        with ZipFile(left / 'g.zip', 'w') as archive:
            archive.writestr('x' * 1025, b'long name')
        with ZipFile(left / 'h.zip', 'w') as archive:
            for i in range(10001):
                archive.writestr(str(i), b'')
        with (left / 'i.zip').open('wb') as f:
            f.truncate(33554433)
        term = Terminal(exe, root)

        def press(keys, expected):
            term.send(keys)
            return term.wait(expected)

        try:
            term.wait('a.zip')
            first = press(DOWN + ARCHIVE, 'ZIP   4 entries')
            assert first.index('touch ran') < first.index('inside/') < first.index('inside/Микс.txt')
            assert 'body is private' not in first and 'b.ZIP' in first
            press('\r', 'ZIP list only')
            press('\033[19~', 'ZIP list only')  # F8 cannot act on the hidden directory.
            press('\002', 'Калькулятор')
            press('\006', 'inside/Микс.txt')
            both = press('\t' + DOWN + ARCHIVE, 'ZIP   40 entries')
            assert 'inside/Микс.txt' in both and 'row-00' in both
            assert 'inside/Микс.txt' in press(END, 'row-39')
            press(ESC, 'b.ZIP')
            press('\t' + ESC, 'c.zip')
            press(HOME + DOWN * 2 + ARCHIVE, 'ZIP   0 entries')
            press(ESC, 'c.zip')
            for index in range(3, 10):
                blocked = press(HOME + DOWN * index + ARCHIVE, 'Cannot list ZIP')
                assert 'entries   List only' not in blocked and 'row-39' not in blocked
                press(ESC, 'a.zip')
            assert (left / 'a.zip').is_file()
            assert not any((p / 'ran').exists() for p in (root, left, right))
            assert not (left / 'inside').exists() and not (root / 'untouched').exists()
        finally:
            term.close()
    print('PASS: ZIP names, two panels, history, empty/invalid archives, size limits and inert rows')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
