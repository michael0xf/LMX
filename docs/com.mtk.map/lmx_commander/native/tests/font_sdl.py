"""Compare the same file in the default and former Commander text grids."""
import os
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl


def sample(exe, root, scale, previous):
    env = {'LMX_SDL_HIDPI': str(scale - 1)}
    if previous:
        env['LMX_SDL_TEST_FONT'] = '20'
    ui = Sdl(str(exe), root, **env)
    try:
        ui.wait('Abcxyz012.txt', 6)
        ui.event('snapshot')
        bmp = (root / 'sdl.bmp').read_bytes()
        frame = (root / 'sdl.frame').read_text(encoding='utf-8').splitlines()
        start, = unpack_from('<I', bmp, 10)
        width, height, _, bits = unpack_from('<iiHH', bmp, 18)
        assert bits in (24, 32) and height != 0
        stride = (width * bits + 31) // 32 * 4
        cw, ch = width // len(frame[0]), abs(height) // len(frame)
        row = next(i for i, line in enumerate(frame) if 'Abcxyz012.txt' in line)
        assert '4 B' in frame[row + 1], frame[row:row+2]

        def mask(index, color):
            points = []
            for y in range(index*ch, (index+1)*ch):
                pos = start + (height-1-y if height > 0 else y)*stride
                for x in range(3*cw, 22*cw):
                    pixel = pos + x*(bits//8)
                    if bmp[pixel:pixel+3] == color:
                        points.append((x, y))
            assert points, frame[index]
            left = min(x for x, _ in points)
            top = min(y for _, y in points)
            return [(x-left, y-top) for x, y in points]

        return ch, mask(row, b'\xff\xff\x55'), mask(row+1, b'\xaa\xaa\xaa')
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
            old, name20, facts20 = sample(exe, root, scale, True)
            new, name16, facts16 = sample(exe, root, scale, False)
            assert new < old and max(x for x, _ in name16) < max(x for x, _ in name20)
            assert facts16 == facts20, 'File metadata glyphs changed'
            print(f'PASS {scale}x grid {old} to {new}, identical file info ({len(facts16)} pixels)')
