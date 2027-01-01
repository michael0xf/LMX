"""Exercise both row-action menus through a real SDL test build."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from dialogs_sdl import bounds
from keyboard_sdl import Sdl, cell_row, tap
from orientation_sdl import touch, viewport


def menu(ui):
    return bounds(ui, 'Действия')


def point(view, col, row):
    left = (view.width - view.canvas_width) // 2
    return left + col * view.cw + view.cw // 2, row * view.ch + view.ch // 2


def open_menu(ui, view, name, side):
    frame = ui.wait(name, 5)
    row, line = next((y, cell_row(s)) for y, s in enumerate(frame.splitlines())
                     if name in s and '…' in s)
    dots = line.index('…', line.index(name))
    touch(ui, *point(view, dots, row + side))
    box = menu(ui)
    assert box[:3] == (40 * side, 3, 39), (box, ui.frame())
    assert '▲' in ui.frame() and '▼' in ui.frame(), ui.frame()
    return box


def zoom(ui, view, half):
    x, y, w, h = half
    touch(ui, *point(view, x+w-3, y))
    panel = menu(ui)
    assert panel[:3] == half[:3] and panel[3] in (2*h-1, 2*h), (half, panel)
    touch(ui, *point(view, x+w-3, y+1))
    full = menu(ui)
    assert full == (0, 0, 80, view.canvas_height // view.ch), full
    assert 'Копировать имя' in ui.frame() and 'Статистика текста' in ui.frame()
    touch(ui, *point(view, full[2]-3, 1))
    assert menu(ui) == panel
    touch(ui, *point(view, x+w-7, y))
    assert menu(ui) == half


def scroll(ui, view, half):
    x, y, w, h = half

    def first():
        return cell_row(ui.frame().splitlines()[y+2])[x+1:x+w-4].strip()

    expected = first()
    assert expected, ui.frame()
    px, py = point(view, x+8, y+6)
    ui.event(f'mouse wheel {px} {py}')
    next_label = first()
    assert next_label and next_label != expected, ui.frame()
    touch(ui, *point(view, x+w-3, y+2))
    assert first() == expected, ui.frame()
    touch(ui, *point(view, x+w-3, y+h-2))
    assert first() == next_label, ui.frame()
    assert menu(ui) == half
    for phase, dy in (('down', 0), ('move', 3), ('up', 3)):
        ui.event(f'finger {phase} {px} {py-dy * view.ch}')
    assert menu(ui) == half and first() != next_label, ui.frame()
    ui.event('End')
    ui.wait('Создать папку', 5)
    assert expected not in ui.frame(), ui.frame()
    ui.event('Home')
    assert first() == expected, ui.frame()
    ui.event(f'mouse wheel {px} {py}')
    assert first() == next_label
    # A short viewport shows five two-line actions at a time. Advance
    # until the target is visible, without relying on a fixed row number.
    while 'Копировать имя' not in ui.frame():
        before = first()
        ui.event(f'mouse wheel {px} {py}')
        assert first() != before, ui.frame()


def check(exe, density):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for folder in ('Left', 'Right'):
            (root / folder).mkdir()
            (root / folder / (folder[0] + '.md')).write_text('# Hello', encoding='utf8')
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20', LMX_SDL_HIDPI=str(density-1))
        try:
            ui.wait('L.md', 10)
            ui.event('resize 1280 620')
            view = viewport(ui)
            for side, name in enumerate(('L.md', 'R.md')):
                half = open_menu(ui, view, name, side)
                x, y, w, h = half
                zoom(ui, view, half)
                scroll(ui, view, half)
                # This row moved after scrolling. The old coordinates would
                # run the neighbouring action or use the other pane's file.
                tap(ui, 'Копировать имя')
                ui.event('clipboard')
                assert (ui.tmp / 'sdl.clipboard').read_text(encoding='utf8') == name
                assert 'Действия' not in ui.frame(), ui.frame()
                assert open_menu(ui, view, name, side) == half
                touch(ui, *point(view, x+w-3, y+1))
                assert menu(ui)[3] > h
                ui.event('Escape')
                assert 'Действия' not in ui.frame()
                assert open_menu(ui, view, name, side) == half
                touch(ui, *point(view, x+4, y+h+1))
                frame = ui.frame()
                assert 'Действия' not in frame and 'L.md' in frame and 'R.md' in frame, frame
        finally:
            ui.close()
    print(f'PASS SDL {density}x row actions in both panes, touch, zoom, scroll, clipboard and dismissal')


if __name__ == '__main__':
    for density in (1, 2):
        check(Path(sys.argv[1]).resolve(), density)
