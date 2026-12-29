"""python3 -B json_format.py COMMANDER [SDL_CHECK_COMMANDER]"""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from terminal import Terminal

F2, F4, F5, ESC = '\033OQ', '\033OS', '\033[15~', '\033'


def exercise(exe, root, window):
    left, right = root / 'Left', root / 'Right'
    left.mkdir(); right.mkdir()
    src = left / 'data.json'
    good = '{"name":"тест","items":[1,true,false,null],"n":9007199254740993}'
    src.write_text(good, encoding='utf-8')
    if window:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'gui'))
        from check_live import Sdl
        ui = Sdl(str(exe), root)
        for _ in range(16):
            ui.event('Ctrl+-')
    else:
        ui = Terminal(exe, root)
        ui.resize(156, 36)

    def open_panel():
        if window:
            ui.event('Alt+Y')
            ui.event('Ctrl+G')
        else:
            ui.send('\033y\007')
        ui.send('форматирование json\t\r\r')
        return ui.wait('Результат', 8)

    try:
        ui.wait('data.json', 30)
        ui.send('\033[B')
        frame = open_panel()
        assert '9007199254740993' in frame, frame
        assert any('  "name": "тест",' in row for row in frame.splitlines()), frame
        ui.send(F2)
        ui.wait('Сохранено', 8)
        pretty = right / 'data.json.pretty.json'
        assert pretty.exists()
        pretty_text = pretty.read_text(encoding='utf-8')
        assert '9007199254740993' in pretty_text
        assert json.loads(pretty_text) == json.loads(good)

        ui.send(F4)
        frame = ui.wait('Компактный вид', 5)
        assert '9007199254740993' in frame, frame
        ui.send(F2)
        ui.wait('Сохранено', 8)
        compact = right / 'data.json.compact.json'
        assert compact.exists() and json.loads(compact.read_text()) == json.loads(good)

        compact.unlink()
        pretty.unlink()
        nested = '[' * 100 + r'{"a":[1,2,3],"s":"\\\",[]","b":{}}' + ']' * 100
        src.write_text(nested)
        ui.send(F5)
        ui.wait('Компактный вид', 8)
        ui.send(F4)
        ui.wait('Форматирование', 8)
        ui.send(F2)
        ui.wait('Сохранено', 8)
        assert pretty.read_text() == json.dumps(json.loads(nested), indent=2)
        assert src.read_text() == nested
        pretty.unlink()
        if not window:
            wide = '[' * 200 + '0,' * 43000 + '0' + ']' * 200
            src.write_text(wide)
            ui.send(F5)
            ui.wait('16 МиБ', 12)
            ui.send(F2)
            ui.wait('16 МиБ', 6)
            assert not pretty.exists()
            ui.send(F4)
            ui.wait('Компактный вид', 8)
            ui.send(F2)
            ui.wait('Сохранено', 8)
            assert compact.read_text() == wide
            compact.unlink()
            src.write_bytes(b' ' * (8388608 - 2) + b'{}')
            ui.send(F5)
            ui.wait('Байт 8388608', 10)
            ui.send(F2)
            ui.wait('Сохранено', 10)
            assert compact.read_bytes() == b'{}'
            compact.unlink()
            with src.open('ab') as out:
                out.write(b' ')
            ui.send(F5)
            ui.wait('Лимит 8 МиБ', 6)

        src.write_text('{"broken": [}', encoding='utf-8')
        ui.send(F5)
        ui.wait('Неверный JSON', 6)
        ui.send(F2)
        assert not list(right.iterdir())

        src.write_bytes(b'')
        ui.send(F5)
        ui.wait('Неверный JSON', 6)
        src.write_bytes(b'{"ok":1}')
        ui.send(F5)
        ui.wait('Результат', 6)
        src.write_bytes(b'changed')
        ui.send(F2)
        ui.wait('Файл изменён', 6)
        assert not list(right.iterdir())
        ui.send(ESC)
        ui.wait('data.json', 6)
        assert src.read_bytes() == b'changed'
    finally:
        ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    for index, exe in enumerate(sys.argv[1:]):
        with TemporaryDirectory() as temp:
            exercise(Path(exe).resolve(), Path(temp), bool(index))
    print('PASS JSON formatting, large integer, invalid input, reload and guarded save')
