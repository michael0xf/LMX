"""Dedicated Win32 consoles for the Commander and pairing integration tests.

Each worker owns its own NEW_CONSOLE. Its Python pipes are only the test
control channel. The application uses the actual console handles.
"""
import json
import os
from pathlib import Path
from queue import Empty, Queue
import subprocess as sp
import sys
from threading import Thread
import time


class Console:
    def __init__(self, args, cwd=None, env=None, width=160, height=40, *, launcher=False):
        if os.name != 'nt':
            raise OSError('A native Windows Python interpreter is required')
        self.args = [os.fsdecode(value) for value in args]
        self.replies = Queue()
        start = sp.STARTUPINFO()
        start.dwFlags |= sp.STARTF_USESHOWWINDOW
        start.wShowWindow = sp.SW_HIDE
        # python.exe of a venv only starts the base interpreter: two processes would share the console.
        python = getattr(sys, '_base_executable', None) or sys.executable
        self.worker = sp.Popen([python, '-IB', str(Path(__file__).resolve()), '--console'],
                               creationflags=sp.CREATE_NEW_CONSOLE, startupinfo=start,
                               stdin=sp.PIPE, stdout=sp.PIPE, stderr=sp.DEVNULL)
        self.reader = Thread(target=self._reader, daemon=True)
        self.reader.start()
        if env is not None:
            env = {os.fsdecode(name): os.fsdecode(value) for name, value in env.items()}
        try:
            self.width, self.height = self._call('start', self.args,
                os.fsdecode(cwd) if cwd else None, env, width, height, launcher)
        except BaseException:
            self.close()
            raise

    def _reader(self):
        try:
            for line in self.worker.stdout:
                self.replies.put(json.loads(line))
        finally:
            self.replies.put(('Windows console worker stopped', None))

    def _call(self, *request):
        self.worker.stdin.write(json.dumps(request).encode('ascii') + b'\n')
        self.worker.stdin.flush()
        try:
            error, value = self.replies.get(timeout=20)
        except Empty as exc:
            raise TimeoutError('Windows console worker stalled') from exc
        if error:
            raise RuntimeError(error)
        return value

    def screen(self):
        rows = self._call('screen')
        self.width, self.height = len(rows[0]), len(rows)
        return rows

    def resize(self, width, height):
        self.width, self.height = self._call('resize', width, height)
        return self.width, self.height

    def keys(self, records):
        self._call('keys', list(records))

    def poll(self):
        return self._call('poll')

    def wait(self, timeout=15):
        end = time.monotonic() + timeout
        while True:
            code = self.poll()
            if code is not None:
                return code
            if time.monotonic() >= end:
                raise sp.TimeoutExpired(self.args, timeout)
            time.sleep(0.02)

    def close(self):
        if self.worker.stdin.closed:
            return
        try:
            self.worker.stdin.close()  # EOF stops the child in the worker's finally block.
        except OSError:
            pass
        try:
            self.worker.wait(timeout=8)
        except sp.TimeoutExpired:
            self.worker.kill()
            self.worker.wait(timeout=5)
        self.reader.join(timeout=1)
        self.worker.stdout.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


def worker():
    import ctypes as c
    from ctypes.wintypes import BOOL, DWORD, HANDLE, SHORT, WORD
    import msvcrt
    import traceback

    class Coord(c.Structure):
        _fields_ = [('x', SHORT), ('y', SHORT)]

    class Rect(c.Structure):
        _fields_ = [(k, SHORT) for k in ('left', 'top', 'right', 'bottom')]

    class Info(c.Structure):
        _fields_ = [('size', Coord), ('cursor', Coord), ('attrs', WORD),
                    ('view', Rect), ('maximum', Coord)]

    # INPUT_RECORD with the KEY_EVENT_RECORD member of its union.
    class Event(c.Structure):
        _fields_ = [('event', WORD), ('down', BOOL), ('repeat', WORD), ('key', WORD),
                    ('scan', WORD), ('char', WORD), ('flags', DWORD)]

    kernel = c.WinDLL('kernel32', use_last_error=True)

    def function(name, result, *types):
        fn = getattr(kernel, name)
        fn.argtypes, fn.restype = types, result
        return fn

    def checked(result):
        if not result:
            raise c.WinError(c.get_last_error())

    ref = c.POINTER
    members = function('GetConsoleProcessList', DWORD, ref(DWORD), DWORD)
    create = function('CreateFileW', HANDLE, c.c_wchar_p, DWORD, DWORD, HANDLE, DWORD, DWORD, HANDLE)
    close = function('CloseHandle', BOOL, HANDLE)
    info = function('GetConsoleScreenBufferInfo', BOOL, HANDLE, ref(Info))
    window = function('SetConsoleWindowInfo', BOOL, HANDLE, BOOL, ref(Rect))
    buffer = function('SetConsoleScreenBufferSize', BOOL, HANDLE, Coord)
    read = function('ReadConsoleOutputW', BOOL, HANDLE, ref(DWORD), Coord, Coord, ref(Rect))
    write = function('WriteConsoleInputW', BOOL, HANDLE, ref(Event), DWORD, ref(DWORD))

    def device(name):
        handle = create(name, 0xc0000000, 3, None, 3, 0, None)  # read/write, OPEN_EXISTING
        checked(handle and handle != HANDLE(-1).value)
        return handle

    def dimensions(handle):
        state = Info()
        checked(info(handle, c.byref(state)))
        return state

    def resize(width, height):
        output = device('CONOUT$')
        try:
            state = dimensions(output)
            buffer(output, Coord(max(width, state.size.x), max(height, state.size.y)))
            state = dimensions(output)
            w, h = min(width, state.maximum.x), min(height, state.maximum.y)
            # A host can clamp its window to the available display area.
            if w > 0 and h > 0 and window(output, True, c.byref(Rect(0, 0, w-1, h-1))):
                buffer(output, Coord(w, h))
            r = dimensions(output).view
            return r.right-r.left+1, r.bottom-r.top+1
        finally:
            close(output)

    def screen():
        # Reopen the active buffer on each capture, including alternate screens.
        output = device('CONOUT$')
        try:
            frame = dimensions(output).view
            w, h = frame.right-frame.left+1, frame.bottom-frame.top+1
            region = Rect(frame.left, frame.top, frame.right, frame.bottom)
            cells = (DWORD * (w*h))()
            checked(read(output, cells, Coord(w, h), Coord(), c.byref(region)))
            # CHAR_INFO stores a UTF-16 code unit followed by the attributes.
            raw = bytes(cells)
            chars = bytearray(2*w*h)
            chars[0::2], chars[1::2] = raw[0::4], raw[1::4]
            return [chars[i:i+2*w].decode('utf-16le', 'replace').replace('\0', ' ')
                    for i in range(0, len(chars), 2*w)]
        finally:
            close(output)

    def keys(records):
        if not records:
            return
        events = (Event * (len(records)*2))()
        for i, (vk, mods, char) in enumerate(records):
            for up in (0, 1):
                events[2*i+up] = Event(1, 1-up, 1, vk, 0, char, mods)
        n = DWORD()
        checked(write(input_handle, events, len(events), c.byref(n)))
        if n.value != len(events):
            raise OSError('Partial console input')

    process = None

    def answer(error=None, value=None):
        sys.stdout.buffer.write(json.dumps([error, value]).encode('ascii') + b'\n')
        sys.stdout.buffer.flush()

    try:
        pids = (DWORD * 2)()
        if members(pids, 2) != 1 or pids[0] != os.getpid() or c.sizeof(Event) != 20:
            raise RuntimeError('Private console required')
        input_handle = device('CONIN$')
        for line in sys.stdin.buffer:
            op, *values = json.loads(line)
            if op == 'start' and process is None:
                args, cwd, env, width, height, launcher = values
                size = resize(width, height)
                # open_osfhandle transfers ownership. Popen duplicates these
                # descriptors for the child, never the worker's control pipes.
                rd = msvcrt.open_osfhandle(device('CONIN$'), os.O_RDONLY | os.O_BINARY)
                wr = msvcrt.open_osfhandle(device('CONOUT$'), os.O_WRONLY | os.O_BINARY)
                try:
                    process = sp.Popen(args, cwd=cwd, env=env, stdin=rd, stdout=wr, stderr=wr)
                finally:
                    os.close(rd)
                    os.close(wr)
                answer(value=size)
            else:
                actions = {'keys': keys, 'resize': resize, 'screen': screen, 'poll': process.poll}
                answer(value=actions[op](*values))
    except Exception:
        answer(error=traceback.format_exc())
    finally:
        if process is not None:
            try:
                if launcher and process.poll() is None:
                    # mix.exe waits for its child. Stopping only the launcher
                    # would leave the temporary owner listening after the test.
                    kill = Path(os.environ['SystemRoot']) / 'System32' / 'taskkill.exe'
                    sp.run([kill, '/PID', str(process.pid), '/T', '/F'], timeout=5,
                           stdin=sp.DEVNULL, stdout=sp.DEVNULL, stderr=sp.DEVNULL)
            finally:
                if process.poll() is None:
                    process.kill()
                process.wait(timeout=5)


if __name__ == '__main__':
    if os.name != 'nt' or sys.argv[1:] != ['--console'] or sys.stdin.isatty() or sys.stdout.isatty():
        raise SystemExit('Import Console from win_console in the Windows test harness.')
    worker()
