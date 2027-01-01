"""Exercise exact assignments, the private root prompt and read-only access."""
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, tap
from processes_sdl import choose


def exercise(exe, home):
    for side in ('Left', 'Right'):
        (home / side).mkdir()
    (home / 'Left/base.txt').write_text('left\n')
    (home / 'Right/other.txt').write_text('right\n')
    registry = home / 'data/rights.sqlite3'
    before, after = 'original_TEST_пароль', 'replacement_TEST_пароль'

    def rows():
        with sqlite3.connect(registry.as_uri() + '?mode=ro', uri=True) as db:
            data = db.execute('SELECT realm, document, object, subject, role, ceiling, mask, revoked'
                              ' FROM lmx_rights ORDER BY id').fetchall()
        db.close()
        return data

    def secret(value):
        ui.event('text ' + value)
        frame = ui.wait('*' * len(value), 6)
        assert value not in frame and 'TEST' not in frame and 'original_' not in frame
        ui.event('Return')

    def grant(table, role, writable):
        ui.event('F7')
        ui.wait('Предел роли', 5)
        ui.send('window\t' + table + '\talice\t' + role)
        if writable:
            # Skip Read, allow Write for this role, then grant it as well.
            ui.send('\t\t \t\t\t ')
            assert ui.frame().count('✓ Писать') == 2
        tap(ui, 'F2 Далее')
        ui.wait('Подтвердите назначение роли', 5)

    ui = Sdl(str(exe), home)
    try:
        ui.wait('base.txt', 10)
        # Two physical columns are needed for the horizontal navigation
        # and the full labels on the three role switches.
        ui.event('columns 144')
        ui.event('resize 1480 920')
        tap(ui, 'Applications')
        ui.wait('Калькулятор', 5)
        choose(ui, 'Права')
        assert 'Нет назначенных ролей' in ui.wait('F7 Назначить роль', 5)
        tap(ui, 'F2 Пароль root')
        frame = ui.wait('Задайте пароль root', 5).splitlines()
        key_row = next(i for i, line in enumerate(frame) if '║Новый' in line)
        assert '║Повтор' in frame[key_row + 2], frame
        # A tap in the lower half must focus that exact field.
        ui.event(f'tap 17 {key_row + 3}')
        ui.event('text X')
        frame = ui.frame().splitlines()
        assert '*' in frame[key_row + 2] and '*' not in frame[key_row], frame
        ui.event('Ctrl+U')
        ui.event(f'tap 17 {key_row}')
        # 64 four-byte characters exceed the field. Focus changes must
        # never silently turn a truncated prefix into the new password.
        ui.event('text ' + '🔒' * 64)
        assert '🔒' not in ui.wait('Максимум 255 байтов', 12)
        ui.send('\tX')
        ui.event('F2')
        ui.wait('Максимум 255 байтов', 5)
        ui.send('\x15\t\x15')
        ui.event('Shift+Tab')
        secret(before)
        secret('mismatch_TEST')
        ui.wait('Новые пароли не совпадают', 5)
        assert not (home / 'data/root.argon2id').exists()
        secret(before)
        secret(before)
        ui.wait('Пароль root сохранён', 10)
        assert rows() == []
        grant('items', 'reader', False)
        secret('incorrect_TEST')
        ui.wait('Неверный пароль root', 10)
        assert rows() == []
        secret(before)
        ui.wait('Роль назначена', 10)
        expected = [('local', 'window', 'items', 'alice', 'reader', 1, 1, 0)]
        assert rows() == expected
        ui.event('F2')
        ui.wait('Смена пароля root', 5)
        secret(before)
        secret(after)
        secret(after)
        ui.wait('Пароль root сохранён', 10)
        grant('items_archive', 'editor', True)
        secret(before)
        ui.wait('Неверный пароль root', 10)
        assert rows() == expected
        secret(after)
        frame = ui.wait('Роль назначена', 10)
        assert 'reader' in frame and 'editor' in frame and '│' in frame
        expected.append(('local', 'window', 'items_archive', 'alice', 'editor', 3, 3, 0))
        assert rows() == expected
        ui.event('F8')
        ui.wait('Отозвать права?', 5)
        ui.event('F2')
        ui.wait('Подтвердите отзыв прав', 5)
        ui.event('Escape')
        assert rows() == expected
        tap(ui, 'F8 Отозвать')
        tap(ui, 'F2 Далее')
        secret(after)
        frame = ui.wait('Права отозваны', 10)
        assert 'отозвано' in frame and 'F8 Отозвать' not in frame
        expected[1] = (*expected[1][:-1], 1)
        assert rows() == expected
    finally:
        ui.close()

    ui = Sdl(str(exe), home)
    try:
        ui.wait('base.txt', 10)
        # Two physical columns are needed for the horizontal navigation
        # and the full labels on the three role switches.
        ui.event('columns 144')
        ui.event('resize 1480 920')
        ui.send('application: "PERMISSIONS"\r')
        frame = ui.wait('reader', 6)
        assert 'editor' in frame and 'Введите пароль root' not in frame
        ui.event('Right')
        ui.event('Return')
        frame = ui.wait('Предел роли', 5)
        assert 'активно' in frame and 'reader' in frame and '✓ Читать' in frame
        ui.event('Escape')
        assert rows() == expected
        for path in (registry, home / 'data/root.argon2id'):
            data = path.read_bytes()
            assert before.encode() not in data and after.encode() not in data
    finally:
        ui.close()


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        exercise(Path(sys.argv[1]).resolve(), Path(tmp))
    print('PASS local permissions, root verification and change, masked fields, exact revocation')
