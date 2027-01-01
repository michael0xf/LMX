"""Use physical touches on the graphical menu cards and the action list."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from dialogs_sdl import bounds
from file_wrap_sdl import bitmap
from keyboard_sdl import Sdl, cell_row, tap
from more_window_sdl import point
from orientation_sdl import touch, viewport


def card(ui, label, side=0):
    left = 40 * side
    frame = ui.wait(label, 5)
    for y, raw in enumerate(frame.splitlines()):
        line = cell_row(raw)[left:left+39]
        if label in line and '…' in line:
            name = line.index(label)
            assert name == 9 and line[name-4:name].strip().isdigit(), line
            assert line.index('…') == 34, line
            return left+name, y, left+34
    raise AssertionError((label, frame))


def squares(ui, x, y, dots):
    # Check the SDL image as well as the text grid. An empty icon slot,
    # uncentred ordinal or plain text ellipsis must fail this check.
    cw, ch, pixel = bitmap(ui)
    for col in (x-8, x-4, dots):
        ox, oy = col*cw, y*ch
        bg = pixel(ox, oy)
        ink = [(a, b) for a in range(4*cw) for b in range(2*ch)
               if pixel(ox+a, oy+b) != bg]
        assert ink, (col, y, ui.frame())
        if col != x-8:
            xx, yy = zip(*ink)
            assert abs(min(xx)+max(xx)+1-4*cw) <= cw
            assert abs(min(yy)+max(yy)+1-2*ch) <= ch//2
        if col == dots:
            columns = set(xx)
            assert sum(a-1 not in columns for a in columns) == 3


def choose(ui, view, label, half):
    x, y, w, h = bounds(ui, 'Действия')
    row = None
    for i, line in enumerate(ui.frame().splitlines()[y+2:y+h-1], y+2):
        text = cell_row(line)[x+1:x+w-1]
        assert '…' not in text, text
        if label in text:
            row = i
            col = x+1+text.index(label)
    assert row is not None and (row-y-2) % 2 == 0, ui.frame()
    touch(ui, *point(view, col+2, row+half))
    assert 'Действия' not in ui.frame(), ui.frame()


def clipboard(ui):
    ui.event('clipboard')
    return (ui.tmp / 'sdl.clipboard').read_text(encoding='utf8')


def check(exe, scale):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for pane in ('Left', 'Right'):
            (root / pane).mkdir()
            (root / pane / (pane[0]+'.txt')).write_text(pane, encoding='utf8')
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20', LMX_SDL_HIDPI=str(scale-1))
        try:
            ui.wait('L.txt', 10)
            ui.event('resize 1280 1060')
            view = viewport(ui)
            ui.send('\033[B\t\033[B\t')
            tap(ui, 'Files')
            x, y, dots = card(ui, 'Просмотр')
            assert card(ui, 'Правка')[1] == y + 2
            squares(ui, x, y, dots)
            x, y, dots = card(ui, 'По размеру')
            assert 'Большие' in ui.frame().splitlines()[y] and 'сверху' in ui.frame().splitlines()[y+1]
            _, y, dots = card(ui, 'Скопировать путь')
            # Both halves of the square must refer to the same command.
            for half in (0, 1):
                touch(ui, *point(view, dots+3*half, y+half))
                choose(ui, view, 'Копировать название', 1-half)
                assert clipboard(ui) == 'Скопировать путь'
            touch(ui, *point(view, dots+1, y+1))
            choose(ui, view, 'В другую панель', 0)
            assert clipboard(ui).endswith('/Right/R.txt'), clipboard(ui)
            # The original menu is still on the left, even though the
            # right pane has just received a command.
            touch(ui, *point(view, dots+2, y))
            choose(ui, view, 'Выполнить', 1)
            assert clipboard(ui).endswith('/Left/L.txt'), clipboard(ui)
            for half in (0, 1):
                tap(ui, 'Commands')
                _, y, dots = card(ui, 'Меню пользователя')
                touch(ui, *point(view, dots+1, y+half))
                frame = ui.wait('Вложенный документ', 5)
                assert 'Действия' not in frame and 'Команды > Меню пользова' in frame, frame
                x, y, dots = card(ui, 'Каталог')
                touch(ui, *point(view, x+1, y+half))
                ui.wait('L.txt', 5)
            # Shared menus use an overlay with its own row selection.
            tap(ui, 'Options')
            _, y, dots = card(ui, 'Служба')
            touch(ui, *point(view, dots, y+1))
            choose(ui, view, 'Копировать название', 0)
            assert clipboard(ui) == 'Служба'
            ui.event('Escape')
            ui.wait('L.txt', 5)
            # A shorter pane must scroll to reveal the active item.
            # Right-click and the keyboard shortcut keep the same target.
            ui.event('Tab')
            ui.event('resize 1280 480')
            view = viewport(ui)
            tap(ui, 'Files')
            card(ui, 'Просмотр', 1)
            assert 'Обновить' not in ui.frame()
            ui.event('End')
            x, y, _ = card(ui, 'Обновить', 1)
            ui.event('Shift+Fα')
            assert bounds(ui, 'Действия')[0] == 40
            ui.event('Escape')
            ui.event(f'righttap {x} {y+1}')
            choose(ui, view, 'Копировать название', 1)
            assert clipboard(ui).startswith('Обновить')
            ui.event('Home')
            card(ui, 'Просмотр', 1)
            ui.event('Escape')
        finally:
            ui.close()
    print(f'PASS SDL {scale}x menu card geometry, wrapped names, touch, commands, submenu and overlay')


if __name__ == '__main__':
    for scale in (1, 2):
        check(Path(sys.argv[1]).resolve(), scale)
