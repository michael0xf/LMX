"""Open the same Mix workspace on each side, with two private command logs."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

F2, DOWN, UP, ESC = '\033OQ', '\033[B', '\033[A', '\033'
ENTER, TOGGLE, BACK, FORWARD = '\r', '\x0f', '\x02', '\x06'


def run(exe, output=None):
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        for side in ('Left', 'Right'):
            (root / side).mkdir()
            (root / side / (side + '.txt')).touch()
        term = Terminal(exe, root)

        def press(keys, text):
            term.send(keys)
            return term.wait(text)

        try:
            term.resize(132, 24)
            term.wait('Right.txt')
            page = press(F2 + DOWN + ENTER, 'echo Микс')
            assert all(word in page for word in ['Вложенная рабочая область', 'Справка',
                                                 'Фотографии', 'Черновик', 'Right.txt'])
            press(ENTER + '\t' + DOWN, 'Ctrl+O Terminal')
            hidden = press(TOGGLE, 'echo Микс')
            assert 'Фотографии' not in hidden and 'Right.txt' in hidden
            ran = press(ENTER, '[exit 0]')
            assert any(row.strip() == 'Микс' for row in ran.splitlines()), ran
            press(ESC, 'Enter Focus')
            press(BACK, 'Меню пользователя')
            again = press(FORWARD, '[exit 0]')
            assert 'Фотографии' not in again and 'Right.txt' in again
            press(UP + ENTER, 'Справка   Enter')
            press(ESC, '[exit 0]')
            page = press('\t' + F2 + DOWN + ENTER, 'echo Микс')
            assert page.count('Вложенная рабочая область') == 2 and page.count('Фотографии') == 1
            if output:
                Path(output, 'nested.txt').write_bytes((page.rstrip() + '\n').encode())
            press(ENTER + TOGGLE + ENTER, '[exit 0]')
            if term.frame().count('[exit 0]') < 2:
                term.wait('[exit 0]')
            assert term.frame().count('[exit 0]') == 2
            press(ESC, 'Enter Focus')
            outside = press(TOGGLE, '>')
            assert '[exit 0]' not in outside and 'Микс' not in outside
            press(TOGGLE, '[exit 0]')
        finally:
            term.close()
    print('PASS: two nested Mix workspaces, local keys, child input, history and isolated logs')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve(), sys.argv[2] if len(sys.argv) > 2 else None)
