"""Run with python3 -B json_format.py COMMANDER."""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from terminal import Terminal

F2, F4, F5, ESC = '\033OQ', '\033OS', '\033[15~', '\033'


def exercise(exe, root):
    left, right = root / 'Left', root / 'Right'
    left.mkdir(); right.mkdir()
    src = left / 'data.json'
    good = '{"name":"тест","items":[1,true,false,null],"n":9007199254740993}'
    src.write_text(good, encoding='utf-8')
    ui = Terminal(exe, root)
    ui.resize(156, 36)

    def open_panel():
        ui.send('\033y\007')
        ui.send('форматирование json\t\r\r')
        return ui.wait('Результат', 8)

    try:
        ui.wait('data.json', 30)
        ui.send('\033[B')
        frame = open_panel()
        assert '9007199254740993' in frame, frame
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

        compact.unlink(); pretty.unlink()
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
        ui.wait('Сохранено' if False else 'Результат', 6)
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
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with TemporaryDirectory() as temp:
        exercise(Path(sys.argv[1]).resolve(), Path(temp))
    print('PASS JSON formatting, large integer, invalid input, reload and guarded save')
