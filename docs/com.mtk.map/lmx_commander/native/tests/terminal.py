"""Black-box PTY test. Only the test driver runs Python."""
from pathlib import Path
import fcntl
import os
import pty
import re
import select
import struct
import subprocess
import sys
import tempfile
import termios
import time
import unicodedata

CSI = re.compile(r'\033\[([?;\d]*)([A-Za-z])')


class Terminal:
    def __init__(self, exe, tmp, *, arguments=(), **env):
        self.master, self.slave = pty.openpty()
        self.raw = b''
        self.updated = False
        self.resize(96, 20)
        self.before = self.settings()
        # Commander displays the physical path, including /private on macOS.
        self.tmp = Path(tmp).resolve()
        self.app = subprocess.Popen([exe, *arguments], cwd=tmp, stdin=self.slave, stdout=self.slave,
                                    stderr=self.slave, start_new_session=True,
                                    env=dict(HOME=str(tmp), PATH='/usr/bin:/bin', TERM='xterm-256color',
                                             LC_ALL='en_US.UTF-8' if sys.platform == 'darwin' else 'C.UTF-8',
                                             LESSHISTFILE='-', LMX_LEFT='Left',
                                             LMX_RIGHT='Right', **env))

    def settings(self):
        attrs = termios.tcgetattr(self.slave)
        if sys.platform == 'darwin':
            # Darwin may mark pending input for reprocessing after raw mode.
            # Compare every other bit of c_lflag and all other fields.
            attrs[3] &= ~termios.PENDIN
        return attrs

    def resize(self, w, h):
        self.w, self.h = w, h
        fcntl.ioctl(self.slave, termios.TIOCSWINSZ, struct.pack('HHHH', h, w, 0, 0))

    def fit_path(self, relative, w, h):
        # Leave room in each panel for the row number, mark and actual
        # path. The /demo substitution happens only after rendering.
        path = str(self.tmp / relative)
        cells = sum(2 if unicodedata.east_asian_width(ch) in ('F', 'W') else 1 for ch in path)
        self.resize(max(w, 2 * (cells + 10)), h)

    def frame(self):
        text = self.raw.rsplit(b'\x1b[2J', 1)[-1].decode('utf8', 'replace')
        screen = [[' '] * self.w for _ in range(self.h)]
        row, col, prev = 0, 0, 0
        # A final synthetic CSI flushes text after the last real sequence.
        for hit in CSI.finditer(text + '\033[m'):
            for ch in text[prev:hit.start()]:
                if row < self.h and col < self.w:
                    screen[row][col] = ch
                col += 2 if unicodedata.east_asian_width(ch) in ('F', 'W') else 1
            if hit[2] == 'H':
                row, col = (int(i) - 1 for i in hit[1].split(';')) if hit[1] else (0, 0)
            prev = hit.end()
        def normalize(row):
            line = ''.join(row).rstrip()
            # Normalize each title independently without shifting the other pane.
            if self.w >= self.h * 2 and str(self.tmp) in line[:self.w // 2] and len(line) > self.w // 2:
                start = self.w // 2
                left = line[:start].replace(str(self.tmp), '/demo')
                line = left.ljust(start) + line[start:]
            return line.replace(str(self.tmp), '/demo')
        return '\n'.join(normalize(row) for row in screen)

    def send(self, keys):
        os.write(self.master, keys.encode('utf8'))

    def read_output(self, timeout):
        # A redraw can fill a small PTY while the harness waits for a file
        # or process exit. Keep that output for the next screen assertion.
        if not select.select([self.master], [], [], timeout)[0]:
            return False
        self.raw = (self.raw + os.read(self.master, 65536))[-500000:]
        self.updated = True
        return True

    def wait(self, text='', timeout=None, *, occurrences=1):
        # The first frame includes loading the graph on a busy build host.
        if timeout is None:
            timeout = 7 if self.raw else 30
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if not self.read_output(.08) and self.updated:
                frame = self.frame()
                if frame.count(text) >= occurrences:
                    self.updated = False
                    return frame
            if self.app.poll() is not None:
                break
        raise AssertionError((text, self.app.poll(), self.raw[-300:], self.frame()))

    def close(self):
        try:
            if self.app.poll() is None:
                self.send('\033[21~')
                end = time.monotonic() + 4
                while self.app.poll() is None:
                    if time.monotonic() >= end:
                        raise subprocess.TimeoutExpired(self.app.args, 4)
                    self.read_output(.02)
            assert self.app.returncode == 0, self.app.returncode
            after = self.settings()
            assert after == self.before, (self.before, after)
        finally:
            if self.app.poll() is None:
                self.app.kill()
                self.app.wait()
            os.close(self.master)
            os.close(self.slave)


def sample(exe, output):
    with tempfile.TemporaryDirectory() as root:
        tmp = Path(root)
        for side in ('Left', 'Right'):
            (tmp / side).mkdir()
        (tmp / 'Left' / 'Входящие').mkdir()
        (tmp / 'Left' / 'заказ.lmx').write_bytes(b'order:\n    id: "A17"\n')
        (tmp / 'Right' / 'reply.lmx').touch()
        test = Terminal(exe, tmp)
        def view(name, expected):
            frame = test.wait(expected)
            if output:
                Path(output, name + '.txt').write_bytes((frame + '\n').encode())
            return frame
        try:
            files = view('files', 'заказ.lmx')
            assert 'reply.lmx' in files and '1 Help' in files and '10 Quit' in files
            test.send('\033[B\r')
            test.wait('/Left/Входящие')
            test.send('\r')
            test.wait('заказ.lmx')
            test.send('\033[20~')
            test.wait('Меню')
            test.send('\033')
            test.wait('заказ.lmx')
            test.send('\033[<0;57;1M')
            view('tools', 'Калькулятор')
            test.send('\033')
            test.wait('заказ.lmx')
            test.resize(56, 30)
            portrait = view('portrait', 'Bottom')
            assert 'Top' in portrait and '5 Copy' in portrait and '10 Quit' in portrait
            test.send('Привет')
            test.wait('Привет')
            test.send('\x0f')
            hidden = test.wait('Привет')
            assert 'заказ.lmx' not in hidden and '> Привет' in hidden.splitlines()[-1]
            test.send('\x0f')
            test.wait('заказ.lmx')
        finally:
            test.close()
    print('PASS: PTY, Mix menu, mouse, Unicode, resize, panel visibility and restoration')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    sample(Path(sys.argv[1]).resolve(), sys.argv[2] if len(sys.argv) > 2 else None)
