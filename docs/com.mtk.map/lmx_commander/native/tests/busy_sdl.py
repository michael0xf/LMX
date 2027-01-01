"""Drive all eight phases on the real window surface of an NC_SDL_CHECK build."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from keyboard_sdl import Sdl


def phase(ui):
    ui.event('busy-phase')
    return int((ui.tmp / 'sdl.busy').read_text())


def activity(ui):
    ui.event('Down')
    sleep(.35)
    assert phase(ui) == -1, 'ring visible while waiting for input'
    ui.event('Alt+Y')
    ui.event('Ctrl+G')
    ui.wait('Find rows', 5)
    ui.send('контрольные суммы\t\r')
    started = monotonic()
    ui.event('Return')
    # The default pane clips the filename beside its three header
    # controls. Widen it to verify the full title, then watch at 80 cells.
    ui.wait('Контрольные суммы · busy', 5)
    ui.event('columns 110')
    ui.wait('Контрольные суммы · busy.txt', 5)
    ui.event('columns 80')
    visible = set()
    while monotonic() - started < 5 and len(visible) < 3:
        current = phase(ui)
        if current >= 0:
            assert monotonic() - started > .15, 'ring flashed for a short action'
            visible.add(current)
    assert len(visible) >= 3, (visible, ui.frame())
    ui.event('Escape')
    ui.wait('Расчёт прерван', 5)
    assert phase(ui) == -1, 'ring remained after cancellation'
    ui.event('Escape')
    ui.wait('busy.txt', 5)


def check(exe, density):
    with TemporaryDirectory() as folder:
        root = Path(folder)
        for name in ('Left', 'Right'):
            (root / name).mkdir()
        # A sparse file keeps the real, cancellable reader busy for several
        # frames without allocating a large test fixture or slowing production.
        with (root / 'Left/busy.txt').open('wb') as data:
            data.truncate(1 << 30)
        ui = Sdl(exe, root, LMX_SDL_HIDPI=str(density - 1))
        try:
            ui.wait('busy.txt', 8)
            if density == 1:
                activity(ui)
            for layout in (None, 'portrait', 'Alt+K'):
                if layout:
                    ui.event(layout)
                before = ui.frame()
                ui.event('busy')
                assert ui.frame() == before
            ui.send('abc')
            ui.wait('> abc', 5)
        finally:
            ui.close()
    print(f'PASS SDL {density}x busy ring phases, repaint, removal and input')


if __name__ == '__main__':
    for density in (1, 2):
        check(Path(sys.argv[1]).resolve(), density)
