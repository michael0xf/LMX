"""Check both application panels and the rendered XDG icon on Linux.

Run python3 -B tests/apps_sdl.py /path/to/lmx with an NC_SDL_CHECK build.
"""
from pathlib import Path
from struct import pack, unpack_from
import sys
from tempfile import TemporaryDirectory
from zlib import compress, crc32

from keyboard_sdl import Sdl, tap

# Two colours outside the Commander palette distinguish a loaded PNG
# from a placeholder, text or a selection background.
COLOURS = (bytes.fromhex('ed3917'), bytes.fromhex('25c681'))


def fixture(root):
    for side in ('Left', 'Right'):
        (root / side).mkdir()
        (root / side / (side + '.txt')).touch()
    data = root / 'data'
    entries = data / 'applications'
    entries.mkdir(parents=True)
    app = '[Desktop Entry]\nType=Application\nName=Example\nIcon=sample\nExec=touch ran\n'
    (entries / 'sample.desktop').write_text(app)
    (entries / 'skip.desktop').write_text(app + 'Hidden=true\n')
    (entries / 'alias.desktop').symlink_to('sample.desktop')
    theme = data / 'icons/hicolor/32x32/apps'
    theme.mkdir(parents=True)

    def chunk(tag, body):
        return pack('>I', len(body)) + tag + body + pack('>I', crc32(tag + body))

    row = b'\0' + COLOURS[0] * 16 + COLOURS[1] * 16
    png = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', pack('>IIBBBBB', 32, 32, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', compress(row * 32)) + chunk(b'IEND', b''))
    (theme / 'sample.png').write_bytes(png)
    return data


def check_icon(ui, side):
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    assert bmp[:2] == b'BM'
    start, = unpack_from('<I', bmp, 10)
    width, height, _, bits = unpack_from('<iiHH', bmp, 18)
    assert bits in (24, 32)
    pixel = bits // 8
    stride = (width * pixel + 3) & ~3
    for rgb in COLOURS:
        # BMP pixels are stored in BGR order.
        positions = []
        offset = bmp.find(rgb[::-1], start)
        while offset >= 0:
            x = (offset - start) % stride
            if x % pixel == 0:
                positions.append(x // pixel)
            offset = bmp.find(rgb[::-1], offset + pixel)
        assert len(positions) >= 8 and all((x >= width // 2) == side for x in positions), (
            rgb.hex(), width, height, side, positions[:8])


def run(exe, root):
    data = fixture(root)
    ui = Sdl(exe, root, XDG_DATA_HOME=str(data), XDG_DATA_DIRS=str(root / 'empty'))
    try:
        ui.wait('Left.txt', 10)
        for side in (0, 1):
            if side:
                ui.event('Ctrl+Tab')
                tap(ui, 'Applications')
            else:
                ui.event('Alt+Y')
            frame = ui.wait('Base64.link', 5)
            directory = root / '.lmx/app'
            calculator = directory / 'Калькулятор.link'
            if side:
                assert not calculator.exists(), "Moved shortcut was re-created"
                assert (directory / 'Moved.link').read_text() == 'application: "CALC"\n'
            else:
                assert calculator.read_text() == 'application: "CALC"\n'
                calculator.rename(directory / 'Moved.link')
            icons = directory / 'applications'
            assert [p.name for p in icons.iterdir()] == ['Example.link']
            source = data / 'applications/sample.desktop'
            assert (icons / 'Example.link').read_text() == f'desktop: "{source}"\n'
            assert ('Left.txt' in frame) == bool(side) and ('Right.txt' in frame) != bool(side), frame
            ui.event('Home')
            ui.event('Down')
            ui.event('Return')
            frame = ui.wait('Example.link', 5)
            assert frame.count('Example') == 1 and '[sample]' not in frame, frame
            check_icon(ui, side)
            ui.event('Down')
            ui.event('Return')
            card = ui.wait('sample.desktop', 5)
            assert 'Enter Запустить' not in card, card
            check_icon(ui, side)
            ui.event('Return')
            ui.wait('Запуск недоступен', 5)
            ui.event('Escape')
            ui.wait('Example', 5)
            assert not (root / 'ran').exists()
            ui.event('Escape')
            ui.wait('Right.txt' if side else 'Left.txt', 5)
    finally:
        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as directory:
        run(Path(sys.argv[1]).resolve(), Path(directory))
    print('Applications, XDG icon pixels and panel choice OK')
