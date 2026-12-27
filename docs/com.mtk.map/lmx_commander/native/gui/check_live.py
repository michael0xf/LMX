"""SDL event helper for remaining Python clients. Other cases use tests/live.sh.

python3 -B gui/check_live.py CAPTURES/bin/lmx_commander TREE/product/lmx --offline|--large
Use the test build produced by gui/check.sh, including its runtime libraries.
"""
from pathlib import Path
from subprocess import DEVNULL, Popen
import os
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tests'))
from machine_console import win_env


# The scenario describes keystrokes once, in the notation used by the PTY.
# Send physical modifier combinations through SDL_KEY_DOWN. Ordinary input
# goes through SDL_TEXT_INPUT so it can include more than one UTF-8 scalar.
_KEYS = {
    '\033[1;5H': 'Ctrl+Home', '\033[1;5F': 'Ctrl+End', '\x06': 'Ctrl+F', '\t': 'Tab',
    '\033n': 'Alt+N', '\x1a': 'Ctrl+Z', '\x19': 'Ctrl+Y', '\x15': 'Ctrl+U',
    '\033[A': 'Up', '\033[B': 'Down', '\033[C': 'Right', '\033[D': 'Left',
    '\033[H': 'Home', '\033[F': 'End', '\033[3~': 'Delete', '\x7f': 'Backspace',
    '\033[5~': 'PageUp', '\033[6~': 'PageDown', '\r': 'Return', '\033': 'Escape',
}
for number, code in enumerate(('OP', 'OQ', 'OR', 'OS', '[15~', '[17~', '[18~',
                               '[19~', '[20~', '[21~'), 1):
    _KEYS['\033' + code] = 'F' + str(number)


class Sdl:
    def __init__(self, exe, tmp, **env):
        self.tmp = Path(tmp).resolve()
        self.old = ''
        config = dict(env, LMX_SDL_EDITOR='1', SDL_VIDEO_DRIVER='dummy',
                      HOME=str(self.tmp), TMPDIR=str(self.tmp), PATH='/usr/bin:/bin',
                      LMX_LEFT='Left', LMX_RIGHT='Right', LC_ALL='C.UTF-8')
        if os.name == 'nt':
            config = win_env(self.tmp, config)
        self.app = Popen([exe], cwd=self.tmp, env=config, stdin=DEVNULL)

    def event(self, command):
        # A private working directory per window. Publish only complete events.
        pending = self.tmp / 'sdl.pending'
        ready = self.tmp / 'sdl.event'
        pending.write_bytes(command.encode('utf-8'))
        pending.replace(ready)
        deadline = time.monotonic() + 60
        while ready.exists():
            if self.app.poll() is not None or time.monotonic() > deadline:
                if not ready.exists():  # F10 can close the process before this poll.
                    break
                raise AssertionError(('SDL event not consumed', command, self.app.poll(), self.old))
            time.sleep(.01)

    def send(self, keys):
        while keys:
            if keys[0].isprintable():
                length = next((i for i, c in enumerate(keys) if not c.isprintable()), len(keys))
                self.event('text ' + keys[:length])
                keys = keys[length:]
                continue
            key = max((k for k in _KEYS if keys.startswith(k)), key=len, default=None)
            if not key:
                raise ValueError('unsupported SDL key ' + repr(keys))
            self.event(_KEYS[key])
            keys = keys[len(key):]

    def check_marker(self, row, column):
        self.event(f'mark {row} {column}')

    def check_image(self):
        self.event('image')

    def frame(self):
        self.event('frame')
        text = (self.tmp / 'sdl.frame').read_text(encoding='utf-8')
        return '\n'.join(row.rstrip() for row in text.splitlines())

    def read_output(self, timeout):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            frame = self.frame()
            if frame != self.old:
                self.old = frame
                return True
        return False

    def wait(self, text='', timeout=60, *, occurrences=1):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            self.old = self.frame()
            if self.old.count(text) >= occurrences:
                return self.old
            if 'R Retry' in self.old and 'reply' in self.old:
                break
        raise AssertionError((text, self.app.poll(), self.old))

    def close(self):
        try:
            # A failed assertion can leave a modal dialog open. Preserve the
            # original error and always reap the process before deleting its files.
            if sys.exc_info()[0] is None:
                if self.app.poll() is None:
                    self.event('F10')
                code = self.app.wait(timeout=10)
                assert code == 0, code
        finally:
            if self.app.poll() is None:
                self.app.kill()
                self.app.wait()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 4 or sys.argv[3] not in ('--large', '--offline'):
        raise SystemExit(__doc__)
    if sys.argv[3] == '--large':
        import live_large as scenario
    else:
        import live_offline as scenario
    scenario.check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), terminal=Sdl)
