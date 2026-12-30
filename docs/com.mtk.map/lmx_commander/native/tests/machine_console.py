"""Drive the same Commander scenarios on a POSIX PTY and a private Win32 console."""
import os
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'http' / 'network'))

# In the isolated test tree there is exactly one remote place. END selects
# it after the Windows drive list or directly after Local on POSIX.
PLACES, OWNER, ENTER = '\033[1;3Q', '\033[F', '\r'


def win_env(root, config):
    # Keep application settings and any credentials from the caller out.
    env = dict(config)
    env.setdefault('SystemRoot', os.environ['SystemRoot'])
    env.update(PATH=str(Path(env['SystemRoot']) / 'System32'),
               HOME=str(root), TMP=str(root), TEMP=str(root),
               LMX_LEFT='Left', LMX_RIGHT='Right')
    return env


# KEY_EVENT_RECORD fields used by Commander. Text arrives as Unicode,
# independently of the user's keyboard layout. Alt is LEFT_ALT_PRESSED.
_KEYS = {
    '\033[21;2~': (0x79, 16, 0),
    PLACES: (0x71, 2, 0), OWNER: (0x23, 0, 0), '\033[H': (0x24, 0, 0),
    '\033[1;5H': (0x24, 8, 0), '\033[1;5F': (0x23, 8, 0), '\x06': (0x46, 8, 6),
    '\033[B': (0x28, 0, 0), '\t': (9, 0, 9), ENTER: (13, 0, 13),
    '\033': (27, 0, 27), '\033[A': (0x26, 0, 0),
    '\033[D': (0x25, 0, 0), '\x7f': (8, 0, 8),
    '\032': (0x5A, 8, 26), '\031': (0x59, 8, 25),
    '\033[2~': (0x2D, 0, 0), '\025': (0x55, 8, 21),
}
for index, suffix in enumerate(('OQ', 'OR', 'OS', '[15~', '[17~', '[18~', '[19~', '[20~', '[21~', '[23~', '[24~')):
    _KEYS['\033' + suffix] = (0x71 + index, 0, 0)
for letter in 'vdqpn':
    _KEYS['\033' + letter] = (ord(letter.upper()), 2, ord(letter))


def events(text):
    result = []
    while text:
        if text[0] == '\033' and len(text) > 1:
            sequence = next((s for s in _KEYS if len(s) > 1 and text.startswith(s)), None)
            if not sequence:
                raise ValueError('Unsupported Commander test key ' + repr(text))
        else:
            sequence = text[0]
        if sequence in _KEYS:
            result.append(_KEYS[sequence])
        else:
            codes = sequence.encode('utf-16-le')
            result.extend((0, 0, int.from_bytes(codes[i:i+2], 'little'))
                          for i in range(0, len(codes), 2))
        text = text[len(sequence):]
    return result


class WindowsTerminal:
    def __init__(self, exe, tmp, *, arguments=(), **env):
        from win_console import Console
        self.tmp = Path(tmp).resolve()
        self.prefix = '/' + self.tmp.as_posix()
        self.w = max(160, 2 * (len(self.prefix) + 22))
        self.raw = b''
        self.old = ''
        self.console = Console([exe, *arguments], cwd=self.tmp, env=win_env(self.tmp, env),
                               launcher=bool(arguments),
                               width=self.w, height=40)

    def fit_path(self, relative, w, h):
        # Start with sufficient room so the first frame needs no resize.
        if self.w < w:
            self.console.resize(w, h)

    def frame(self):
        rows = self.console.screen()
        if not rows:
            return ''
        self.w = len(rows[0])
        half = self.w // 2
        # Keep the second panel aligned when abbreviating a long path.
        def normalize(row):
            left = row[:half].replace(self.prefix, '/demo')
            right = row[half:].replace(self.prefix, '/demo')
            return (left.ljust(half) + right).rstrip()
        return '\n'.join(map(normalize, rows))

    def send(self, text):
        self.old = self.frame()
        self.console.keys(events(text))

    def read_output(self, timeout):
        # Poll the visible buffer, including transient byte counts. No PTY
        # or ANSI-output recoding is involved on Windows.
        time.sleep(min(timeout, .005))
        page = self.frame()
        if not page or page == self.old:
            return False
        self.old = page
        self.raw = (self.raw + page.encode('utf-8') + b'\n')[-500000:]
        return True

    def wait(self, text='', timeout=30, *, occurrences=1):
        end = time.monotonic() + timeout
        previous = self.old
        changed = False
        while time.monotonic() < end:
            if self.console.poll() is not None:
                break
            frame = self.frame()
            changed = changed or frame != self.old
            if changed and frame and frame == previous and frame.count(text) >= occurrences:
                self.old = frame
                return frame
            previous = frame
            time.sleep(.04)
        raise AssertionError((text, self.console.poll(), previous))

    def close(self):
        try:
            if self.console.poll() is None:
                self.console.keys(events('\033[21~'))
            status = self.console.wait(timeout=10)
            assert status == 0, status
        finally:
            self.console.close()


if os.name == 'nt':
    Terminal = WindowsTerminal
else:
    from terminal import Terminal
