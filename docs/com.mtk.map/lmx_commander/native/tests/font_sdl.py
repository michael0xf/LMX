"""Compare both Commander text grids and native button glyphs on the SDL canvas."""
import os
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, key, tap


def capture(ui):
    ui.frame()
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    frame = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, bits = unpack_from('<iiHH', bmp, 18)
    assert bits in (24, 32) and height != 0
    stride = (width * bits + 31) // 32 * 4
    cw, ch = width // len(frame[0]), abs(height) // len(frame)

    def mask(x0, y0, w, h, color):
        points = []
        for y in range(y0, y0 + h):
            pos = start + (height-1-y if height > 0 else y)*stride
            for x in range(x0, x0 + w):
                pixel = pos + x*(bits//8)
                if bmp[pixel:pixel+3] == color:
                    points.append((x, y))
        assert points, (x0, y0, w, h, color)
        left = min(x for x, _ in points)
        top = min(y for _, y in points)
        return [(x-left, y-top) for x, y in points]

    return cw, ch, frame, mask


def captions(ui, scale, metadata, facts):
    # Render the exact same size/date as ordinary 10-unit text. Compare
    # foreground pixels, independent of the two captions' colours or origins.
    white, black = b'\xff\xff\xff', b'\0\0\0'
    ui.send(metadata)
    for _ in range(10):
        ui.event('Ctrl+-')
    cw, ch, frame, mask = capture(ui)
    assert ch == 10*scale and frame[1].startswith('> ' + metadata), frame[1]
    assert mask(2*cw, ch, len(metadata)*cw, ch, white) == facts, 'File metadata face'

    # On a compact phone the label fits the full key diameter but not
    # the smaller inscribed rectangle. The panel button has a 1px inset
    # at 2x. Neither inset should shrink an otherwise fitting caption.
    ui.event('Ctrl+0')
    ui.event('Escape')
    ui.event('resize 480 900')
    tap(ui, '[+]')
    ui.event('Alt+K')
    ui.send('[−] Tab')
    tab = key(ui, 'Tab')
    cw, ch, frame, mask = capture(ui)
    assert ch == 20*scale and frame[0].startswith('> [−] Tab'), frame[0]
    assert 3*cw <= 2*tab.radius and ch <= 2*tab.radius + 1
    left = frame[1].index('[−]')*cw
    button = mask(left, ch, 4*cw, ch, black)
    assert button == mask(2*cw, 0, 3*cw, ch, white), 'Panel button face'
    r = tab.radius
    caption = mask(tab.x-r, tab.y-r, 2*r+1, 2*r+1, black)
    assert caption == mask(6*cw, 0, 3*cw, ch, white), 'Tab key face'


def sample(exe, root, scale, previous=False):
    env = {'LMX_SDL_HIDPI': str(scale - 1)}
    if previous:
        env['LMX_SDL_TEST_FONT'] = '16'
    ui = Sdl(str(exe), root, **env)
    try:
        ui.wait('Abcxyz012.txt', 6)
        cw, ch, frame, mask = capture(ui)
        row = next(i for i, line in enumerate(frame) if 'Abcxyz012.txt' in line)
        assert '4 B' in frame[row + 1], frame[row:row+2]
        name = mask(3*cw, row*ch, 19*cw, ch, b'\xff\xff\x55')
        facts = mask(3*cw, (row+1)*ch, 19*cw, ch, b'\xaa\xaa\xaa')
        if not previous:
            assert ch == 20*scale
            captions(ui, scale, frame[row + 1].split('│')[0].strip(), facts)
        return ch, name, facts
    finally:
        ui.close()


if __name__ == '__main__':
    exe = Path(sys.argv[1]).resolve()
    for scale in (1, 2):
        with TemporaryDirectory() as t:
            root = Path(t)
            (root / 'Left').mkdir()
            (root / 'Right').mkdir()
            sample_file = root / 'Left' / 'Abcxyz012.txt'
            sample_file.write_bytes(b'test')
            os.utime(sample_file, (1700000000, 1700000000))
            old, name16, facts16 = sample(exe, root, scale, previous=True)
            new, name20, facts20 = sample(exe, root, scale)
            assert old == 16*scale and new == 20*scale
            assert max(x for x, _ in name16) < max(x for x, _ in name20)
            assert facts16 == facts20, 'File metadata glyphs changed'
            assert max(y for _, y in facts20) < 10*scale
            print(f'PASS {scale}x grid {old} to {new}, matching panel and Tab buttons, '
                  f'identical 10-unit file info ({len(facts20)} pixels)')
