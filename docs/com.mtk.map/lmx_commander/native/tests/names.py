"""Find only moves a list cursor. All names and documents are private fixtures."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

F2, F9, TOOLS = '\033OQ', '\033[20~', '\033y'
FIND, NEXT, PREV = '\x07', '\x0e', '\x10'
TAB, ESC, ENTER, UP, DOWN = '\t', '\033', '\r', '\033[A', '\033[B'


def run(exe):
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        left, right = tmp / 'Left', tmp / 'Right'
        left.mkdir()
        right.mkdir()
        (left / 'Лес').mkdir()
        (left / 'Лес-01.txt').write_text('do not open', encoding='utf8')
        (left / 'Лес-02.txt').write_text('another', encoding='utf8')
        (right / 'Лес-03.txt').write_text('opposite', encoding='utf8')
        (right / 'Прочее').touch()
        tty = Terminal(exe, tmp)

        def do(keys, text):
            tty.send(keys)
            return tty.wait(text)

        try:
            tty.wait('Лес-01')
            # The partial command and its cursor survive search and cancellation.
            do('ABC\033[D' + FIND, 'Find rows')
            do('лес' + ESC, '> ABC')
            do('!', '> AB!C')
            do(ESC, 'Лес-01')
            do(FIND + 'леС' + ENTER, '2 / 4')
            do(NEXT, '3 / 4')
            do(NEXT, '4 / 4')
            do(NEXT, '2 / 4')
            do(PREV, '4 / 4')
            do(FIND + UP, '3 / 4')
            page = do(FIND + 'ЛЕС-01' + TAB, 'Matches 1')
            assert 'Лес-01.txt' in page
            page = do(ENTER, '3 / 4')
            assert 'do not open' not in page and '/demo/Left' in page
            # One selection navigates to the command. A second Enter runs FIND.
            do(F9 + FIND + 'Right' + ENTER, '7 / 7')
            do(ENTER, 'Поиск имён')
            page = do(FIND + 'пОиСК' + ENTER, '6 / ')
            assert 'Find names' not in page
            do(ENTER, 'Find names')
            page = do('лес' + ENTER, 'Matches 1')
            assert '2.2  Лес-03.txt' in page
            page = do(ENTER, '2 / 3')
            assert 'opposite' not in page and '/demo/Right' in page
            # The left menu targets the left snapshot from the right panel.
            do(F9 + ENTER + FIND + 'поиск' + ENTER + ENTER, 'Find names')
            page = do('ЛеС' + ENTER, 'Matches 3')
            assert '1.2  Лес' in page and '1.4  Лес-02.txt' in page
            page = do(ENTER, '2 / 4')
            assert '/demo/Left/Лес' not in page and 'Лес-02.txt' in page
            do(F2 + FIND + 'поиск' + ENTER + ENTER, 'Find names')
            page = do('ЛеС' + TAB, 'Matches 4')
            assert '1.2  Лес' in page and '2.2  Лес-03.txt' in page
            do('\033[F' + ENTER + TOOLS, 'Калькулятор')
            page = do(FIND + 'кальк' + TAB + ENTER, '2 / 6')
            assert 'Enter Calculate' not in page and 'Калькулятор' in page
            do(ESC, 'Лес-03')
            do(TAB + ESC, 'Лес-01')
            # Search rendered strings, including the portrait menu aliases.
            tty.resize(58, 32)
            tty.wait('Bottom')
            do(F9 + FIND + 'right' + ENTER, 'No matching row')
            do(FIND + 'bottom' + ENTER, '7 / 7')
            do(FIND + 'cmd' + ENTER, '3 / 7')
            do(ESC, 'Лес-03')
        finally:
            tty.close()
    print('PASS: caption search, both name lists, row-only jumps, wrap, portrait aliases and command preservation')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
