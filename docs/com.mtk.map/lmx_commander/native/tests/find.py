"""Global search from the native viewer through an isolated PTY."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

DOWN, UP, HOME, END = '\033[B', '\033[A', '\033[H', '\033[F'
F3, F4, ESC, FIND = '\033OR', '\033OS', '\033', '\x07'
SAVE, BOOKMARKS, TAB, ENTER = '\033b', '\033t', '\t', '\r'


def run(exe):
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        left, right = tmp / 'Left', tmp / 'Right'
        left.mkdir()
        right.mkdir()
        a, b = left / 'a.txt', right / 'b.txt'
        a.write_text('TEST test\r\n\n' + '\n'.join('ряд ' + str(i) for i in range(30)) + '\n', encoding='utf8')
        b.write_text('intro\nметка тест\nTEST\n', encoding='utf8')
        (left / 'empty.txt').touch()
        tty = Terminal(exe, tmp)

        def do(keys, expected):
            tty.send(keys)
            return tty.wait(expected)

        try:
            tty.wait(a.name)
            do(DOWN + F3, 'TEST test')
            do(FIND + 'РяД 22\r', '25:1 ')
            page = do(FIND + TAB, '1 matches')
            assert '2.a.txt:25  ряд 22' in page, page
            do(ENTER, '25:1 ')
            do(SAVE, 'Bookmark saved')
            do(ESC, '/demo/Right')
            page = do(DOWN + F3, 'View  ')
            assert not any(line[48:].strip() == '1' for line in page.splitlines()), page
            do(ESC, '/demo/Right')
            page = do(TAB + DOWN + F3, 'метка тест')
            assert not any(line[:47].strip() == '4' for line in page.splitlines()), page
            page = do(FIND + 'TeSt' + TAB, '3 matches')
            assert page.count('2.a.txt:1  TEST test') == 2 and '1.b.txt:3' in page, page
            do(ESC, '1:1 ')
            page = do(FIND + TAB + END + ENTER, '1:6 ')
            assert 'TEST test' in page and '/demo/Right' in page, page
            do(FIND + ENTER, '1:1 ')
            do(F4 + '!', '!TEST test')
            do(FIND + '!test' + TAB, '1 matches')
            do(ENTER, '1:1 ')
            do(FIND + 'метка' + TAB + ENTER, 'Save changes')
            do(ESC, '!TEST test')
            do(ESC, 'DISCARD CHANGES')
            do('Y', '/demo/Left')
            assert a.read_text(encoding='utf8').startswith('TEST test')
            do(BOOKMARKS + DOWN * 2 + ENTER, 'TEST test')
            do(FIND + ENTER, 'Find text')
            do(ESC, 'TEST test')
            do(FIND + 'метка' + TAB, '1 matches')
            b.rename(right / 'old')
            b.write_text('new', encoding='utf8')
            do(ENTER, 'File changed')
            do(ESC, 'TEST test')
            do(FIND + TAB, '1 files changed or missing')
            do(ESC, 'TEST test')
        finally:
            tty.close()
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        left, right = tmp / 'Left', tmp / 'Right'
        left.mkdir()
        right.mkdir()
        edge = left / 'large.txt'
        # The second needle straddles both a 64 KiB read and a pump boundary.
        edge.write_bytes(b'x' * 65532 + b'\nxYzAbc\n' + b'x' * 458744 + b'\nxYzAbc\n')
        (left / 'other.txt').write_text('other', encoding='utf8')
        tty = Terminal(exe, tmp)
        try:
            tty.wait('large.txt')
            do(DOWN + F3, 'View  ')
            do(ESC, '/demo/Right')
            do(DOWN + F3, 'other')
            page = do(FIND + 'XYZabc' + TAB, '2 matches')
            assert 'large.txt:2  xYzAbc' in page and 'large.txt:4  xYzAbc' in page, page
            page = do(END + ENTER, '4:1 ')
            assert 'large.txt' in page and 'xYzAbc' in page, page
            do(FIND + 'xyzabc' + TAB, '2 matches')
            # F10 must work while the list has the focus.
        finally:
            tty.close()
    print('PASS: global search, side, repeated hits, Unicode, stale paths, unsaved text and bookmarks')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
