"""Exercise real profile lists, standard toolbars and local database navigation.
No SSH connection or database server is contacted.
"""
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, tap


def same_row(ui, first, second):
    frame = ui.wait(second, 5)
    for line in frame.splitlines():
        if first in line and second in line:
            gap = line[line.index(first) + len(first):line.index(second)]
            assert '│' in gap, line
            return
    raise AssertionError(frame)


def row_actions(ui, label):
    for y, line in enumerate(ui.frame().splitlines()):
        if label in line:
            start = line.index(label) + len(label)
            x = line.find('…', start)
            assert x >= 0, line
            ui.event(f'tap {x} {y}')
            ui.wait('Действия', 5)
            return
    raise AssertionError(label)


def databases(ui, root):
    ui.send('application: "DATABASES"\r')
    frame = ui.wait('Ins Создать соединение', 5)
    assert 'SQLite Demo' in frame and 'F4 Изменить' in frame, frame
    assert 'PostgreSQL' not in frame and 'MongoDB' not in frame, frame
    assert not (root / '.lmx-ssh.sqlite3').exists()
    demo = root / '.lmx' / 'demo.sqlite3'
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
    row_actions(ui, 'Books')
    tap(ui, 'F7 Схема')
    ui.wait('sqlite_schema', 5)
    ui.event('Backspace')
    same_row(ui, 'Books', 'Stock')
    tap(ui, 'sqlite_sequence')
    ui.wait('⌫ Таблицы', 5)
    ui.wait('Sales', 5)
    ui.event('Backspace')
    ui.wait('sqlite_sequence', 5)
    tap(ui, 'Books')
    ui.wait('Онегин', 5)
    tap(ui, '⌫ Таблицы')
    tap(ui, '⌫ Соединения')
    ui.wait('SQLite Demo', 5)
    for name in ('Orders', 'Stock'):
        path = root / (name + '.db')
        with sqlite3.connect(path) as db:
            db.execute('CREATE TABLE first_table(value TEXT)')
            db.execute('CREATE TABLE second_table(value TEXT)')
            db.execute('INSERT INTO second_table VALUES(?)', (name + '_item',))
        db.close()
        tap(ui, 'Ins Создать соединение')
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
    row_actions(ui, 'Orders')
    tap(ui, 'F4 Изменить')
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
    tap(ui, 'Y Confirm')
    frame = ui.wait('F4 Изменить', 5)
    assert 'Orders' in frame and 'Stock' not in frame and (root / 'Stock.db').exists(), frame
    ui.event('Escape')
    ui.wait('Left.txt', 5)


def ssh(ui, root):
    ui.send('application: "SSH"\r')
    frame = ui.wait('SSH   Connections', 5)
    assert 'Ins Создать соединение' in frame and 'Del Забыть' not in frame, frame
    store = root / '.lmx-ssh.sqlite3'
    assert not store.exists()
    for name in ('Alpha', 'Beta'):
        tap(ui, 'Ins Создать соединение')
        ui.wait('Address', 5)
        ui.send('user@' + name.lower() + '\t' + name)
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
    row_actions(ui, 'Beta')
    tap(ui, 'F4 Изменить')
    frame = ui.wait('PEM key', 5)
    assert 'user@beta' in frame, frame
    ui.event('Escape')
    # A synthetic public fingerprint exercises deletion without an SSH connection.
    with sqlite3.connect(store) as db:
        db.execute("INSERT INTO trusted VALUES('test-host:22','SHA256:fixture')")
    db.close()
    tap(ui, 'F6 Узлы')
    frame = ui.wait('SSH   Trusted hosts', 5)
    assert 'Ins Создать соединение' not in frame and 'test-host:22' in frame, frame
    tap(ui, 'Del Забыть')
    tap(ui, 'Y Confirm')
    ui.wait('Изменение настроек SSH', 5)
    ui.event('Escape')
    ui.wait('test-host:22', 5)
    tap(ui, 'Del Забыть')
    tap(ui, 'Y Confirm')
    ui.wait('Изменение настроек SSH', 5)
    ui.send('temp-1\r')
    ui.wait('SSH   Trusted hosts', 10)
    with sqlite3.connect(store) as db:
        assert not db.execute('SELECT * FROM trusted').fetchall()
    db.close()
    ui.event('Escape')
    ui.event('Right')
    tap(ui, 'Del Забыть')
    ui.wait('Забыть запись?', 5)
    tap(ui, 'Y Confirm')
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
        ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
        try:
            ui.wait('Left.txt', 45)
            databases(ui, root)
            ssh(ui, root)
        finally:
            ui.close()
        # Editing the demo or deleting its rows must survive a clean start.
        demo = root / '.lmx' / 'demo.sqlite3'
        with sqlite3.connect(demo) as db:
            db.execute("UPDATE Books SET title='User edit' WHERE id=1")
            db.execute('DELETE FROM Sales')
        db.close()
        ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
        try:
            ui.wait('Left.txt', 45)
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
    print('PASS SQLite Demo and SSH, tables and schema, keyboard, pointer, restart')


if __name__ == '__main__':
    exercise(Path(sys.argv[1]).resolve())
