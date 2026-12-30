"""Exercise SGR drags and keyboard sizing against the terminal executable."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from terminal import Terminal


def mouse(x, y, action):
    # SGR coordinates are 1-based. A release can be the last move.
    return f'\033[<{32 if action == "move" else 0};{x};{y}{"m" if action == "up" else "M"}'


def check(exe, root):
    for name in ('Left', 'Right'):
        (root / name).mkdir()
        (root / name / (name + '.txt')).touch()
    ui = Terminal(exe, root, LMX_APPLICATIONS='')

    def position(expected, stacked=False):
        frame = ui.wait('Right.txt')
        assert 'Left.txt' in frame, frame
        actual = (frame[:frame.index('↕')].count('\n') + 1 if stacked
                  else frame.splitlines()[ui.h // 2].index('↔') + 1)
        assert actual == expected, (actual, expected, frame)

    try:
        position(48)
        assert b'\033[?1002h' in ui.raw and b'\033[?1006h' in ui.raw
        ui.send(mouse(48, 6, 'down') + mouse(61, 6, 'move'))
        position(61)
        ui.send(mouse(64, 6, 'up'))
        position(64)
        ui.send('\033[1;5D')
        position(63)
        ui.send('\033[1;5C')
        position(64)
        ui.resize(80, 65)
        position(43, True)
        ui.send(mouse(10, 43, 'down') + mouse(10, 31, 'move'))
        position(31, True)
        ui.send('\033')
        position(43, True)
        ui.send((mouse(40, 43, 'down') + mouse(40, 43, 'up')) * 2)
        position(33, True)
        ui.send('\033[1;5A')
        position(32, True)
        ui.send('\033[1;5B')
        position(33, True)
    finally:
        ui.close()
    print('PASS terminal divider, SGR drag, rotation, Esc, double click and Ctrl+arrows')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
