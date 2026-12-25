"""Drive the collection through the real terminal, in a private tree."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

INS, ESC, DOWN, UP, HOME, END = '\033[2~', '\033', '\033[B', '\033[A', '\033[H', '\033[F'
F5, F6, F8 = '\033[15~', '\033[17~', '\033[19~'
MARKS, TOOLS = '\033m', '\033y'


def run(exe, output=None):
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        src, dst = tmp / 'Left', tmp / 'Right'
        tree = src / 'tree'
        (tree / 'a').mkdir(parents=True)
        dst.mkdir()
        (tree / 'a' / 'again').write_bytes(b'back')
        (tree / 'a' / 'omit').write_bytes(b'excluded')
        (tree / 'keep').write_bytes(b'K' * 150000)
        (src / 'single').write_bytes(b'alone')
        (dst / 'other').write_bytes(b'other')
        term = Terminal(exe, tmp)

        def do(seq, text, snapshot=None):
            term.send(seq)
            frame = term.wait(text)
            if snapshot and output:
                Path(output, snapshot + '.txt').write_bytes((frame.rstrip() + '\n').encode())
            return frame

        try:
            term.wait('single')
            do(DOWN + INS, '*tree')
            do('\r', '*keep')
            do(DOWN + INS, '/a')
            do('\r', 'again')
            do(DOWN + INS, '*again')
            do(HOME + '\r', 'keep')
            do('\r', 'single')
            do(END + INS, '3 selected')
            do('\t' + DOWN + INS, '*other')
            swapped = do('\025', '*other')
            assert swapped.index('*other') < swapped.index('*tree')
            do('\025\t', '3 selected')
            do(TOOLS, 'Калькулятор')
            frame = do(DOWN + '\r', 'Продолжить  CALC', 'collection')
            assert '+/demo/Left/tree/a/again' in frame
            assert '-/demo/Left/tree/a' in frame
            frame = do(DOWN * 2 + INS, '2 selected')
            assert '+/demo/Left/single' not in frame
            do(END + UP + '\r', 'Enter Calculate')
            do('0.1+0.2\r', 'Результат  0.3')
            do(ESC, '2 selected')
            do(MARKS, 'Выделения')
            do(F5, 'Group  COPY', 'group')
            do(DOWN * 2, '-/demo/Left/tree/a')
            do(ESC, 'Cancelled')
            assert not (dst / 'tree').exists()
            do(F5, 'Y Confirm')
            do('y', 'Done')
            assert (dst / 'tree' / 'keep').read_bytes() == b'K' * 150000
            assert (dst / 'tree' / 'a' / 'again').read_bytes() == b'back'
            assert not (dst / 'tree' / 'a' / 'omit').exists() and not (dst / 'again').exists()
            empty = do(MARKS, '0 selected')
            assert '+/demo/Left' not in empty and '-/demo/Left' not in empty
            do(ESC, 'single')
            do(HOME + DOWN + INS + '\r', '*keep')
            do(DOWN + INS + MARKS, '-/demo/Left/tree/a')
            frame = do(DOWN + INS, '1 selected')
            assert '-/demo/Left/tree/a' not in frame
            do('\r', '0 selected')
            do(F8, 'The collection is empty')
            do(ESC, 'keep')
            do(HOME + '\r', 'single')
            for attempt in range(2):
                do(END + INS + HOME + DOWN + '\r', 'keep')
                do(MARKS, 'Копировать сюда')
                do(DOWN * 3 + '\r', 'Group  COPY')
                if attempt:
                    conflict = do('y', 'R Retry')
                    assert 'S Skip' not in conflict
                    (tree / 'single').rename(tree / 'previous')
                    do('r', 'Done')
                else:
                    do('y', 'Done')
                assert (tree / 'single').read_bytes() == b'alone'
                do(HOME + '\r', 'single')
            do(END + INS + F6, 'Group  MOVE')
            do('y', 'Done')
            assert not (src / 'single').exists() and (dst / 'single').read_bytes() == b'alone'
            do('\t' + F8, 'Group  DELETE')
            do('y', 'Done')
            assert not (dst / 'other').exists() and (dst / 'single').exists()
            assert (tree / 'a' / 'omit').read_bytes() == b'excluded'
        finally:
            term.close()
    print('PASS: persistent collections, exclusion and restore, review/resume, group F5/F6/F8')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve(), sys.argv[2] if len(sys.argv) > 2 else None)
