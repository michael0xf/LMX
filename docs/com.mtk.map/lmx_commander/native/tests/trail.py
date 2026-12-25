"""Exercise two independent panel histories through the real keystrokes."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

BACK, FORWARD, SWAP = '\x02', '\x06', '\x15'
DOWN, ENTER, TAB, ESC = '\033[B', '\r', '\t', '\033'
F9, TOOLS = '\033[20~', '\033y'


def run(exe, output=None):
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        left, right = tmp / 'Left', tmp / 'Right'
        left.mkdir()
        right.mkdir()
        for i in range(24):
            (left / ('dir%02d' % i)).mkdir()
        (left / 'dir21' / 'old.txt').touch()
        (right / 'other.txt').touch()
        term = Terminal(exe, tmp)

        def do(keys, text):
            term.send(keys)
            return term.wait(text)

        try:
            term.resize(160, 20)
            term.wait('dir00')
            initial = do(DOWN * 22, '23 / 25')
            do(ENTER, 'old.txt')
            do(TAB + TOOLS, 'Калькулятор')
            previous = do(TAB + BACK, '23 / 25')
            assert ' > dir21' in previous.splitlines()[2], previous
            assert 'Калькулятор' in previous
            assert initial.splitlines()[3][:24] == previous.splitlines()[3][:24]
            assert b'\x1b[90;44mdir21' in term.raw.rsplit(b'\x1b[2J', 1)[-1]
            do(FORWARD, 'old.txt')
            do(BACK + ENTER, 'old.txt')
            branch = do(BACK + DOWN + ENTER, '/demo/Left/dir22')
            assert 'dir21' not in branch.splitlines()[2], branch
            do(FORWARD, '/demo/Left/dir22')
            do(BACK, '24 / 25')
            (left / 'dir22').rmdir()
            failed = do(FORWARD, 'Cannot open directory')
            assert '24 / 25' in failed, failed
            (left / 'dir22').mkdir()
            do(FORWARD, '/demo/Left/dir22')
            do(F9 + ENTER, 'Сортировка')
            files = do(DOWN + ENTER, 'Копировать сюда')
            assert 'Панель > Файлы' in files.splitlines()[2], files
            menu = do(BACK, 'Сортировка')
            assert 'Панель > Файлы' in menu.splitlines()[2], menu
            assert b'\x1b[90;44m' + 'Файлы'.encode() in term.raw.rsplit(b'\x1b[2J', 1)[-1]
            if output:
                Path(output, 'trail.txt').write_bytes((menu.rstrip() + '\n').encode())
            do(FORWARD, 'Копировать сюда')
            changed = do(BACK + DOWN * 2 + ENTER, 'Исходный порядок')
            assert 'Панель > Сортировка' in changed.splitlines()[2]
            assert 'Файлы' not in changed.splitlines()[2]
            do(SWAP + BACK, 'Сортировка')
            other = do(TAB + BACK, 'other.txt')
            assert 'Панель' in other and '/demo/Right > Tools' in other.splitlines()[2]
            assert all('Калькулятор' not in row[:79] for row in other.splitlines())
            resumed = do(FORWARD, 'Калькулятор')
            assert any('Калькулятор' in row[:79] for row in resumed.splitlines())
            assert 'other.txt' not in resumed
            do(ESC, 'other.txt')
        finally:
            term.close()
    print('PASS: Ctrl+B/Ctrl+F, position, coloured tail, new branch, missing path, two trail owners')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve(), sys.argv[2] if len(sys.argv) > 2 else None)
