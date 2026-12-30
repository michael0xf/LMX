# TEMPORARY — временный POSIX-порт двух режимов терминала для локальной проверки.
"""Fixed fixtures only. Commands and paths from documents never become argv."""
import errno
import fcntl
import os
import struct
import subprocess
import termios
from engine import Engine
from document import DRAFT, FUNCTION_KEYS, canonical_key

KEYS = 'ENTER TAB BACKSPACE ESC UP DOWN LEFT RIGHT INS DELETE HOME END PGUP PGDN'.split()
CODES = {name: i for i, name in enumerate(KEYS, 1)}
CODES.update({key: 256 + i for i, key in enumerate(FUNCTION_KEYS, 1)})
PLAIN = {'date': ['/bin/date'], 'uname': ['/bin/uname'], 'wc': ['/usr/bin/wc', '-l']}
INTERACTIVE = {'cat': ['/bin/cat', '-n'],
               'less': ['/usr/bin/less', str(DRAFT.parent / 'http/address.lm2')]}


def stop(process):
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=.5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


class Transcript:
    """0.1.2. One asynchronous job writes the transcript. No VT interpretation."""
    def __init__(self, parent, console):
        self.file = parent.file.with_name('console.log')
        self.console = console
        self.job = None
        self.pending = b''
        parent.resources.append(self)

    def record(self, text):
        with self.file.open('ab') as f:
            f.write((text + '\n').encode())
        self.console.log.append(text)

    def start(self, name, cwd):
        self.job = subprocess.Popen(PLAIN[name], cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, env={'LANG': 'C.UTF-8'})
        os.set_blocking(self.job.stdout.fileno(), False)

    def send(self, text):
        if text is None:
            self.job.stdin.close()
        elif not self.job.stdin.closed:
            self.job.stdin.write((text + '\n').encode())
            self.job.stdin.flush()

    def pump(self):
        if not self.job:
            return
        block = self.job.stdout.read(8192)
        if block:
            self.pending += block
            while b'\n' in self.pending:
                line, self.pending = self.pending.split(b'\n', 1)
                self.record(line.rstrip(b'\r').decode(errors='replace'))
        if block == b'' and self.job.poll() is not None:
            if self.pending:
                self.record(self.pending.decode(errors='replace'))
                self.pending = b''
            self.record(f'[exit {self.job.returncode}]')
            self.close()

    def close(self):
        if self.job:
            stop(self.job)
            self.job.stdin.close()
            self.job.stdout.close()
            self.job = None


def own_terminal():
    # Single-threaded harness, after dup2 of the slave.
    os.setsid()
    fcntl.ioctl(0, termios.TIOCSCTTY, 0)


class Hosted:
    """0.1.1. One PTY and one L2/libvterm screen per application."""
    def __init__(self, parent, ident, name, cwd):
        self.ident, self.name = ident, name
        self.size, self.job, self.queue = None, None, bytearray()
        self.vt = Engine(parent.root)
        self.master, slave = os.openpty()
        try:
            os.set_blocking(self.master, False)
            self.fit(24, 80)
            self.job = subprocess.Popen(INTERACTIVE[name], cwd=cwd, stdin=slave, stdout=slave,
                                        stderr=slave, preexec_fn=own_terminal,
                                        env={'HOME': self.vt.private.name, 'TERM': 'xterm-256color',
                                             'LANG': 'C.UTF-8', 'LESSSECURE': '1', 'LESSHISTFILE': '-'})
        except Exception:
            self.close()
            raise
        finally:
            os.close(slave)
        parent.resources.append(self)

    def fit(self, rows, cols):
        size = min(rows, 100), min(cols, 300)
        if size != self.size:
            if self.vt.run(26, *size) != (1,):
                raise ValueError('Не удалось открыть терминал')
            fcntl.ioctl(self.master, termios.TIOCSWINSZ, struct.pack('HHHH', *size, 0, 0))
            self.size = size

    def flush(self):
        if self.queue and self.job.poll() is None:
            try:
                del self.queue[:os.write(self.master, self.queue)]
            except BlockingIOError:
                pass

    def transfer(self, code, ch=0, mods=0):
        self.vt.exchange(f'27 {code} {ch} {mods} {self.vt.file}')
        self.queue.extend(self.vt.file.read_bytes())
        self.flush()

    def send(self, key):
        key = canonical_key(key)
        if key in CODES:
            self.transfer(CODES[key])
        elif len(key) == 1 and key.isprintable():
            self.transfer(0, ord(key))
        elif key.startswith('CTRL+') and len(key) == 6 and key[5].isascii():
            self.transfer(0, ord(key[5].lower()), 4)

    def pump(self):
        self.flush()
        for _ in range(8):
            try:
                block = os.read(self.master, 8192)
            except BlockingIOError:
                break
            except OSError as exc:
                if exc.errno != errno.EIO:
                    raise
                break
            if not block:
                break
            self.vt.file.write_bytes(block)
            self.transfer(-1)
        return self.job.poll() is None

    def display(self, rows, cols):
        from manager import cells
        self.fit(rows, cols)
        height, y, x = map(int, self.vt.exchange('28'))
        lines = [self.vt.process.stdout.readline().rstrip('\n') for _ in range(height)]
        lines[y] += ' ' * max(0, x - sum(map(cells, lines[y])))
        return lines, y, y, x

    def close(self):
        if self.vt:
            if self.job:
                stop(self.job)
            os.close(self.master)
            self.vt.__exit__(None, None, None)
            self.vt = None
