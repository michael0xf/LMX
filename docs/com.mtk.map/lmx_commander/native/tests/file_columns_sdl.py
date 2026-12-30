"""Exercise file columns through the real SDL event queue and rendered frame."""
from pathlib import Path
import re
import struct
import sys
from tempfile import TemporaryDirectory

from navigation_sdl import Sdl, buttons, click


def frames(ui, density):
    # Read actual screen pixels, with no dependency on an image library.
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = struct.unpack_from('<I', bmp, 10)
    w, h, _, bits = struct.unpack_from('<iiHH', bmp, 18)
    assert bits in (24, 32) and h != 0
    stride = (w * bits + 31) // 32 * 4
    rows = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
    cw, ch = w // len(rows[0]), abs(h) // len(rows)

    def pixel(x, y):
        offset = start + (h-1-y if h > 0 else y)*stride + x*(bits//8)
        return int.from_bytes(bmp[offset:offset+3], 'little')

    for side, edge in ((0, 0x55ffff), (1, 0x00aaaa)):
        y, positions = buttons(ui, side)
        x = (positions[0] - 1) * cw
        v = (y - 1) * ch
        assert [pixel(x+i, v) for i in range(3*density)] == (
            [edge]*density + [0x010180]*density + [edge]*density)


def selected(ui, name):
    frame = ui.wait(name, 5, occurrences=2)
    rows = frame.splitlines()
    info = [rows[i-1] for i, line in enumerate(rows) if 'bytes in 80 files' in line]
    assert any(name in line and '17 B' in line for line in info), frame


def opposite(ui, prefix):
    # Both columns contain actual names. The matching footer and the
    # opened contents identify which item was selected, not just its row.
    frame = ui.frame()
    pattern = prefix + r'\d{3}\.txt'
    pairs = []
    for y, line in enumerate(frame.splitlines()):
        hits = list(re.finditer(pattern, line))
        if len(hits) == 2:
            pairs.append((y, line, *hits))
    assert len(pairs) >= 4, frame
    # Open a text item in place and return to the same selection.
    y, line, first, second = next(pair for pair in pairs[2:] if frame.count(pair[3].group()) == 1)
    sep = line.index('│', first.end(), second.start())
    x = second.start() + 2
    ui.event(f'tap {x} {y}')
    ui.wait('contents ' + second.group(), 5)
    ui.event('Escape')
    selected(ui, second.group())
    ui.event('Left')
    selected(ui, first.group())
    ui.event('Right')
    selected(ui, second.group())
    ui.event(f'tap {sep} {y}')
    selected(ui, second.group())
    ui.event(f'tap {x} {y}')
    ui.wait('contents ' + second.group(), 5)
    ui.event('Escape')
    selected(ui, second.group())


def exercise(exe, density):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for directory in ('Left', 'Right'):
            pane = root / directory
            pane.mkdir()
            for i in range(80):
                name = f'{directory[0]}{i:03d}.txt'
                (pane / name).write_bytes(('contents ' + name).encode())
        ui = Sdl(str(exe), root, LMX_SDL_HIDPI=str(density - 1))
        try:
            frame = ui.wait('1 360 bytes in 80 files', 8, occurrences=2)
            assert frame.count('Name') == 4, frame
            frames(ui, density)
            opposite(ui, 'R')
            opposite(ui, 'L')
            ui.event('Home')
            click(ui, 0, 'next', upper=True)
            assert 'L000.txt' not in ui.frame()
            click(ui, 0, 'prev')
            ui.wait('L000.txt', 5)
            # Narrow the whole window. Both halves switch to one column.
            ui.event('resize 640 580')
            frame = ui.frame()
            assert frame.count('Name') == 2, frame
            assert frame.count('↑🔍') == frame.count('🔎↓') == frame.count('all') == 2, frame
            click(ui, 0, 'find', upper=True)
            ui.send('L071\r')
            # The narrow footer can abbreviate the name. The match
            # itself has to be displayed in the list and in the field.
            ui.wait('L071.txt', 5)
            assert ui.frame().count('L071') >= 2
            ui.event('resize 1024 720')
            assert ui.frame().count('Name') == 4
            opposite(ui, 'R')
            ui.event('portrait')
            assert ui.wait('Bottom', 5).count('Name') == 4
            opposite(ui, 'R')
        finally:
            ui.close()
    print(f'PASS SDL {density}x double file frames, columns, sizes, clicks, paging and resize')


if __name__ == '__main__':
    for scale in (1, 2):
        exercise(Path(sys.argv[1]).resolve(), scale)
