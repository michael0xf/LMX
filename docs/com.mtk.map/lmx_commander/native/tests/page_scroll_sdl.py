"""Check the reader and About scrollbars on the physical SDL surface."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, tap
from orientation_sdl import viewport
from viewport_sdl import pixels


# pixels() returns the blue, green and red planes of the BMP.
TRACK = (100, 54, 0)
THUMB = (170, 170, 0)


def column(ui, x, y, height):
    return [tuple(channel[0] for channel in row)
            for row in pixels(ui.tmp / 'view.bmp', x, 1, height, y)]


def exercise_track(ui, device, col, first, last, stop):
    lines = ui.wait(first, 5).splitlines()
    start = next(y for y, line in enumerate(lines) if first in line)
    end = next(y for y, line in enumerate(lines) if stop in line)
    view = viewport(ui)
    x = col * view.cw + view.cw // 2 - view.offset
    top, bottom = start * view.ch, end * view.ch - 1

    for source, target, before, after in ((top, bottom, first, last), (bottom, top, last, first)):
        # Grab the actual thumb, then move outside its column to test
        # capture. Both the pixels and the visible lines must change.
        viewport(ui)
        assert column(ui, x, source, 1) == [THUMB], (source, x, ui.frame())
        assert column(ui, x, target, 1) == [TRACK], (target, x, ui.frame())
        sign = 1 if source == top else -1
        ui.event(f'{device} down {x} {source + sign * (view.ch // 2)}')
        moved_x = x - 2 * view.cw
        ui.event(f'{device} move {moved_x} {(top + bottom) // 2}')
        assert before not in ui.frame(), ui.frame()
        ui.event(f'{device} move {moved_x} {target}')
        ui.event(f'{device} up {moved_x} {target}')
        assert before not in ui.wait(after, 5), ui.frame()
        assert viewport(ui).offset == view.offset
        assert column(ui, x, target, 1) == [THUMB], ui.frame()


def exercise(exe, scale, fullscreen):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for side in ('Left', 'Right'):
            folder = root / side
            folder.mkdir()
            for i in range(100):
                (folder / f'{side[0]}{i:03}.txt').touch()
        (root / 'Left' / 'A.txt').write_text(''.join(f'Line {i:03}.\n' for i in range(1, 231)),
                                             encoding='utf-8')
        ui = Sdl(exe, root, LMX_SDL_HIDPI=str(scale - 1), LMX_SDL_TEST_FONT='20',
                 LMX_SDL_FULLSCREEN=str(int(fullscreen)), LMX_SDL_TOUCH=str(int(fullscreen)))
        try:
            ui.wait('A.txt', 8)
            ui.event('resize 800 500')
            view = viewport(ui)
            assert view.width == view.canvas_width == 80 * view.cw, view
            # Long file lists do not have a vertical scrollbar.
            for col in (38, 78):
                x = col * view.cw + view.cw // 2
                assert TRACK not in column(ui, x, 6 * view.ch, 15 * view.ch)

            # Pan first so the thumb's physical and logical x differ.
            ui.event('resize 600 500')
            for phase, x in [('down', 480), ('move', 120), ('up', 120)]:
                ui.event(f'finger {phase} {x * scale} {300 * scale}')
            view = viewport(ui)
            assert view.offset == view.canvas_width - view.width > 0, view
            assert bool(view.bar) == (not fullscreen), view
            device = 'finger' if fullscreen else 'mouse'
            ui.event('Down')
            ui.event('F3')
            exercise_track(ui, device, 78, 'Line 001.', 'Line 230.', 'Esc Close')
            ui.event('Escape')
            tap(ui, 'Options')
            tap(ui, 'About')
            exercise_track(ui, device, 75, 'MIT License', 'SOFTWARE.', 'PgUp/PgDn')
            ui.event('Escape')
            assert 'MIT License' not in ui.frame()
            # Neither the modal nor the reader may leave a stale rail behind.
            view = viewport(ui)
            for col in (75, 78):
                x = col * view.cw + view.cw // 2 - view.offset
                assert TRACK not in column(ui, x, 6 * view.ch, 15 * view.ch)
        finally:
            ui.close()
    print(f'PASS SDL {scale}x {device} file columns, reader and About scrollbars')


if __name__ == '__main__':
    for scale in (1, 2):
        for fullscreen in (False, True):
            exercise(str(Path(sys.argv[1]).resolve()), scale, fullscreen)
