"""python3 -B base64_panel.py COMMANDER [SDL_CHECK_COMMANDER]"""
import base64
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from terminal import Terminal

F2, F3, F4, F5, ESC = '\033OQ', '\033OR', '\033OS', '\033[15~', '\033'
LIMIT = 8 * 1024 * 1024


def exercise(exe, root, window):
    src = root / 'Left/input.dat'
    out = root / 'Right'
    src.parent.mkdir()
    out.mkdir()
    src.write_bytes(b'f')
    target = out / 'input.dat.b64'
    binary = out / 'input.dat.bin'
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
        ui.send('base64\t\r\r')
        return ui.wait('Zg==', 6)

    def save(path, expected):
        before = src.read_bytes(), src.stat().st_mtime_ns
        ui.send(F2)
        ui.wait('Сохранено', 12)
        assert path.read_bytes() == expected
        assert before == (src.read_bytes(), src.stat().st_mtime_ns)
        path.unlink()
        assert not list(out.iterdir())

    try:
        ui.wait('input.dat', 40)
        ui.send('\033[B')
        assert '66' in open_panel()
        ui.send('\025' + F3)
        assert 'Zg==' not in ui.wait('Исходник')
        ui.send('\t' + F3)
        assert 'Исходник' not in ui.wait('Zg==')
        ui.send(ESC + ESC)
        ui.wait('input.dat')
        assert not list(out.iterdir())
        open_panel()
        target.write_bytes(b'keep')
        ui.send(F2)
        ui.wait('Имя занято')
        assert target.read_bytes() == b'keep'
        target.unlink()
        target.symlink_to(src)
        ui.send(F2)
        ui.wait('Имя занято')
        assert target.is_symlink() and src.read_bytes() == b'f'
        target.unlink()
        other = src.with_suffix('.new')
        other.write_bytes(b'x')
        other.replace(src)
        ui.send(F2)
        ui.wait('Файл изменён')
        assert not list(out.iterdir())
        for raw in (b'', b'f', b'fo', b'foo', bytes(range(256))):
            encoded = base64.b64encode(raw)
            src.write_bytes(raw)
            ui.send(F5)
            ui.wait(encoded[:12].decode() or 'Байт 0')
            save(target, encoded)
        ui.send(F4)
        ui.wait('Ошибка Base64')
        for invalid in (b'Zg=', b'A===', b'Zg==Zg==', b'Zm!v', b'Zm\x00v', b'====', b'Zg==\v'):
            src.write_bytes(invalid)
            ui.send(F5 + F2)
            ui.wait('Ошибка Base64')
            assert not list(out.iterdir())
        for raw in (b'', b'f', b'fo', b'foo', bytes(range(256))):
            src.write_bytes(b' \r\n\t'.join(bytes([c]) for c in base64.b64encode(raw)))
            ui.send(F5)
            ui.wait(raw[:4].hex(' ').upper() or 'Байт 0')
            save(binary, raw)
        if not window:
            src.write_bytes(b'A' * LIMIT)
            ui.send(F5)
            ui.wait('Байт 6291456', 15)
            save(binary, bytes(6291456))
            ui.send(F4)
            ui.wait('Байт 11184812', 15)
            save(target, base64.b64encode(src.read_bytes()))
            with src.open('ab') as f:
                f.write(b'A')
            ui.send(F5 + F2)
            ui.wait('Лимит 8 МиБ')
            ui.send(F4 + F2)
            ui.wait('Лимит 8 МиБ')
            assert not list(out.iterdir())
        ui.send(ESC)
        ui.wait('input.dat')
        assert list(src.parent.iterdir()) == [src] and not list(out.iterdir())
    finally:
        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    for i, exe in enumerate(sys.argv[1:]):
        with TemporaryDirectory() as temp:
            exercise(Path(exe).resolve(), Path(temp), bool(i))
        print('PASS Base64', 'SDL' if i else 'PTY', flush=True)
