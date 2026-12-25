"""Live test with an isolated, freshly provisioned owner and reader.

Usage: python3 -B shared.py COMMANDER CLIENT OWNER_KEYS READER_KEYS IP PORT SUBJECT
The fixture owner is #1. The unused SUBJECT in 2..5 is granted and revoked
twice. Seed a cell "Shared note" before the test. Supply directories, never
key bytes. Point only at a disposable local test service.
"""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal
from api import exchange, fields, check

ESC, ENTER = '\033', '\r'
F2, F5, F8, F9 = '\033OQ', '\033[15~', '\033[19~', '\033[20~'
DOWN, END, OPEN = '\033[B', '\033[F', '\033w'


def run(exe, client, owner, reader, ip, port, who):
    assert 2 <= who <= 5 and ip.startswith('127.')
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        (root / 'Left' / 'start.txt').touch()
        pipe = root / 'local'
        cfg = dict(LMX_MIX_CLIENT=str(client), LMX_MIX_IP=ip,
                   LMX_MIX_PORT=port, LMX_MIX_MODE='client')
        host = Terminal(exe, root, LMX_MIX_KEYS=str(owner),
                        LMX_COMMANDER_PIPE=str(pipe), **cfg)
        guest = Terminal(exe, root, LMX_MIX_KEYS=str(reader), **cfg)

        def press(tty, keys, expected):
            tty.send(keys)
            return tty.wait(expected, timeout=32)

        def agent(status, op, **args):
            return check(exchange(host, pipe, fields(op, **args)), status)

        def proposed(op, **args):
            agent('pending', op, **args)
            if 'F2 Confirm' not in host.frame():
                host.wait('F2 Confirm')
            assert 'Agent' in host.frame() and f'#{who}' in host.frame()

        try:
            host.wait('start.txt')
            guest.wait('start.txt')
            assert 'mixGrant subject mask' in agent('ok', 'describe')
            agent('busy', 'mixGrant', subject=who, mask=1)
            first = press(host, F9 + DOWN * 5 + ENTER + DOWN * 2 + ENTER, 'Alt+W')
            assert 'Отзыв прав' in first
            panel = press(host, END + ENTER, 'Shared note')
            assert 'Моя роль   #1' in panel and 'Владелец #1' in panel
            assert all(f'Участник #{n}' in panel for n in range(2, 6))
            assert 'Shared note' not in press(guest, OPEN, 'Denied by owner')
            for args in [dict(subject=1, mask=1), dict(subject=who, mask=0),
                         dict(subject=who, mask=7), dict(subject=who, mask=1, confirm=1)]:
                agent('invalid', 'mixGrant', **args)
            proposed('mixGrant', subject=who, mask=1)
            agent('invalid', 'confirm')
            agent('invalid', 'keys', key='F2')
            agent('busy', 'mixRevoke', subject=who)
            press(host, 'y' + ENTER, 'F2 Confirm')
            assert 'Shared note' not in press(guest, ENTER, 'Denied by owner')
            press(host, ESC, 'Cancelled')
            proposed('mixGrant', subject=who, mask=1)
            host.resize(38, 15)
            host.wait('Resize')
            press(host, F2, 'Resize')
            host.resize(96, 20)
            host.wait('F2 Confirm')
            press(host, F2, 'Granted')
            seen = press(guest, ENTER, 'Shared note')
            assert f'Моя роль   #{who}   Чтение' in seen
            assert 'F5 Grant' not in seen
            proposed('mixRevoke', subject=who)
            press(host, ESC, 'Cancelled')
            press(guest, ENTER, 'Shared note')
            proposed('mixRevoke', subject=who)
            press(host, F2, 'Revoked')
            assert 'Shared note' not in press(guest, ENTER, 'Denied by owner')
            press(host, DOWN * (who - 2) + F5, f'Keyboard   Grant #{who}')
            press(host, F2, 'Granted')
            press(guest, ENTER, 'Shared note')
            press(host, F8, f'Keyboard   Revoke #{who}')
            press(host, F2, 'Revoked')
            assert 'Shared note' not in press(guest, ENTER, 'Denied by owner')
            press(host, ESC, 'start.txt')
        finally:
            guest.close()
            host.close()
    print('PASS: shared Mix, role, two clients, keyboard and agent proposals, denial after revoke')


if __name__ == '__main__':
    argv = sys.argv
    if not __debug__ or len(argv) != 8:
        raise SystemExit(__doc__)
    run(*(Path(x).resolve() for x in argv[1:5]), argv[5], argv[6], int(argv[7]))
