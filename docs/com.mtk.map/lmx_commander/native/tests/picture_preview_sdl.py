"""Exercise local image previews in an NC_SDL_CHECK build.

python3 -B tests/picture_preview_sdl.py /path/to/lmx
"""
from pathlib import Path
from struct import pack, unpack_from
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from zlib import compress, crc32

from file_columns_sdl import selected
from keyboard_sdl import Sdl, keycaps, tap


IMAGES = (('a.png', 100, 60, b'\xd5\x27\x47'), ('b.png', 90, 80, b'\x37\xb4\x58'))


def image(folder, name, width, height, rgb):
    def chunk(tag, body):
        return pack('>I', len(body)) + tag + body + pack('>I', crc32(tag + body))

    header = pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    rows = (b'\0' + rgb * width) * height
    (folder / name).write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header)
                                + chunk(b'IDAT', compress(rows)) + chunk(b'IEND', b''))


def centres(ui):
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, bits = unpack_from('<iiHH', bmp, 18)
    assert bits in (24, 32)
    stride = (width * bits + 31) // 32 * 4
    row = start + abs(height) // 2 * stride

    def rgb(x):
        offset = row + x * (bits // 8)
        return bmp[offset:offset+3][::-1]

    return rgb(width // 4), rgb(3 * width // 4)


def preview(ui, side, index):
    name, width, height, rgb = IMAGES[index]
    frame = ui.wait(f'{width} x {height}', 5)
    # A second reader used to display the first PNG as text in the other pane.
    assert '?PNG' not in frame and 'list.txt' in frame and 'peer.txt' not in frame, frame
    pixels = centres(ui)
    assert pixels[1 - side] == rgb and pixels[side] not in (IMAGES[0][3], IMAGES[1][3]), (
        name, side, pixels, frame)


def press(ui, side, action):
    # Resolve both clicks from the original file list. The same basename may
    # also appear in the viewer's title after a click.
    if action == 'mouse':
        frame = ui.frame().splitlines()
        for index, (name, *_) in enumerate(IMAGES):
            y, line = next((y, line) for y, line in enumerate(frame) if name in line)
            click = f'tap {line.index(name) + 2} {y}'
            ui.event(click)
            preview(ui, side, index)
            ui.event(click)
            preview(ui, side, index)
    else:
        if side:
            ui.event('Tab')
        ui.event('Down')
        ui.event(action)
        preview(ui, side, 0)
        if action == 'F3':
            # F3 enters the viewer explicitly. Tab returns to the list.
            ui.event('Tab')
        ui.event('Down')
        ui.event('Return')
        preview(ui, side, 1)
        ui.event('Tab')
        ui.event('Return')
        ui.wait('1:1  F4 Paint', 5)
        ui.event('Tab')
    # A real keypress must still move the file cursor. The second occurrence
    # is the selected file's status row, independent of the preview title.
    ui.event('Down')
    selected(ui, 'list.txt', None)
    ui.event('Escape')
    frame = ui.wait('peer.txt', 5)
    assert 'list.txt' in frame and 'F4 Paint' not in frame and '?PNG' not in frame, frame


class PicturePreview(TestCase):
    def test_portrait_touch(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            for folder in ('Left', 'Right'):
                (root / folder).mkdir()
            (root / 'Right/peer.txt').touch()
            for item in IMAGES:
                image(root / 'Left', *item)
            ui = Sdl(exe, d)
            try:
                ui.event('portrait')
                ui.wait('a.png', 8)
                ui.event('snapshot')
                with (ui.tmp / 'sdl.bmp').open('rb') as bmp:
                    w, h = unpack_from('<ii', bmp.read(26), 18)
                grid = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
                cw, ch = w // len(grid[0]), abs(h) // len(grid)

                def touch(name):
                    y, row = next((i, row) for i, row in enumerate(ui.frame().splitlines())
                                  if name in row)
                    x = row.index(name) + 2
                    for phase in ('down', 'up'):
                        ui.event(f'finger {phase} {x*cw + cw//2} {y*ch + ch//2}')

                # Replace an adjacent preview after expanding the file list.
                touch('a.png')
                ui.wait('100 x 60', 5)
                tap(ui, '[+]')
                touch('b.png')
                frame = ui.wait('90 x 80', 5)
                self.assertIn('[−]', frame)
                self.assertNotIn('peer.txt', frame)
                ui.event('Escape')
                self.assertIn('90 x 80', ui.wait('peer.txt', 5))
                ui.event('Escape')
                selected(ui, 'b.png', None)
                # Klava stays with its panel. The pending command survives.
                ui.event('Alt+K')
                ui.send('abc')
                ui.wait('> abc', 5)
                touch('a.png')
                self.assertIn('peer.txt', ui.wait('100 x 60', 5))
                self.assertTrue(keycaps(ui))
                ui.event('Escape')
                selected(ui, 'a.png', None)
                self.assertIn('> abc', ui.frame())
            finally:
                ui.close()

    def test_opposite_pane(self):
        for side in (0, 1):
            for action in ('mouse', 'Return', 'F3'):
                with self.subTest(side=side, action=action), TemporaryDirectory() as d:
                    folders = [Path(d) / name for name in ('Left', 'Right')]
                    for folder in folders:
                        folder.mkdir()
                    for item in IMAGES:
                        image(folders[side], *item)
                    (folders[side] / 'list.txt').touch()
                    (folders[1 - side] / 'peer.txt').touch()
                    ui = Sdl(exe, d)
                    try:
                        ui.wait('peer.txt', 10)
                        press(ui, side, action)
                    finally:
                        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    exe = Path(sys.argv.pop()).resolve()
    main()
