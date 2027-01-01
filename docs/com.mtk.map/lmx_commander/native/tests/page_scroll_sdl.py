"""Check the reader and About scrollbars on the physical SDL surface."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, tap
from dialogs_sdl import bounds
from orientation_sdl import viewport
from viewport_sdl import pixels


# pixels() returns the blue, green and red planes of the BMP.
TRACK = (100, 54, 0)
THUMB = (170, 170, 0)


def column(ui, x, y, height):
    return [tuple(channel[0] for channel in row)
            for row in pixels(ui.tmp / 'view.bmp', x, 1, height, y)]


def column_x(view, col):
    # A wide window centres the canvas. A narrow one pans across it.
    origin = max(0, (view.width - view.canvas_width) // 2) - view.offset
    return origin + col * view.cw + view.cw // 2


def exercise_track(ui, device, col, first, last, stop):
    from time import sleep
    sleep(.30)  # Read the physical track after the dialog scrolls into view.
    lines = ui.wait(first, 5).splitlines()
    start = next(y for y, line in enumerate(lines) if first in line)
    end = next(y for y, line in enumerate(lines) if stop in line)
    view = viewport(ui)
    x = column_x(view, col)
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


def exercise_about(ui, device):
    # Each dialog size puts the rail just inside its own right border.
    def check_size(previous=None, size=None):
        if previous:
            left, top, width, _ = previous
            ui.event(f'tap {left + width - 3} {top}')
            ui.event(f'resize {size}')
        box = bounds(ui, 'MIT License')
        col = box[0] + box[2] - 2
        exercise_track(ui, device, col, 'MIT License', 'SOFTWARE.', 'PgUp/PgDn')
        return box, col

    small, small_col = check_size()
    panel, panel_col = check_size(small, '800 540')
    assert panel[:3] == small[:3] and panel[3] > small[3], (small, panel)
    full, full_col = check_size(panel, '960 420')
    assert full[:2] == (0, 0) and full[2] > panel[2], (panel, full)

    # A tall window fits the entire license. Shrink it again to check
    # that the rail returns, then close the dialog with the rail visible.
    ui.event('resize 1024 760')
    assert 'SOFTWARE.' in ui.wait('MIT License', 5)
    view = viewport(ui)
    assert TRACK not in column(ui, column_x(view, full_col), 2 * view.ch, 20 * view.ch)
    ui.event('resize 960 420')
    view = viewport(ui)
    assert TRACK in column(ui, column_x(view, full_col), 2 * view.ch, 12 * view.ch)
    return {small_col, panel_col, full_col}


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
            ui.event('End')  # About may be on the second page of two-row choices.
            tap(ui, 'About')
            about_cols = exercise_about(ui, device)
            ui.event('Escape')
            assert 'MIT License' not in ui.frame()
            # Neither the modal nor the reader may leave a stale rail behind.
            view = viewport(ui)
            for col in about_cols | {78}:
                x = column_x(view, col)
                assert TRACK not in column(ui, x, 2 * view.ch, 15 * view.ch)
        finally:
            ui.close()
    print(f'PASS SDL {scale}x {device} file columns, reader and About scrollbars')


if __name__ == '__main__':
    for scale in (1, 2):
        for fullscreen in (False, True):
            exercise(str(Path(sys.argv[1]).resolve()), scale, fullscreen)
