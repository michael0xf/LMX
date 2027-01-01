"""Run the real terminal Commander, including its SGR input, without a desktop."""
import fcntl
import os
from pathlib import Path
import pty
import re
import select
import signal
import struct
import subprocess
import sys
import tempfile
import termios
import time

# Each nc_present redraw starts at the home cursor and ends with a flush.
CLEAR = b'\x1b[H\x1b[2J'
RUN = re.compile(r'\x1b\[(\d+);(\d+)H(?:\x1b\[[;0-9]*m)?([^\x1b]+)')


class Terminal:
    def __init__(self, exe, folder):
        for side in ('Left', 'Right'):
            (folder / side).mkdir()
            (folder / side / (side + '.txt')).touch()
        env = dict(HOME=str(folder), LMX_APP_DIR=str(folder), TERM='xterm-256color',
                   LANG='C.UTF-8', PATH='', XKB_DEFAULT_LAYOUT='us,ru,de',
                   LMX_LEFT='Left', LMX_RIGHT='Right')
        self.master, slave = pty.openpty()
        self.width = 160
        fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack('HHHH', 36, self.width, 0, 0))
        self.child = subprocess.Popen([exe], stdin=slave, stdout=slave, stderr=slave,
                                      cwd=folder, env=env, start_new_session=True)
        os.close(slave)
        self.cells = []
        self.raw = b''

    def close(self):
        try:
            os.killpg(self.child.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        os.close(self.master)
        self.child.wait(timeout=10)

    def screen(self):
        return '\n'.join(f'{y} {x} {text!r}' for y, x, text in self.cells if text.strip())

    def send(self, value='', expect=None, timeout=10):
        if value:
            os.write(self.master, value.encode())
        data = b''
        stop = time.monotonic() + timeout
        while time.monotonic() < stop:
            if select.select([self.master], [], [], 0.1)[0]:
                try:
                    block = os.read(self.master, 65536)
                except OSError:
                    break
                if not block:
                    break
                data += block
                if len(data) > 1048576:
                    data = data[-524288:]
                continue
            if CLEAR not in data:
                continue
            self.raw = data.rsplit(CLEAR, 1)[1]
            self.cells = [(int(y), int(x), text)
                          for y, x, text in RUN.findall(self.raw.decode('utf-8', 'replace'))]
            if self.cells and (expect is None or expect in ''.join(c[2] for c in self.cells)):
                return
        raise AssertionError((value, expect, self.child.poll(), self.screen(), data[-240:]))

    def key(self, label):
        for y, x, text in self.cells:
            if (y >= 6 or label in ('[Kbd]', '[+]')) and text.strip() == label:
                return x + len(text) // 2, y
        raise AssertionError((label, self.screen()))

    def tap(self, *labels):
        for label in labels:
            x, y = self.key(label)
            self.send(f'\x1b[<0;{x};{y}M\x1b[<0;{x};{y}m')

    def contains(self, text):
        return text in ''.join(c[2] for c in self.cells)


def expanded(ui):
    ui.send(expect='Left.txt', timeout=45)
    ui.tap('[+]')
    assert any(y == 1 and x == 1 and t.startswith('>') for y, x, t in ui.cells), ui.screen()
    # In the viewer the first line belongs to Commander. A click there
    # must focus the command editor before the reader handles the arrow.
    ui.send('\x1b[B\x1bOR', 'View  ')
    ui.send('xy')
    ui.send('\x1b[<0;3;1M\x1b[<0;3;1m')
    ui.send('\x1b[DK')
    assert any(y == 1 and x == 3 and t.strip() == 'xKy' for y, x, t in ui.cells), ui.screen()
    ui.send('\x1bOS', 'Edit  ')
    assert not ui.contains('xKy') and not any(t.startswith('>') for _, _, t in ui.cells), ui.screen()
    ui.send('\x1b', 'Left.txt')
    assert ui.contains('xKy'), ui.screen()
    print('PASS terminal expanded panel, viewer, command focus and editor draft restore')


def exercise(ui):
    ui.send(expect='Left.txt', timeout=45)
    ui.send('\x1bk', 'αΩ')
    for label in ('Esc', '⇄', 'AI', 'US', 'αΩ', 'RU', 'ƒx', '#+=', 'Á', '⌫', 'Del',
                  '⇪', 'Tab', 'Ins', '⇧', 'Ctrl', 'Alt', 'Fn', '␣', '↵',
                  'Fα', 'Fβ', 'Fγ', *(f'F{i}' for i in range(1, 10))):
        ui.key(label)
    # Preserve physical positions on the math and symbol layouts.
    ui.tap('US')
    keys = {k: ui.key(k) for k in "1234567890-=eyxc[];',./\\`"}
    ui.tap('ƒx')
    assert all(ui.key(k) == pos for k, pos in keys.items()), ui.screen()
    ui.tap('2nd')
    assert all(ui.key(k) == keys[k] for k in '1234567890'), ui.screen()
    ui.tap('#+=')
    assert all(ui.key(k) == pos for k, pos in keys.items() if k not in 'eyxc'), ui.screen()
    ui.tap('US')
    # The same reconnect action is available through SGR mouse reports.
    original = ui.key('Ctrl')
    ui.tap('⇄')
    assert ui.contains('Right.txt') and ui.contains('Left.txt'), ui.screen()
    assert original[0] < ui.width // 2 < ui.key('Ctrl')[0], ui.screen()
    assert any(y == 2 and x == 1 and t.startswith('>') for y, x, t in ui.cells), ui.screen()
    ui.tap('US', 'q')
    assert any(y == 2 and x == 3 and t.strip() == 'q' for y, x, t in ui.cells), ui.screen()
    ui.tap('⌫')
    ui.tap('⇄')
    assert ui.contains('Left.txt') and ui.contains('Right.txt'), ui.screen()
    assert ui.key('Ctrl') == original
    ui.tap('Fn')
    for key in ('Hom', 'End', 'PgU', 'PgD'):
        ui.key(key)
    ui.tap('End', 'Hom', '⇄', '⇄', 'αΩ', 'α', '΄', 'α', 'RU', 'ф')
    ui.key('PgD')
    ui.tap('Fn')
    ui.key('↓')
    assert ui.contains('αάф'), ui.screen()
    ui.tap('RU')
    ui.key('DE')
    ui.tap('US', '⇧', '⇧', '⇪', 'A', '⇪', 'a')
    assert ui.contains('αάфAa'), ui.screen()
    ui.tap('#+=', '!')
    assert ui.contains('αάфAa!'), ui.screen()
    ui.tap('US', 'Ctrl', 'u')
    assert ui.key('Ctrl')[0] > ui.width // 2, ui.screen()
    # A second Ctrl+U needs no second modifier tap. Release Ctrl
    # explicitly and make sure the next key is printable again.
    ui.tap('u')
    assert ui.key('Ctrl')[0] < ui.width // 2, ui.screen()
    ui.tap('Ctrl', 'x')
    assert ui.contains('αάфAa!x'), ui.screen()
    ui.send('\x7f' * 7)
    assert not ui.contains('αάфAa!'), ui.screen()
    ui.tap('AI')
    assert ui.contains('LMX_KEYBOARD_URL'), ui.screen()
    # One-shot Alt+K still closes the keyboard with Ctrl latched.
    # The new keyboard must start with Ctrl released.
    ui.tap('Ctrl', 'Fn', 'Alt', 'k')
    assert not ui.contains('αΩ'), ui.screen()
    ui.tap('[Kbd]', 'US', 'q')
    ui.key('←')
    assert any(y == 2 and x == 3 and t.strip() == 'q' for y, x, t in ui.cells), ui.screen()
    ui.tap('⌫')
    ui.key('αΩ')
    ui.send('\x1bk')
    assert not ui.contains('αΩ'), ui.screen()
    ui.send('application: "CALC"\r', 'Calculator.lmx')
    assert not ui.contains('αΩ'), ui.screen()
    ui.send('\x1bk', 'sin')
    ui.key('ƒx')
    ui.key('R20')
    ui.tap('2nd')
    ui.key('asin')
    # On a 23-cell panel the labels can shrink. The first key after
    # Tab must still execute asin, then sin at the same coordinates.
    fcntl.ioctl(ui.master, termios.TIOCSWINSZ, struct.pack('HHHH', 24, 48, 0, 0))
    ui.send(expect='Fα')
    for key in ('Fα', 'Fβ', 'Fγ'):
        ui.key(key)
    y = next(y for y, x, t in ui.cells if t.strip() in ('Tab', '↹'))
    row = [x for j, x, t in ui.cells if j == y and x <= 23 and t.strip()]
    assert len(row) == 13, ui.screen()
    x = row[1]
    tap = f'\x1b[<0;{x};{y}M\x1b[<0;{x};{y}m'
    ui.send(tap, 'asin(')
    ui.send(tap, 'asin(sin(')
    ui.send('\x1bk')
    assert not ui.contains('αΩ'), ui.screen()
    print('PASS terminal keyboard: Alt+K, SGR clicks, function keys, layouts, '
          'composition, modifiers, AI configuration and manual calculator pad.')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: python3 keyboard_terminal.py /path/to/terminal/lmx')
    for check in (expanded, exercise):
        with tempfile.TemporaryDirectory() as temp:
            ui = Terminal(Path(sys.argv[1]).resolve(), Path(temp))
            try:
                check(ui)
            finally:
                ui.close()
