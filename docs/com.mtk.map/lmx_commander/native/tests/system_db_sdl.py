"""Check SQL and row approvals through the real Commander event loop."""
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl


def exercise(exe, root):
    for directory in ('Left', 'Right'):
        (root / directory).mkdir()
    source = root / 'Left' / 'build.sqlite'
    verifier = root / 'data' / 'root.argon2id'
    password = 'local_TEST_42'
    with sqlite3.connect(source) as db:
        db.execute('CREATE TABLE items(id INTEGER PRIMARY KEY, code TEXT, qty INTEGER)')
        db.execute("INSERT INTO items VALUES(1,'test-item',1)")
    db.close()

    def quantity():
        with sqlite3.connect(source.as_uri() + '?mode=ro', uri=True) as db:
            result = db.execute('SELECT qty FROM items').fetchall()
        db.close()
        return result

    def close_query():
        ui.event('Escape')
        ui.wait('Discard query?', 6)
        ui.send('y')
        ui.wait('F9', 6)

    def run(sql):
        ui.event('F9')
        ui.wait('Query', 6)
        ui.send(sql)
        ui.event('F9')

    def confirm():
        ui.wait('Run command?', 6)
        ui.send('y')

    ui = Sdl(str(exe), root)
    try:
        ui.wait('build.sqlite', 35)
        ui.event('resize 1800 800')
        ui.event('Down')
        ui.send('application: "DATABASES"\r')
        ui.wait('SQLite Demo', 6)
        ui.event('Return')
        ui.wait('items', 6)
        run('WITH list AS (SELECT code FROM items) SELECT * FROM list')
        ui.wait('test-item', 6)
        assert not verifier.exists()
        close_query()
        run('UPDATE items SET qty=qty+1')
        confirm()
        ui.wait('Задайте пароль root', 6)
        assert quantity() == [(1,)]
        ui.send(password)
        assert password not in ui.wait('*' * len(password), 6)
        ui.send('\t' + password + '\r')
        ui.wait('Command completed', 12)
        assert quantity() == [(2,)]
        assert verifier.read_bytes().startswith(b'$argon2id$')
        assert password.encode() not in verifier.read_bytes()
        if sys.platform != 'win32':
            assert verifier.stat().st_mode & 0o077 == 0
        ui.event('F9')
        confirm()
        ui.wait('Запись в системную таблицу', 6)
        ui.send('wrong\r')
        ui.wait('Неверный пароль root', 12)
        ui.event('Escape')
        assert quantity() == [(2,)]
        close_query()
        ui.event('Backspace')
        ui.wait('items', 6)
        ui.event('Return')
        ui.wait('test-item', 6)
        ui.event('F8')
        ui.wait('Delete 1 row', 6)
        ui.send('y')
        ui.wait('Запись в системную таблицу', 6)
        assert quantity() == [(2,)]
        ui.send(password + '\r')
        ui.wait('(empty)', 12)
        assert quantity() == []
        ui.event('Escape')
        ui.wait('build.sqlite', 6)
    finally:
        ui.close()


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        exercise(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS free SELECT, private root setup, per-command verification, cancellation, row delete')
