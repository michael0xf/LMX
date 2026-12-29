"""Run with python3 -B image_stats.py COMMANDER [SDL_CHECK_COMMANDER]. Requires Pillow."""
from pathlib import Path
import os
import sys
from tempfile import TemporaryDirectory

from PIL import Image
from terminal import Terminal

F3, F5, ESC = '\033OR', '\033[15~', '\033'
RGB = 'RGB 128, 128, 0'


def exercise(exe, root, window=False):
    a, b = root / 'Left/a.png', root / 'Right/b.jpg'
    a.parent.mkdir()
    b.parent.mkdir()
    rgb = Image.new('RGBA', (3, 1))
    rgb.putdata([(255, 0, 0, 255), (0, 255, 0, 128), (0, 0, 255, 0)])
    rgb.save(a)
    Image.new('RGB', (4, 2), (80, 80, 80)).save(b)
    original = [(p.read_bytes(), p.stat().st_mtime_ns) for p in (a, b)]
    if window:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'gui'))
        from check_live import Sdl
        ui = Sdl(str(exe), root)
    else:
        ui = Terminal(exe, root)
        ui.resize(156, 36)

    def open_panel():
        if window:
            ui.event('Alt+Y')
            ui.event('Ctrl+G')
        else:
            ui.send('\033y\007')
        ui.send('сведения об изобр\t\r\r')

    try:
        ui.wait('b.jpg', 40)
        ui.send('\033[B\t\033[B\t')
        open_panel()
        frame = ui.wait('RGB 80, 80, 80', 8)
        for value in (RGB, '3 × 1', '4 × 2', 'Пикселей 3', 'Пикселей 8', 'Прозрачных 1',
                      'Полупрозрачных 1', 'Непрозрачных 1', 'Непрозрачных 8'):
            assert value in frame, (value, frame)
        ui.send('\025' + F3)
        assert 'b.jpg' not in ui.wait(RGB, 5)
        ui.send('\t' + F3)
        assert 'a.png' not in ui.wait('RGB 80, 80, 80', 5)
        ui.send(ESC)
        ui.wait(RGB, 5)
        assert original == [(p.read_bytes(), p.stat().st_mtime_ns) for p in (a, b)]
        b.write_bytes(b'broken')
        frame = ui.wait('Файл изменён', 5)
        assert RGB in frame and 'RGB 80' not in frame, frame
        ui.send(F5)
        frame = ui.wait('Ошибка декодирования', 6)
        assert RGB in frame, frame
        Image.new('RGBA', (1, 2), (200, 55, 10, 0)).save(b, 'PNG')
        ui.send(F5)
        frame = ui.wait('Средний RGB отсутствует', 6)
        assert 'Прозрачных 2' in frame and RGB in frame, frame
        if not window:
            b.write_bytes(b'')
            ui.send(F5)
            assert RGB in ui.wait('Пустой файл')
            first = Image.new('RGB', (5, 3), 'red')
            second = Image.new('RGB', (5, 3), 'blue')
            first.save(b, 'GIF', save_all=True, append_images=[second], duration=80)
            ui.send(F5)
            assert '5 × 3' in ui.wait('RGB 255, 0, 0')
            with b.open('wb') as f:
                f.truncate(64 * 1024 * 1024 + 1)
            ui.send(F5)
            ui.wait('Лимит 64 МиБ')
            with b.open('wb') as f:
                f.truncate(64 * 1024 * 1024)
            ui.send(F5 + ESC)
            ui.wait('Анализ отменён')
            Image.new('L', (65536, 1), 255).save(b, 'PNG')
            ui.send(F5)
            ui.wait('Ошибка декодирования', 6)
            # The dimensions are valid individually but RGBA needs over 128 MiB.
            Image.new('L', (8192, 4097), 123).save(b, 'PNG')
            ui.send(F5)
            ui.wait('Ошибка декодирования', 6)
            # Each of the two largest sums exceeds UINT32_MAX.
            Image.new('RGB', (4112, 4112), (255, 254, 1)).save(b, 'PNG')
            ui.send(F5)
            ui.wait('RGB 255, 254, 1', 15)
            b.write_bytes(original[1][0])
            ui.send(F5)
            ui.wait('RGB 80, 80, 80')
        ui.send(ESC)
        ui.wait('b.jpg', 5)
        open_panel()
        ui.wait(RGB, 6)
        ui.send(ESC)
        ui.wait('a.png', 5)
        assert (a.read_bytes(), a.stat().st_mtime_ns) == original[0]
        assert all(list(p.parent.iterdir()) == [p] for p in (a, b))
    finally:
        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    for i, exe in enumerate(sys.argv[1:]):
        with TemporaryDirectory() as temp:
            exercise(Path(exe).resolve(), Path(temp), bool(i))
        print('PASS image statistics', 'SDL' if i else 'PTY', flush=True)
