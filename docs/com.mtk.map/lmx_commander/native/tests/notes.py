"""The session notebook is a shared list, never a terminal command."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

ESC, INS, UP, DOWN, HOME, END = '\033', '\033[2~', '\033[A', '\033[B', '\033[H', '\033[F'
MARKS, TOOLS = '\033m', '\033y'
NOTES = TOOLS + DOWN * 3 + '\r'


def run(exe):
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        left, right = tmp / 'Left', tmp / 'Right'
        dest = left / 'dest'
        dest.mkdir(parents=True)
        right.mkdir()
        (left / 'single').write_text('changed')
        (dest / 'single').write_text('alone')
        (right / 'other').write_text('opposite file')
        term = Terminal(exe, tmp)

        def press(keys, text):
            term.send(keys)
            return term.wait(text)

        try:
            term.wait('single')
            press('\t' + END + INS + '\t', '*other')
            press(END + INS + HOME + DOWN + '\r', '/demo/Left/dest')
            press(MARKS, 'Копировать сюда')
            press(DOWN * 3 + '\r', 'Group  COPY')
            press('y', 'R Retry')
            press(ESC, 'Cancelled')
            assert (dest / 'single').read_text() == 'alone'
            review = press(NOTES, 'Продолжить  NOTES')
            assert '+/demo/Left/single' in review
            cleared = press(DOWN + '\r', '0 selected')
            assert 'Продолжить  NOTES' in cleared and '*other' in cleared
            press('\r', '+ Новая строка')
            press('окно\r', '1  окно')
            press(INS, 'Enter Save')
            press('touch ran\r', '2  touch ran')
            press(HOME + '\r', '? окно')
            press(HOME + 'Левое ' + '\r', '1  Левое окно')
            press('\r', '? Левое окно')
            press(' черновик', '? Левое окно черновик')
            cancelled = press(ESC, '1  Левое окно')
            assert 'черновик' not in cancelled
            press('\002', 'Выделения')
            press('\006', '2  touch ran')
            press(ESC, '/demo/Left/dest')
            press(NOTES, '1  Левое окно')
            review = press('\t' + MARKS, '+/demo/Right/other')
            assert '1  Левое окно' in review
            press(DOWN + '\r', '0 selected')
            press(ESC, 'other')
            # An opposite preview temporarily occupies the notes panel.
            preview = press(END + '\r', 'opposite file')
            assert any("View  /demo/Right" in row[:47] for row in preview.splitlines())
            assert 'Левое окно' not in preview
            restored = press(ESC, '1  Левое окно')
            assert '2  touch ran' in restored
            assert press(NOTES, 'Enter Edit').count('Левое окно') == 2
            assert press(HOME + '\r' + END + '!\r', 'Левое окно!').count('Левое окно!') == 2
            press(ESC, 'other')
            press(END + INS, '*other')
            press('\033OQ' + DOWN + '\r', 'Продолжить  SAMPLE')
            press(END + UP + '\r', 'echo Микс')
            assert not (tmp / 'ran').exists() and not (dest / 'ran').exists()
        finally:
            term.close()
        # A new process must not inherit the notebook.
        term = Terminal(exe, tmp)
        try:
            term.wait('single')
            fresh = press(NOTES, '+ Новая строка')
            assert 'Левое окно' not in fresh and 'touch ran' not in fresh
        finally:
            term.close()
    print('PASS: HERE conflict, clear/resume NOTES, independent marks, UTF-8 edit, history and F3 restore')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
