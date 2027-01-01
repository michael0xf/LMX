"""Check the shared prompt without first focusing it, on panels and in Roots."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, keycaps, press, tap
from panes_sdl import bounds


def prompt(ui, text):
    frame = ui.wait('> ' + text, 5)
    assert any(row.rstrip() == '> ' + text for row in frame.splitlines()), frame


def expanded(ui, text=''):
    frame = ui.wait('[−]', 5)
    rows = frame.splitlines()
    # The prompt keeps the first row. The two-row title below it
    # carries the collapse action on its second row.
    assert rows[0] == ('> ' + text).rstrip(), frame
    assert '[−]' in rows[2] and not rows[-1].startswith('>'), frame


def check_fields(ui):
    ui.event('F7')
    ui.send('aв')
    lines = ui.wait('? aв', 5).splitlines()
    row = next(i for i, line in enumerate(lines) if '? aв' in line)
    assert 'Folder name' in lines[row + 2], lines
    x = lines[row].index('aв') + 1
    for half, char, expected in [(1, 'б', 'aбв'), (0, 'ю', 'aюбв')]:
        ui.event(f'tap {x} {row + half}')
        ui.send(char)
        assert '? ' + expected in ui.frame().splitlines()[row]
    ui.event('Escape')
    for half in (0, 1):
        tap(ui, 'Options')
        tap(ui, 'Шрифт')
        lines = ui.wait('monospace', 5).splitlines()
        info = next(i for i, line in enumerate(lines) if 'Высота по документу' in line)
        assert 'monospace' in lines[info + 2], lines
        # Unused rows in this panel must not select the last option.
        ui.event(f'tap 4 {info + 4}')
        assert 'monospace' in ui.frame()
        ui.event(f'tap 4 {info + 2 + half}')
        assert 'monospace' not in ui.frame()


def exercise(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        for i in range(60):
            (root / 'Left' / f'file{i:02d}.txt').write_text('file')
        ui = Sdl(str(exe), root)
        try:
            ui.wait('file00.txt', 6)
            check_fields(ui)
            # Expanding a file panel keeps an empty, selectable prompt
            # even with no software keyboard. Collapsing it puts the
            # prompt below the two-row menu.
            assert not keycaps(ui)
            tap(ui, '[+]')
            expanded(ui)
            ui.event('Ctrl+Shift+Tab')
            ui.send('aв')
            ui.event('Left')
            ui.send('б')
            expanded(ui, 'aбв')
            ui.event('Escape')
            expanded(ui)
            tap(ui, '[−]')
            assert ui.frame().splitlines()[2].startswith('>'), ui.frame()
            ui.send('ab')
            ui.event('End')
            ui.wait('file59.txt', 5)
            ui.event('Home')
            ui.wait('file00.txt', 5)
            ui.event('Right')
            ui.event('Left')
            ui.send('в')
            prompt(ui, 'abв')
            ui.event('Alt+K')
            press(ui, 'US', '←', 'c')
            prompt(ui, 'abвc')
            # Once selected, use the same arrows to edit a UTF-8 line.
            ui.event('tap 3 2')
            press(ui, '←', 'x')
            prompt(ui, 'abвxc')
            ui.event('Left')
            ui.event('Left')
            ui.send('z')
            prompt(ui, 'abzвxc')
        finally:
            ui.close()

    with TemporaryDirectory() as tmp:
        ui = Sdl(str(exe), Path(tmp), startup=True)
        try:
            ui.wait('Roots', 6)
            ui.event('Alt+K')
            left = bounds(ui)[0]
            press(ui, 'US', '⇄')
            box, cols, rows, cw, ch = bounds(ui)
            assert left[0] == 0 and box[0] == cols // 2 * cw, (left, box)
            assert box[1:] == left[1:] and box[1] + box[3] == (rows - 2) * ch, box
            assert ui.frame().splitlines()[2].startswith('>')
            press(ui, 'a')
            assert bounds(ui)[0] == box
            prompt(ui, 'a')
            ui.event('Home')
            ui.send('б')
            prompt(ui, 'aб')
            press(ui, '⇄', 'c')
            assert bounds(ui)[0] == left
            prompt(ui, 'aбc')
            ui.event('Escape')
            ui.event('Tab')
            ui.send('q')
            prompt(ui, 'q')
            ui.event('tap 3 2')
            ui.event('Alt+K')
            press(ui, '←', 'w')
            prompt(ui, 'wq')
        finally:
            ui.close()
    with TemporaryDirectory() as tmp:
        ui = Sdl(str(exe), Path(tmp), startup=True, LMX_SDL_HIDPI='1')
        try:
            ui.wait('Roots', 8)
            ui.event('portrait')
            tap(ui, '[+]')
            expanded(ui)
            ui.event('Alt+K')
            press(ui, 'US', '⇄')
            box, _, rows, _, ch = bounds(ui)
            assert box[1] >= ch and box[1] + box[3] == rows * ch, box
            expanded(ui)
            # The prompt is selectable even before the first character.
            ui.event('tap 3 0')
            press(ui, 'a', 'b', '←', 'x')
            expanded(ui, 'axb')
            assert bounds(ui)[0] == box
            press(ui, '⇄')
            expanded(ui, 'axb')
            assert bounds(ui)[0] == box
            press(ui, '⇄')
            ui.event('Alt+K')
            assert not keycaps(ui)
            expanded(ui, 'axb')
        finally:
            ui.close()
    print('PASS SDL panel selection, Roots, ⇄, explicit prompt and UTF-8 caret')


def app_focus(exe):
    def owns_input(title):
        frame = ui.wait(title, 5)
        header = frame.splitlines()[1]
        assert title in header and '[−]' in header, frame
        assert not any(row.startswith('>') for row in frame.splitlines()), frame

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        (root / 'Left/Notes.txt').write_text('Read only')
        ui = Sdl(str(exe), root)
        try:
            ui.wait('Notes.txt', 8)
            tap(ui, '[+]')
            ui.event('Ctrl+O')
            owns_input('Terminal   Ctrl+O')
            ui.event('Ctrl+O')
            ui.wait('Notes.txt', 5)
            ui.event('Down')
            ui.event('F3')
            ui.wait('Read only', 5)
            ui.event('F3')
            ui.send('draft')
            expanded(ui, 'draft')
            ui.event('F4')
            owns_input('Edit ')
            ui.event('Escape')
            ui.event('Escape')
            prompt(ui, 'draft')
        finally:
            ui.close()

    for app, title in [('CALC', 'Calculator.lmx'), ('TABLES', 'A1')]:
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'Left').mkdir()
            (root / 'Right').mkdir()
            ui = Sdl(str(exe), root)
            try:
                ui.wait('Panel', 8)
                ui.send(f'application: "{app}"\r')
                if app == 'TABLES':
                    ui.wait('Пустой лист', 5)
                    ui.event('Return')
                ui.wait(title, 5)
                tap(ui, '[+]')
                owns_input(title)
                ui.send('23')
                assert '23' in ui.frame().splitlines()[2], ui.frame()
                owns_input(title)
                if app == 'TABLES':
                    ui.event('Escape')
                tap(ui, '[−]')
                assert ui.frame().splitlines()[2].startswith('>')
            finally:
                ui.close()
    print('PASS SDL expanded terminal, read-only view, editor, calculator and table focus')


if __name__ == '__main__':
    executable = Path(sys.argv[1]).resolve()
    exercise(executable)
    app_focus(executable)
