"""Check the physical SDL window against its adaptive Commander canvas."""
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from keyboard_sdl import Sdl
from orientation_sdl import viewport


def pixels(path, left, width, height, top=0):
    """Read each row of a 24- or 32-bit BMP as three colour planes."""
    image = path.read_bytes()
    start, = unpack_from('<I', image, 10)
    w, h, _, bits = unpack_from('<iiHH', image, 18)
    assert bits in (24, 32) and 0 <= left <= w - width and 0 <= top <= abs(h) - height
    stride = (w * bits + 31) // 32 * 4
    step = bits // 8
    rows = []
    for y in range(top, top + height):
        at = start + (h - 1 - y if h > 0 else y) * stride + left * step
        end = at + width * step
        rows.append(tuple(image[at + i:end:step] for i in range(3)))
    return rows


def check_blit(ui, offset):
    # The filename can advance between two separate SDL capture events.
    # Compare an exact frame pair during the pause at either edge.
    deadline = monotonic() + 12
    while monotonic() < deadline:
        shown, source = frame_pair(ui, offset)
        if shown == source:
            return shown
    raise AssertionError(('unstable blit', offset, next(i for i in range(len(shown)) if shown[i]!=source[i])))


def frame_pair(ui, offset):
    # Read the actual window and the independent logical surface. Compare
    # all content pixels, excluding the OS margin or the horizontal bar.
    view = viewport(ui)
    assert view.offset == offset, (offset, view)
    ui.event('snapshot')
    width = min(view.width, view.canvas_width)
    left = (view.width - width) // 2
    shown = pixels(ui.tmp / 'view.bmp', left, width, view.canvas_height)
    source = pixels(ui.tmp / 'sdl.bmp', offset, width, view.canvas_height)
    return shown, source


def resize(ui, scale, cols, width, height, hide_bar):
    ui.event(f'resize {width} {height}')
    view = viewport(ui)
    assert (view.width, view.height) == (width * scale, height * scale), view
    target = cols*view.cw if cols else max(80*view.cw, view.width)
    assert view.canvas_width == min(target, 19*view.width//(10*view.cw)*view.cw), view
    assert view.canvas_height == view.height - view.bar, view
    assert bool(view.bar) == (not hide_bar and view.width < view.canvas_width), view
    frame = ui.frame().splitlines()
    assert len(frame) == view.canvas_height // view.ch, view
    assert any(r.count('[+]') == 2 and 'Left' in r and 'Right' in r for r in frame), frame
    return view


def swipe(ui, view, start, end, expected):
    # Start in the list over a real item. Drift up by more than one
    # row after the horizontal motion is established. Neither panel may
    # scroll or receive an accidental click, including on release.
    before = ui.frame()
    row = next(i for i, r in enumerate(before.splitlines()) if 'L002.txt' in r)
    y = row * view.ch + view.ch // 2
    ui.event(f'finger down {start} {y}')
    middle = (start + end) // 2
    ui.event(f'finger move {middle} {y}')
    moved = viewport(ui)
    limit = view.canvas_width - view.width
    assert moved.offset == max(0, min(limit, view.offset + start - middle)), (view, moved)
    y -= 2 * view.ch
    ui.event(f'finger move {end} {y}')
    # Hold at the target before lifting. This measures the exact drag
    # distance, while inertia_sdl.py checks release at speed.
    sleep(.12)
    ui.event(f'finger up {end} {y}')
    after = viewport(ui)
    assert ui.frame() == before, (before, ui.frame())
    assert after.offset == expected, (expected, after)
    check_blit(ui, expected)
    return after


def scrollbar(ui, view):
    before = ui.frame()
    limit = view.canvas_width - view.width
    y = view.height - view.bar // 2
    x = view.width // 9

    def endpoints():
        row, = pixels(ui.tmp / 'view.bmp', 0, view.width, 1, top=y)
        return [tuple(channel[i] for channel in row) for i in (x, -x)]

    # Grab off-centre. Moving past the edge of the rail must retain
    # capture until release, without operating the file list behind it.
    colours = endpoints()
    assert colours[0] != colours[1], ('invisible scrollbar thumb', view)
    ui.event(f'mouse down {x} {y}')
    ui.event(f'mouse move {x + view.width // 4} {y}')
    moved = viewport(ui)
    assert 0 < moved.offset < limit, moved
    ui.event(f'mouse move {view.width - 1} {view.height // 2}')
    ui.event(f'mouse up {view.width - 1} {view.height // 2}')
    check_blit(ui, limit)
    assert endpoints() == colours[::-1], ('thumb did not move', view)
    assert ui.frame() == before

    # Horizontal wheel deltas over a file pan the whole screen. Check
    # clamping at the end and a non-zero offset between the extremes.
    for direction, offset in (('right', limit), ('left', limit - 4 * view.cw), ('right', limit)):
        ui.event(f'mouse {direction} {view.width // 3} {view.height // 3}')
        check_blit(ui, offset)
        assert ui.frame() == before


def exercise(exe, scale, mode):
    hide_bar = mode == "fullscreen touch"
    cols = 100 if mode == "window" else 0
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for pane in ('Left', 'Right'):
            folder = root / pane
            folder.mkdir()
            for i in range(80):
                (folder / f'{pane[0]}{i:03}.txt').touch()
        env = {'LMX_SDL_FULLSCREEN': str(int(mode != 'window')),
               'LMX_SDL_TOUCH': str(int(hide_bar))}
        ui = Sdl(exe, root, LMX_SDL_HIDPI=str(scale - 1), LMX_SDL_TEST_FONT='20',
                 LMX_SDL_COLS='100', **env)
        try:
            ui.wait('R000.txt', 8)
            wide = resize(ui, scale, cols, 1240, 640, hide_bar)
            assert wide.offset == 0 and (wide.width > wide.canvas_width if cols else wide.width == wide.canvas_width), wide
            check_blit(ui, 0)
            narrow = resize(ui, scale, cols, 440, 640, hide_bar)
            assert narrow.width < narrow.canvas_width and narrow.offset == 0, narrow
            view = resize(ui, scale, cols, 440, 820, hide_bar)
            assert view.canvas_height > narrow.canvas_height, (narrow, view)
            limit = view.canvas_width - view.width
            start, end = view.width * 4 // 5, view.width // 10
            view = swipe(ui, view, start, start - limit // 2, limit // 2)
            view = swipe(ui, view, start, end, limit)
            if not hide_bar:
                view = swipe(ui, view, end, start, max(0, limit - (start - end)))
                view = swipe(ui, view, end, start, 0)
                scrollbar(ui, view)

            # Move just the right cursor. Dirty rectangles in the last
            # pane must reach the physical surface at the shifted origin.
            ui.event('Tab')
            row = next(i for i, r in enumerate(ui.frame().splitlines()) if 'R000.txt' in r)
            item = slice(row * view.ch, (row + 2) * view.ch)
            before = check_blit(ui, limit)[item]
            ui.event('Down')
            sleep(.1)
            after = check_blit(ui, limit)[item]
            assert before != after, 'selection never repainted'
            ui.event('Up')
            assert check_blit(ui, limit)[item] == before
            # Once the window fits the content, discard any old offset
            # and centre the canvas in the available space.
            resize(ui, scale, cols, 1240, 640, hide_bar)
            check_blit(ui, 0)
        finally:
            ui.close()
    print(f'PASS SDL {scale}x {mode} resize, horizontal pan and repaint')


if __name__ == '__main__':
    for scale in (1, 2):
        for mode in ("window", "fullscreen mouse", "fullscreen touch"):
            exercise(str(Path(sys.argv[1]).resolve()), scale, mode)
