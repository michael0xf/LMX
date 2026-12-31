"""One tap on .. must work both in the list and after scrolling it away."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from navigation_sdl import Sdl, grid_resizer, tap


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
            tap(ui, '..')
            frame = ui.wait('Right', 5)
            assert 'Left.txt' not in frame, frame
        finally:
            ui.close()
    print(f'PASS SDL {density}x parent in single and split panes, scroll, resize, tap')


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
            tap(ui, '[..]')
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
    if sys.platform.startswith('linux'):
        restored_volume(Path(sys.argv[1]).resolve())
