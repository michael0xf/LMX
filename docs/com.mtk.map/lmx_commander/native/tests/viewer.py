"""A six-row viewer and an operation whose source changes after confirmation is requested."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

ESC, DOWN, UP, END = '\033', '\033[B', '\033[A', '\033[F'
F3, F4, F5, INS = '\033OR', '\033OS', '\033[15~', '\033[2~'
FIND, NEXT, PREVIOUS = '\x07', '\x0e', '\x10'


def run(exe):
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        left, right = tmp / 'Left', tmp / 'Right'
        left.mkdir()
        right.mkdir()
        source = left / 'Я {тест} 100%.txt'
        data = 'TEST test\r\n\n' + '\n'.join('ряд ' + str(i) for i in range(30)) + '\n'
        source.write_bytes(data.encode('utf8'))
        term = Terminal(exe, tmp)

        def do(seq, text):
            term.send(seq)
            return term.wait(text)

        try:
            term.wait(source.name)
            term.resize(96, 11)
            term.wait(source.name)
            screen = do(DOWN + F3, 'TEST test')
            assert '/demo/Left' in screen and '/demo/Right' not in screen
            assert '    2' in screen.splitlines()[4] and 'ряд' not in screen.splitlines()[4]
            do(FIND + 'test\r', '1:1 ')
            do(FIND + FIND, '1:6 ')
            do(NEXT, '1:1 ')
            do(PREVIOUS, '1:6 ')
            do(FIND + '\r', '1:1 ')
            do(FIND + UP, '1:6 ')
            for key, first in [('\x04', 2), ('\033[6~', 8), ('\033[<65;55;5M', 11)]:
                screen = do(key, '1:6 ')
                assert f'ряд {first}' in screen.splitlines()[3], screen
            do(ESC, '/demo/Right')
            screen = do(F3, '1:6 ')
            assert 'ряд 11' in screen.splitlines()[3], screen
            do(FIND + 'РяД 22\r', '25:1 ')
            edited = do(F4, 'Edit  ')
            assert '25:1 ' in edited and 'ряд 22' in edited
            do(END + '!', 'ряд 22!')
            assert source.read_bytes() == data.encode('utf8')
            do(ESC, 'DISCARD CHANGES')
            do('Y', '/demo/Right')
            do(INS + F5, 'Group  COPY')
            source.rename(tmp / 'before')
            source.write_bytes(b'changed')
            do('Y', 'Stale plan')
            assert not (right / source.name).exists()
            do(F5, 'Y Confirm')
            do('Y', 'Done')
            assert (right / source.name).read_bytes() == b'changed'
        finally:
            term.close()
    print('PASS: wrap, reverse, Unicode, independent page and wheel offsets, resume, edit and stale plan')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
