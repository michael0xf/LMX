"""Exercise real profile lists, standard toolbars and local database navigation.
No SSH connection or database server is contacted.
"""
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory

from dialogs_sdl import answer, bounds
from keyboard_sdl import Sdl, cell_row, tap


def create_button(ui, width, half):
    # First of three buttons on this strip. The adjacent label may begin
    # immediately after its last cell. Read the two rendered halves separately.
    lines = ui.wait('Ins Создать', 5).splitlines()
    y, = [i for i, line in enumerate(lines) if 'Ins Создать' in line]
    for row, caption in enumerate(('Ins Создать', 'соединение')):
        text = cell_row(lines[y + row])[:width]
        assert text.strip() == caption, lines
        assert text.index(caption) == (width - len(caption)) // 2, text
    ui.event(f'tap {width // 2} {y + half}')


def two_columns(ui):
    # The normal 80-column canvas has one list per pane. Widen it to
    # exercise the second list and leave room for the full schema title.
    ui.event('columns 110')
    ui.event('resize 1280 780')


def same_row(ui, first, second):
    frame = ui.wait(second, 5)
    for line in frame.splitlines():
        if first in line and second in line:
            gap = line[line.index(first) + len(first):line.index(second)]
            assert '│' in gap, line
            return
    raise AssertionError(frame)


def row_actions(ui, label, command, half=0):
    for y, raw in enumerate(ui.frame().splitlines()):
        line = cell_row(raw)
        if label in line and '…' in line:
            start = line.index(label) + len(label)
            x = line.find('…', start)
            assert x >= 0, line
            ui.event(f'tap {x} {y + half}')
            left, top, width, height = bounds(ui, 'Действия')
            assert left == 0 and top > 0 and width == 54 and height > 5, ui.frame()
            # A caption like F4 Изменить is also visible in the toolbar
            # behind the menu. Only click the copy inside the modal frame.
            body = ui.frame().splitlines()
            col, row = [(cell_row(body[i]).index(command), i)
                        for i in range(top+2, top+height-1)
                        if command in cell_row(body[i])[left:left+width]][0]
            ui.event(f'tap {col + len(command) // 2} {row}')
            return
    raise AssertionError(label)


def databases(ui, root):
    ui.send('application: "DATABASES"\r')
    frame = ui.wait('SQLite Demo', 5)
    assert 'SQLite Demo' in frame and 'F4 Изменить' in frame, frame
    assert 'PostgreSQL' not in frame and 'MongoDB' not in frame, frame
    assert not (root / 'data/ssh.sqlite3').exists()
    create_button(ui, 13, 0)
    ui.wait('Name:', 5)
    ui.event('Escape')
    two_columns(ui)
    demo = root / 'data' / 'demo.sqlite3'
    assert demo.is_file()
    with sqlite3.connect(demo) as db:
        assert db.execute('SELECT count(*) FROM Books').fetchone() == (4,)
        assert db.execute('SELECT sum(quantity) FROM Sales').fetchone() == (9,)
        assert sorted(db.execute('SELECT remaining FROM Stock')) == [(5,), (6,), (7,), (8,)]
    db.close()
    ui.event('Return')
    same_row(ui, 'Books', 'Stock')
    same_row(ui, 'Sales', 'sqlite_sequence')
    ui.event('Right')
    ui.event('Return')
    ui.wait('remaining', 5)
    tap(ui, '⌫ Таблицы')
    ui.wait('sqlite_sequence', 5)
    row_actions(ui, 'Books', 'F7 Схема', 1)
    ui.wait('sqlite_schema', 5)
    ui.event('Backspace')
    same_row(ui, 'Books', 'Stock')
    tap(ui, 'sqlite_sequence')
    ui.wait('⌫ Таблицы', 5)
    ui.wait('Sales', 5)
    ui.event('Backspace')
    ui.wait('sqlite_sequence', 5)
    tap(ui, 'Books')
    # Expand the table to read the complete title in the second column.
    ui.wait('Евгений', 5)
    tap(ui, '[+]')
    ui.wait('Евгений Онегин', 5)
    tap(ui, '[−]')
    tap(ui, '⌫ Таблицы')
    tap(ui, '⌫ Соединения')
    ui.wait('SQLite Demo', 5)
    for half, name in enumerate(('Orders', 'Stock')):
        path = root / (name + '.db')
        with sqlite3.connect(path) as db:
            db.execute('CREATE TABLE first_table(value TEXT)')
            db.execute('CREATE TABLE second_table(value TEXT)')
            db.execute('INSERT INTO second_table VALUES(?)', (name + '_item',))
        db.close()
        create_button(ui, 18, half)
        ui.wait('Name:', 5)
        ui.send(name + '\r')
        ui.wait('Path / URI:', 5)
        ui.send(str(path) + '\r')
        ui.wait(name, 5)
    # The two user profiles follow any available kernel catalogues.
    # End selects the last one independently of the number of builtins.
    assert 'Orders' in ui.wait('Stock', 5)
    ui.event('End')
    ui.event('Shift+Fα')
    ui.wait('Действия', 5)
    ui.event('Down')
    ui.event('Return')
    ui.wait('Name: Stock', 5)
    ui.event('Escape')
    row_actions(ui, 'Orders', 'F4 Изменить')
    ui.wait('Name: Orders', 5)
    ui.event('Escape')
    tap(ui, 'Stock')
    same_row(ui, 'first_table', 'second_table')
    tap(ui, 'second_table')
    ui.wait('Stock_item', 6)
    ui.event('Escape')
    ui.wait('Left.txt', 5)
    ui.send('application: "DATABASES"\r')
    assert 'Orders' in ui.wait('Stock', 5)
    ui.event('End')
    tap(ui, 'F8 Забыть')
    ui.wait('Забыть подключение?', 5)
    ui.event('Return')  # the default is to keep the profile
    assert 'Orders' in ui.wait('Stock', 5)
    tap(ui, 'F8 Забыть')
    answer(ui, 'Y Confirm', 0)
    frame = ui.wait('F4 Изменить', 5)
    assert 'Orders' in frame and 'Stock' not in frame and (root / 'Stock.db').exists(), frame
    ui.event('Escape')
    ui.wait('Left.txt', 5)


def ssh(ui, root):
    ui.send('application: "SSH"\r')
    frame = ui.wait('SSH   Connections', 5)
    assert 'Del Забыть' not in frame, frame
    store = root / 'data/ssh.sqlite3'
    assert not store.exists()
    for half, name in enumerate(('Alpha', 'Beta')):
        create_button(ui, 18, half)
        lines = ui.wait('Address', 5).splitlines()
        start = next(i for i, line in enumerate(lines) if line.startswith('Address'))
        assert lines[start + 2].startswith('Name') and lines[start + 4].startswith('PEM key'), lines
        ui.send('user@' + name.lower())
        ui.event(f'tap 10 {start + 2 + half}')
        ui.send(name)
        assert name in ui.frame().splitlines()[start + 2]
        tap(ui, 'F2 Сохранить')
        if name == 'Alpha':
            ui.wait('Задайте пароль root', 5)
            ui.event('Escape')
            ui.wait('user@alpha', 5)
            assert not store.exists()
            tap(ui, 'F2 Сохранить')
            ui.wait('Задайте пароль root', 5)
            ui.send('temp-1\ttemp-1\r')
        else:
            ui.wait('Изменение настроек SSH', 5)
            ui.send('incorrect\r')
            ui.wait('Неверный пароль root', 10)
            with sqlite3.connect(store) as db:
                assert db.execute('SELECT name FROM profile').fetchall() == [('Alpha',)]
            db.close()
            ui.send('temp-1\r')
        ui.wait('SSH   Connections', 10)
    same_row(ui, 'Alpha', 'Beta')
    row_actions(ui, 'Beta', 'F4 Изменить', 1)
    frame = ui.wait('PEM key', 5)
    assert 'user@beta' in frame, frame
    ui.event('Escape')
    # A synthetic public fingerprint exercises deletion without an SSH connection.
    with sqlite3.connect(store) as db:
        db.execute("INSERT INTO trusted VALUES('test-host:22','SHA256:fixture')")
    db.close()
    tap(ui, 'F6 Узлы')
    frame = ui.wait('SSH   Trusted hosts', 5)
    assert 'Ins Создать' not in frame and 'соединение' not in frame and 'test-host:22' in frame, frame
    tap(ui, 'Del Забыть')
    answer(ui, 'Y Confirm', 0)
    ui.wait('Изменение настроек SSH', 5)
    ui.event('Escape')
    ui.wait('test-host:22', 5)
    row_actions(ui, 'test-host:22', 'Del Забыть')
    answer(ui, 'Y Confirm', 1)
    ui.wait('Изменение настроек SSH', 5)
    ui.send('temp-1\r')
    ui.wait('SSH   Trusted hosts', 10)
    with sqlite3.connect(store) as db:
        assert not db.execute('SELECT * FROM trusted').fetchall()
    db.close()
    ui.event('Escape')
    ui.event('Right')
    tap(ui, 'Del Забыть')
    half = bounds(ui, 'Забыть запись?')
    x, y, w, h = half
    ui.event(f'tap {x+w-3} {y+1}')
    assert bounds(ui, 'Забыть запись?')[3] > h
    ui.event(f'tap {x+w-7} {y}')
    assert bounds(ui, 'Забыть запись?') == half
    answer(ui, 'Y Confirm', 0)
    ui.wait('Изменение настроек SSH', 5)
    ui.send('temp-1\r')
    frame = ui.wait('SSH   Connections', 10)
    assert 'Alpha' in frame and 'Beta' not in frame, frame
    ui.event('Escape')
    ui.wait('Left.txt', 5)


def exercise(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for side in ('Left', 'Right'):
            (root / side).mkdir()
            (root / side / (side + '.txt')).touch()
        ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us', LMX_SDL_TEST_FONT='20')
        try:
            ui.wait('Left.txt', 45)
            ui.event('resize 1280 780')
            databases(ui, root)
            ssh(ui, root)
        finally:
            ui.close()
        # Editing the demo or deleting its rows must survive a clean start.
        demo = root / 'data' / 'demo.sqlite3'
        with sqlite3.connect(demo) as db:
            db.execute("UPDATE Books SET title='User edit' WHERE id=1")
            db.execute('DELETE FROM Sales')
        db.close()
        ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us', LMX_SDL_TEST_FONT='20')
        try:
            ui.wait('Left.txt', 45)
            two_columns(ui)
            ui.send('application: "DATABASES"\r')
            frame = ui.wait('SQLite Demo', 5)
            assert 'SSH' in frame and 'Права LMX' in frame, frame
            tap(ui, 'SQLite Demo')
            tap(ui, 'Books')
            ui.wait('User edit', 5)
            ui.event('Escape')
            ui.wait('Left.txt', 5)
            with sqlite3.connect(demo) as db:
                assert db.execute('SELECT count(*) FROM Sales').fetchone() == (0,)
            db.close()
        finally:
            ui.close()
    print('PASS SQLite Demo and local SSH profiles, wrapped buttons, row actions, schema, confirmation, restart')


if __name__ == '__main__':
    exercise(Path(sys.argv[1]).resolve())
