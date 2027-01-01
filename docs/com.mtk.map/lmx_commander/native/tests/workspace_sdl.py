"""Native application frames, keyboard traversal, paste and selection."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

from keyboard_sdl import Sdl, key, keycaps, tap


def clipboard(ui):
    ui.event('clipboard')
    return (ui.tmp / 'sdl.clipboard').read_text()


def check(program, path):
    for name in ('Left', 'Right'):
        (path / name).mkdir()
    (path / 'Left/Два слова.txt').write_text('Привет!\nмир\n' + 'Alpha\n'*35)
    (path / 'Right/Test.txt').write_text('other panel')
    (path / 'Right/z.lmx').write_text('return: 67\n')
    # Keep the double-column Files menu wide enough for its shortcuts.
    ui = Sdl(str(program), path, LMX_SDL_COLS='120')
    try:
        ui.wait('Два слова.txt', 10)
        ui.event('Down')
        ui.event('Ctrl+Insert')
        assert clipboard(ui) == 'Два слова.txt', clipboard(ui)
        ui.event('Ctrl+C')
        assert clipboard(ui).endswith('/Left/Два слова.txt'), clipboard(ui)
        ui.send('echo .')
        ui.event('tap 3 2')  # Give the prompt ownership of the caret.
        ui.event('Left')
        ui.event('Ctrl+Return')
        ui.wait('echo "Два слова.txt".', 4)
        ui.event('Escape')
        ui.event('setclip Привет!')
        ui.event('Ctrl+V')
        ui.wait('> Привет!', 4)
        ui.event('Escape')
        ui.event('Ctrl+Tab')
        ui.event('Return')
        assert 'Test.txt' not in ui.wait('[−]', 4)
        tap(ui, '[−]')
        ui.wait('Test.txt', 4)
        tap(ui, 'Files')
        frame = ui.wait('Копировать', 4)
        assert any('Просмотр' in r and '│' in r and 'Ctrl' in r or
                   'F3' in r and '│' in r and '  ' in r.split('│')[1] for r in frame.splitlines()), frame
        tap(ui, 'Files')
        ui.wait('Два слова.txt', 4)
        tap(ui, 'Два слова.txt')
        frame = ui.wait('Привет!', 4)
        y, row = next((i, r) for i, r in enumerate(frame.splitlines()) if 'Привет!' in r)
        assert 'Alpha' in row and 'Test.txt' in frame, frame
        x = row.index('Привет!')
        assert 'мир' in frame.splitlines()[y+2], frame
        ui.event(f'select {x} {y} {x+2} {y+2}')
        assert clipboard(ui) == 'Привет!\nмир', clipboard(ui)
        ui.event('Escape')
        ui.wait('Два слова.txt', 4)
        ui.event('F4')
        ui.wait('Edit ', 5)
        ui.event('Ctrl+A')
        ui.event('Ctrl+C')
        assert clipboard(ui).startswith('Привет!\nмир\nAlpha\n'), clipboard(ui)
        ui.event('Escape')
        ui.event('Escape')
        ui.wait('Два слова.txt', 4)
        ui.send('application: "CALC"\r')
        ui.wait('Calculator.lmx', 5)
        ui.event('setclip a := 5\nb := 8\na + b')
        ui.event('Ctrl+V')
        frame = ui.wait('a + b # → 13.00', 5)
        assert frame.count('# →') == 1, frame
        ui.event('Up')
        ui.event('End')
        ui.event('Ctrl+C')
        assert clipboard(ui) == 'b := 8'
        # Moving the caret into a line and alternating layout, orientation
        # and panel size must not change the active line or insertion point.
        ui.event('Left')
        assert not keycaps(ui)
        ui.event('Alt+K')
        key(ui, 'ƒx')
        key(ui, 'sin')
        key(ui, 'US')
        # Drag across the calculator keypad without changing the active
        # input line or the insertion point. A double click restores halves.
        for point in ('48', '72', 'reset'):
            ui.event('divider ' + point)
            key(ui, 'US')
            frame = ui.wait('Calculator.lmx', 5)
            assert 'b := 8' in frame and 'Test.txt' in frame, frame
        tap(ui, '[+]')
        assert 'Test.txt' not in ui.wait('[−]', 4)
        ui.event('portrait')
        key(ui, 'US')
        assert 'b := 8' in ui.wait('Calculator.lmx', 5)
        tap(ui, '[−]')
        ui.wait('Test.txt', 5)
        ui.event('resize 1280 800')
        ui.event('Alt+K')
        ui.wait('Calculator.lmx', 5)
        assert not keycaps(ui)
        ui.send('1')
        frame = ui.wait('a + b # → 23.00', 5)
        assert 'b := 18' in frame and frame.count('# →') == 1, frame
        ui.event('Tab')
        ui.send('application: "IDE"\r')
        frame = ui.wait('IDE Files', 5)
        assert 'Calculator.lmx' in frame and frame.count('F9 Run') == 1, frame
        ui.event('Down')
        ui.event('Return')
        frame = ui.wait('return: 67', 5)
        assert frame.count('F9 Run') == 2 and 'a + b # → 23.00' in frame, frame
        ui.event('Escape')
        ui.event('Escape')
        ui.wait('Test.txt', 5)
    finally:
        ui.close()
    print('PASS SDL workspace controls, LMX actions, UTF-8 shortcuts and cross-row selection')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
