"""Native application frames, keyboard traversal, paste and selection."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

from keyboard_sdl import Sdl, tap


def clipboard(ui):
    ui.event('clipboard')
    return (ui.tmp / 'sdl.clipboard').read_text()


def check(program, path):
    for name in ('Left', 'Right'):
        (path / name).mkdir()
    (path / 'Left/Два слова.txt').write_text('Привет!\nмир\n' + 'Alpha\n'*35)
    (path / 'Right/Test.txt').write_text('other panel')
    ui = Sdl(str(program), path)
    try:
        ui.wait('Два слова.txt', 10)
        ui.event('Down')
        ui.event('Ctrl+Insert')
        assert clipboard(ui) == 'Два слова.txt', clipboard(ui)
        ui.event('Ctrl+C')
        assert clipboard(ui).endswith('/Left/Два слова.txt'), clipboard(ui)
        ui.send('echo .')
        ui.event('Left')
        ui.event('Ctrl+Return')
        ui.wait('echo "Два слова.txt".', 4)
        ui.event('Escape')
        ui.event('setclip Привет!')
        ui.event('Ctrl+V')
        ui.wait('> Привет!', 4)
        ui.event('Escape')
        ui.event('Tab')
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
        ui.event(f'select {x} {y} {x+2} {y+1}')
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
        ui.wait('Enter Eval', 5)
        ui.event('setclip a := 5\nb := 8')
        ui.event('Ctrl+V')
        ui.wait('b := 8', 5)
        ui.event('Ctrl+C')
        assert clipboard(ui) == 'b := 8'
        # Moving the caret into a line and alternating layout, orientation
        # and panel size must not change the active line or insertion point.
        ui.event('Left')
        ui.event('Alt+K')
        ui.wait('Alt+K Keypad', 5)
        # Drag across the calculator keypad without changing the active
        # input line or the insertion point. A double click restores halves.
        for point in ('40', '60', 'reset'):
            ui.event('divider ' + point)
            frame = ui.wait('Alt+K Keypad', 5)
            assert 'b := 8' in frame and 'Test.txt' in frame, frame
        tap(ui, '[+]')
        assert 'Test.txt' not in ui.wait('[−]', 4)
        ui.event('portrait')
        assert 'b := 8' in ui.wait('Alt+K Keypad', 5)
        tap(ui, '[−]')
        ui.wait('Test.txt', 5)
        ui.event('resize 1280 800')
        ui.event('Alt+K')
        ui.wait('Round20', 5)
        ui.send('1')
        ui.wait('b := 18', 5)
        ui.event('Ctrl+Tab')
        ui.send('application: "IDE"\r')
        frame = ui.wait('F9 Run', 5)
        assert 'F1 Files' in frame and 'Enter Eval' in frame, frame
        ui.event('Escape')
        ui.event('Escape')
        ui.wait('Test.txt', 5)
    finally:
        ui.close()
    print('PASS SDL workspace controls, LMX actions, UTF-8 shortcuts and cross-row selection')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
