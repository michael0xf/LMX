"""Test editing and the on-screen keyboard across all three window sizes."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from dialogs_sdl import answer, bounds
from keyboard_sdl import Sdl, keycaps, press


def check(exe, root):
    for f in ('Left/alpha.txt', 'Right/beta.txt'):
        (root / f).parent.mkdir()
        (root / f).touch()
    ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20')
    try:
        ui.wait('alpha.txt', 8)
        ui.event('F7')
        x, y, w, h = bounds(ui, 'New folder')
        ui.send('Папка')
        ui.event('Left')
        ui.send('X')
        ui.wait('ПапкXа', 4)
        ui.event(f'tap {x+w-3} {y+1}')
        panel = bounds(ui, 'New folder')
        assert panel[:3] == (x, y, w) and panel[3] in (2*h-1, 2*h), panel
        ui.event(f'tap {x+w-3} {y}')
        full = bounds(ui, 'New folder')
        assert full[:2] == (0, 0) and full[2] > w, full
        ui.event(f'tap {full[2]-3} 1')
        ui.event(f'tap {x+w-7} {y+1}')
        assert bounds(ui, 'New folder') == (x, y, w, h)
        ui.send('Y')
        ui.wait('ПапкXYа', 4)
        answer(ui, '[Kbd]', 0)
        assert keycaps(ui)
        press(ui, 'US', 'z')
        ui.wait('ПапкXYzа', 5)
        answer(ui, 'OK', 1)
        ui.wait('Y Confirm', 4)
        answer(ui, 'Y Confirm', 0)
        ui.wait('Done', 5)
        assert (root / 'Left/ПапкXYzа').is_dir()
        ui.event('Tab')
        ui.event('F7')
        assert bounds(ui, 'New folder')[0] > 0
        answer(ui, 'Cancel', 1)
        assert 'New folder' not in ui.frame()
    finally:
        ui.close()


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS SDL input, size, cursor, soft keys, confirmation and second pane')
