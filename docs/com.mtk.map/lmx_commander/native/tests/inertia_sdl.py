"""Exercise real SDL finger events with the same time samples at both densities."""
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, tap
from orientation_sdl import viewport


def exercise(exe, scale):
    with TemporaryDirectory() as name:
        root = Path(name)
        for side in ('Left', 'Right'):
            folder = root / side
            folder.mkdir()
            for number in range(100):
                (folder / f'{side[0]}{number:03}.txt').touch()
        (root / 'Left/A.txt').write_text(''.join(f'Line {i:03}.\n' for i in range(300)))
        ui = Sdl(exe, root, LMX_SDL_HIDPI=str(scale-1), LMX_SDL_TEST_FONT='20',
                 LMX_SDL_FULLSCREEN='1', LMX_SDL_TOUCH='1')
        now = 1000

        def advance(ms):
            nonlocal now
            now += ms
            ui.event(f'fling-clock {now}')

        def finger(phase, x, y):
            ui.event(f'finger {phase} {x*scale} {y*scale}')

        def release(points, interval=40, hold=0):
            finger('down', *points[0])
            for point in points[1:]:
                advance(interval)
                finger('move', *point)
            if hold:
                advance(hold)
            finger('up', *points[-1])

        def first(pattern):
            frame = ui.frame()
            match = re.search(pattern, frame)
            assert match, frame
            return int(match.group(1))

        def right():
            return first(r'R(\d+)\.txt')

        def line():
            return first(r'Line (\d+)\.')

        def offset():
            return viewport(ui).offset / scale

        try:
            ui.wait('A.txt', 8)
            ui.event('resize 800 700')
            advance(0)
            view = viewport(ui)
            assert view.ch == 20 * scale and view.width == view.canvas_width, view

            # Flick the unfocused right list. Drift across the divider
            # after establishing a vertical gesture, then release at speed.
            release([(610, 380), (610, 340), (420, 300), (310, 260)])
            end = right()
            assert end > 0 and first(r'L(\d+)\.txt') == 0
            advance(80)
            assert right() > end and offset() == 0
            assert 'A.txt' in ui.frame() and first(r'L(\d+)\.txt') == 0

            # The press that brakes a fling must not activate the parent.
            stopped = ui.frame()
            row, title = next((y, s) for y, s in enumerate(stopped.splitlines()) if '[..]' in s)
            x, y = (title.index('[..]') + 2) * 10, row * 20 + 10
            finger('down', x, y)
            advance(120)
            assert ui.frame() == stopped
            finger('up', x, y)
            advance(120)
            assert ui.frame() == stopped

            # Holding still at the end suppresses inertia, even though the
            # preceding movement by itself would have launched a fling.
            release([(610, 380), (610, 340), (610, 300), (610, 260)], hold=100)
            settled = right()
            assert settled > end
            for _ in range(4):
                advance(80)
                assert right() == settled

            tap(ui, 'A.txt')
            ui.wait('Line 000.', 5)
            release([(180, 380), (180, 340), (180, 300), (180, 260)])
            initial = line()
            assert initial > 0
            positions = []
            for _ in range(10):
                advance(80)
                positions.append(line())
                assert right() == settled
            assert initial < positions[0] < positions[3] < positions[-1], positions
            assert positions[-3:] == [positions[-1]] * 3, positions
            ui.event('Escape')
            ui.wait('A.txt', 5)

            # The camera moves with the finger. Velocity must come from
            # physical coordinates, not the nearly stationary canvas point.
            ui.event('resize 360 700')
            assert offset() == 0
            before = ui.frame()
            release([(288, 340), (258, 340), (228, 340), (198, 340)], interval=50)
            pans = [offset()]
            for _ in range(8):
                advance(64)
                pans.append(offset())
            assert pans[0] == 90 and pans[0] < pans[1] < pans[-1] < 440, pans
            changes = [b-a for a, b in zip(pans, pans[1:])]
            assert changes == sorted(changes, reverse=True) and changes[-1] == 0, pans
            assert ui.frame() == before
            release([(80, 340), (110, 340), (140, 340), (170, 340)], interval=50)
            start = offset()
            advance(64)
            assert 0 < offset() < start
            finger('down', 158, 340)
            stop = offset()
            finger('up', 158, 340)
            advance(96)
            assert offset() == stop and ui.frame() == before
            return positions, pans
        finally:
            ui.close()


if __name__ == '__main__':
    exe = Path(sys.argv[1]).resolve()
    normal, dense = (exercise(exe, scale) for scale in (1, 2))
    assert normal[0] == dense[0], (normal, dense)
    assert all(abs(a-b) <= .5 for a, b in zip(normal[1], dense[1])), (normal, dense)
    print('PASS SDL 1x/2x: panel capture, reader and canvas inertia, braking and held release')
