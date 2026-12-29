"""python3 -B hex_dump.py COMMANDER [SDL_CHECK_COMMANDER]"""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from terminal import Terminal

F2, F3, F4, F5, ESC = '\033OQ', '\033OR', '\033OS', '\033[15~', '\033'
LIMIT = 32 * 1024 * 1024 // 76 * 16


def reference(data):
    lines = []
    for offset in range(0, len(data), 16):
        block = data[offset:offset+16]
        plain = ''.join(chr(v) if 32 <= v < 127 else '.' for v in block)
        lines.append(f"{offset:08X}  {block.hex(' ').upper():<48} {plain:<16}\n")
    return ''.join(lines).encode('ascii')


def exercise(exe, root, window):
    src, target = root / 'Left/bytes.bin', root / 'Right/bytes.bin.hex.txt'
    src.parent.mkdir()
    target.parent.mkdir()
    original = bytes(range(256)) * 8 + b'LMX\xff'
    src.write_bytes(original)
    if window:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'gui'))
        from check_live import Sdl
        ui = Sdl(str(exe), root)
    else:
        ui = Terminal(exe, root)
        ui.resize(156, 36)

    def save(expected):
        before = src.read_bytes(), src.stat().st_mtime_ns
        ui.send(F2)
        ui.wait('Сохранено', 15)
        assert target.read_bytes() == expected
        assert (src.read_bytes(), src.stat().st_mtime_ns) == before

    try:
        ui.wait('bytes.bin', 30)
        ui.send('\033[B')
        if window:
            ui.event('Alt+Y')
            ui.event('Ctrl+G')
        else:
            ui.send('\033y\007')
        ui.send('hex-дамп\t\r\r')
        frame = ui.wait('Hex dump', 8)
        assert '00000000' in frame and '00 01 02' in frame, frame
        ui.send('\033[6~')
        assert '00000000' not in ui.wait('Hex dump', 6)
        ui.send('\033[F')
        ui.wait('00000800', 6)
        ui.send(F4)
        ui.wait('LMX.', 6, occurrences=2)
        ui.send('\033[H')
        ui.wait('00000000', 6)
        ui.send('\t')
        ui.send(F3)
        ui.wait('00 01 02', 6)
        ui.send(F3)
        if window:
            ui.event('Ctrl+U')
        else:
            ui.send('\025')
        ui.wait('Исходник', 6)
        save(reference(original))
        target.write_bytes(b'keep')
        ui.send(F2)
        ui.wait('Имя занято', 6)
        assert target.read_bytes() == b'keep'
        target.unlink()
        src.write_bytes(b'changed')
        ui.send(F2)
        ui.wait('Файл изменён', 6)
        assert not target.exists()
        for size in (0, 1, 15, 16, 17):
            src.write_bytes(original[:size])
            ui.send(F5)
            ui.wait('Hex dump', 6)
            save(reference(original[:size]))
            target.unlink()
        if not window:
            row = b'0123456789ABCDEF'
            src.write_bytes(row * (LIMIT // 16))
            ui.send(F5)
            ui.wait(f'Байт {LIMIT // 16 * 76}', 15)
            ui.send(F2)
            ui.wait('Сохранено', 20)
            assert target.stat().st_size == LIMIT // 16 * 76
            with target.open('rb') as data:
                data.seek(-76, 2)
                assert data.read() == f'{LIMIT-16:08X}'.encode() + reference(row)[8:]
            target.unlink()
            for size, error in ((LIMIT+1, '32 МиБ'), (8388608, '32 МиБ'), (8388609, '8 МиБ')):
                with src.open('r+b') as data:
                    data.truncate(size)
                ui.send(F5)
                ui.wait(error, 8)
                ui.send(F2)
                ui.wait(error, 8)
                assert not target.exists() and src.stat().st_size == size
        ui.send(ESC)
        ui.wait('bytes.bin', 6)
    finally:
        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    for index, exe in enumerate(sys.argv[1:]):
        with TemporaryDirectory() as temp:
            exercise(Path(exe).resolve(), Path(temp), bool(index))
        print('PASS hex dump', 'SDL' if index else 'PTY', 'rows, navigation and guarded save')
