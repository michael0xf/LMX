"""One tap on .. must work both in the list and after scrolling it away."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from navigation_sdl import Sdl, grid_resizer, tap
from orientation_sdl import hit, touch, viewport


def enter_last(ui, side):
    ui.event('Home')
    ui.event('Down')
    ui.event('Return')
    # Revisiting the same child restores its previous scroll position.
    ui.event('Home')
    ui.wait(f'{side}000.txt', 5)
    ui.event('End')
    frame = ui.wait(f'{side}149.txt', 5)
    assert f'{side}000.txt' not in frame and '[..]' in frame, frame


def check(exe, density):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name in ('Left', 'Right'):
            sub = root / name / 'sub'
            sub.mkdir(parents=True)
            (sub.parent / f'{name}.txt').touch()
            for index in range(150):
                (sub / f'{name[0]}{index:03d}.txt').touch()
        ui = Sdl(str(exe), root, LMX_SDL_HIDPI=str(density - 1))
        try:
            ui.wait('Left.txt', 8)
            resize = grid_resizer(ui, density)
            resize(94, 27)
            enter_last(ui, 'L')
            ui.event('Tab')
            enter_last(ui, 'R')
            assert ui.frame().count('[..]') == 2, ui.frame()
            # Tap the inactive pane, then the other one. Each keeps its
            # own child, focus and scroll position until explicitly changed.
            tap(ui, '[..]')
            frame = ui.wait('Left.txt', 5)
            assert 'R149.txt' in frame and frame.count('[..]') == 1, frame
            tap(ui, '[..]')
            frame = ui.wait('Right.txt', 5)
            assert 'Left.txt' in frame and '[..]' not in frame, frame

            tap(ui, '[+]')
            frame = ui.wait('[−]', 5)
            assert 'Left.txt' in frame and 'Right.txt' not in frame, frame
            enter_last(ui, 'L')
            resize(44, 36)
            tap(ui, '[..]')
            frame = ui.wait('Left.txt', 5)
            assert '[..]' not in frame and '[−]' in frame, frame
            # Coming back focused the child, so .. is visible but unfocused.
            # One tap on the actual first row must move up another level.
            if density == 1:
                tap(ui, '..')
            else:
                # There is no mark on the parent entry. Its entire number
                # square, including the lower half, should go up as well.
                y, line = next((y, row) for y, row in enumerate(frame.splitlines())
                               if '..' in row and '…' in row)
                ui.event(f'tap {line.index("..") - 2} {y + 1}')
            frame = ui.wait('Right', 5)
            assert 'Left.txt' not in frame, frame
        finally:
            ui.close()
    print(f'PASS SDL {density}x parent in single and split panes, scroll, resize, tap')


def swipe_peer(exe, density):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name in ('Left', 'Right'):
            sub = root / name / 'sub'
            sub.mkdir(parents=True)
            (sub.parent / f'{name}.txt').touch()
            for index in range(90):
                (sub / f'{name[0]}{index:03d}.txt').touch()
        ui = Sdl(str(exe), root, LMX_SDL_COLS='100', LMX_SDL_HIDPI=str(density - 1),
                 LMX_SDL_TEST_FONT='20', LMX_LEFT='Left/sub', LMX_RIGHT='Right/sub')
        try:
            ui.wait('R000.txt', 8)
            resize = grid_resizer(ui, density)
            resize(100, 30)
            frame = ui.wait('R000.txt', 5)
            assert 'L000.txt' in frame and frame.count('Name') == 4, frame
            # The pointer starts in the second column of the inactive pane.
            # A vertical gesture must move both of its columns as a unit.
            view = viewport(ui)
            x = 87 * view.cw - view.offset
            y = 12 * view.ch
            assert 0 < x < view.width, view
            for phase, dy in (('down', 0), ('move', -3), ('up', -3)):
                ui.event(f'finger {phase} {x} {y + dy * view.ch}')
            frame = ui.wait('[..]', 5)
            assert 'R000.txt' not in frame and 'L000.txt' in frame, frame
            assert frame.count('[..]') == 1, frame
            assert any(line.index('[..]') >= 50 for line in frame.splitlines() if '[..]' in line), frame
            # Pan the entire display on a narrow surface. Touch the real
            # header target rather than sending a synthetic directory key.
            resize(38, 26)
            frame = ui.wait('[..]', 5)
            y, line = next((y, row) for y, row in enumerate(frame.splitlines()) if '[..]' in row)
            view = viewport(ui)
            assert view.canvas_width == (view.width * 19 // (10 * view.cw)) * view.cw, view
            assert view.width < view.canvas_width and view.bar, view
            split = view.canvas_width // view.cw // 2
            touch(ui, view.width - 2, view.height - view.bar // 2)
            view = viewport(ui)
            assert view.offset == view.canvas_width - view.width, view
            # The same physical x now addresses the right pane. A desktop
            # wheel over its contents must not move the bar or the left list.
            assert ui.frame() == frame
            first = next(row[split:] for row in frame.splitlines() if '.txt' in row[split:])
            ui.event(f'mouse wheel {view.width // 2} {11 * view.ch}')
            frame = ui.frame()
            assert 'L000.txt' in frame and first not in frame, frame
            assert viewport(ui).offset == view.offset
            # The caption is stored on the lower row. Both halves are live.
            assert '[+]' in line
            hit(ui, (line.index('[..]') + 2) * view.cw, (y - (density == 2)) * view.ch + view.ch // 2)
            frame = ui.wait('Right.txt', 5)
            assert 'L000.txt' in frame and '[..]' not in frame and 'R000.txt' not in frame, frame

            # The shortest usable window uses the compact file grid. Its
            # redraw must not immediately reveal the old cursor again.
            resize(100, 10)
            frame = ui.wait('L000.txt', 5)
            assert 'Name' not in frame and '[..]' not in frame, frame
            # Only two tiles fit on the peer at this height. Compare
            # the actual visible pane, including its pinned path.
            peer = [row[50:] for row in frame.splitlines()]
            assert any('Right' in line for line in peer)
            view = viewport(ui)
            for phase, row in (('down', 6), ('move', 3), ('up', 3)):
                ui.event(f'finger {phase} {12 * view.cw} {row * view.ch}')
            frame = ui.wait('[..]', 5)
            assert 'L000.txt' not in frame and peer == [row[50:] for row in frame.splitlines()], frame
            tap(ui, '[..]')
            frame = ui.wait('sub > Left', 5)
            assert '[..]' not in frame and 'sub > Right' in frame, frame
            resize(100, 26)
            assert 'Right.txt' in ui.wait('Left.txt', 5)
        finally:
            ui.close()
    print(f'PASS SDL {density}x swipe, pan, wheel and touch pinned parent')


def restored_volume(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'data').mkdir()
        (root / 'Right').mkdir()
        (root / 'Right/untouched.txt').touch()
        (root / 'physical.txt').touch()
        folder = root / 'Downloads'
        folder.mkdir()
        for i in range(165):
            (folder / f'D{i:03d}.txt').touch()
        # Inject only the mount table. The directory snapshot, workspace,
        # redraw after rotation and input use the production code.
        mounts = root / 'mountinfo'
        mounts.write_text(f'44 22 0:42 / {folder} rw - fuse sdcard rw\n')
        state = root / 'data/lastState.lmx'
        state.write_text('workspace: "LMX Commander"\n'
                         f'panel: name("left") directory("{folder}")\n'
                         f'panel: name("right") directory("{root / "Right"}")\n')
        env = dict(startup=True, LMX_APPLICATIONS='', LMX_SDL_MOUNTINFO=str(mounts))
        ui = Sdl(str(exe), root, **env)
        try:
            ui.wait('D000.txt', 10)
            ui.event('End')
            ui.wait('D164.txt', 5)
        finally:
            ui.close()
        ui = Sdl(str(exe), root, **env)
        try:
            ui.wait('D164.txt', 10)
            ui.event('portrait')
            grid_resizer(ui)(48, 55)
            frame = ui.wait('[..]', 5)
            assert 'D164.txt' in frame and 'D000.txt' not in frame, frame
            assert 'untouched.txt' in frame, frame
            assert any(line.count('[+]') == 2 for line in frame.splitlines()), frame
            y, line = next((y, row) for y, row in enumerate(frame.splitlines()) if '[..]' in row)
            view = viewport(ui)
            assert '[+]' in line
            hit(ui, (line.index('[..]') + 2) * view.cw, (y - 1) * view.ch + view.ch // 2)
            frame = ui.wait('Local /', 5)
            assert 'Downloads' in frame and 'physical.txt' not in frame, frame
            assert 'D164.txt' not in frame and 'untouched.txt' in frame, frame
            ui.event('Return')
            frame = ui.frame()
            assert 'D000.txt' in frame or 'D164.txt' in frame, frame
        finally:
            ui.close()
    print('PASS SDL restored Downloads volume, scroll, portrait and one-tap return')


if __name__ == '__main__':
    for scale in (1, 2):
        check(Path(sys.argv[1]).resolve(), scale)
        swipe_peer(Path(sys.argv[1]).resolve(), scale)
    if sys.platform.startswith('linux'):
        restored_volume(Path(sys.argv[1]).resolve())
