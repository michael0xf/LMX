"""Switch between live pages, the soft keyboard and the local process list."""
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, press, tap, keycaps


def events(ui, *steps):
    for step in steps:
        ui.event(step)


def processes(ui):
    tap(ui, 'Processes')
    frame = ui.wait('PID ', 5)
    assert 'F5 Refresh' in frame, frame
    return frame


def choose(ui, name):
    folder = ui.tmp / 'data/app'
    names = sorted(p.name for p in folder.iterdir() if p.is_dir())
    names += sorted(p.name for p in folder.iterdir() if p.is_file())
    events(ui, 'Home', *['Down'] * (names.index(name + '.link') + 1), 'Return')


def check(exe, root):
    for folder in ('Left', 'Right'):
        (root / folder).mkdir()
    (root / 'Left/test.txt').write_text('original\n')
    (root / 'Right/other.txt').write_text('other\n')
    ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
    try:
        ui.wait('test.txt', 10)
        events(ui, 'Down', 'F4', 'text draft ')
        ui.wait('draft original', 5)
        tap(ui, 'Applications')
        ui.wait('Калькулятор', 5)
        choose(ui, 'Калькулятор')
        ui.wait('Calculator.lmx', 5)
        ui.send('25 * 4')
        ui.wait('100.00', 6)
        assert not keycaps(ui)
        ui.event('Alt+K')
        assert {'Fα', 'Fβ', 'Fγ'} <= {cap.label for cap in keycaps(ui)}
        assert {'F1', 'F2'} <= {cap.label for cap in keycaps(ui)}
        press(ui, 'Tab')
        ui.wait('test.txt', 5)
        ui.event('Tab')
        frame = processes(ui)
        assert 'Калькулятор' in frame and 'test.txt' in frame, frame
        events(ui, 'Home', 'Down', 'Down', 'Down', 'Return')
        ui.wait('draft original', 5)
        ui.event('Alt+T')
        ui.wait('Калькулятор', 5)
        events(ui, 'Home', 'Down', 'Down', 'Down', 'Return')
        ui.wait('25 * 4 # → 100.00', 5)
        assert not keycaps(ui)
        ui.event('Alt+T')
        frame = ui.wait('PID ', 5)
        # Four internal entries precede the first OS task. The last PID
        # may be a transient job from another test and exit before Enter.
        events(ui, 'Home', 'Down', 'Down', 'Down', 'Down', 'Shift+Fα')
        ui.wait('Копировать PID', 5)
        tap(ui, 'Копировать PID')
        ui.event('clipboard')
        pid = (root / 'sdl.clipboard').read_text()
        assert re.fullmatch(r'\d+', pid), pid
        assert int(pid) == min(map(int, re.findall(r'PID (\d+) ', frame))), (pid, frame)
        ui.event('Return')
        # The SDL test edition never brings an external window forward.
        ui.wait('окно недоступно', 5)
        events(ui, 'Escape', 'F5', 'Escape')
        ui.wait('100.00', 5)
        assert (root / 'Left/test.txt').read_text() == 'original\n'
    finally:
        ui.app.kill()
        ui.app.wait()


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS Processes, editor and calculator drafts, soft Tab, Fn, PID actions')
