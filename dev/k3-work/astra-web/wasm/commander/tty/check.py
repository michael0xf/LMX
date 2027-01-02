"""Compile the native terminal port into a WASI guest, then drive a real PTY."""
import fcntl
import os
from pathlib import Path
import pty
import select
import signal
import struct
import subprocess
import tempfile
import termios
import time


HERE = Path(__file__).resolve().parent
NATIVE = HERE.parents[5] / "docs/com.mtk.map/lmx_commander/native"


def run(guest, case):
    master, slave = pty.openpty()
    old = termios.tcgetattr(slave)

    def resize(rows, cols):
        fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", rows, cols, 0, 0))

    def expect(marker):
        deadline = time.monotonic() + 8
        while marker not in data:
            if not select.select([master], [], [], max(0, deadline - time.monotonic()))[0]:
                raise AssertionError((case, marker, bytes(data[-512:])))
            data.extend(os.read(master, 65536))

    data = bytearray()
    resize(24, 96)
    process = subprocess.Popen(["node", "--no-warnings", HERE / "check.mjs", guest, case],
                               env=dict(os.environ, TERM="xterm-256color"),
                               stdin=slave, stdout=slave, stderr=slave)
    try:
        expect(b"READY")
        assert "Привет".encode() in data and b"\x1b[4;12H" in data
        if case == "io":
            flags = termios.tcgetattr(slave)[3]
            assert not flags & (termios.ECHO | termios.ICANON | termios.ISIG)
            os.write(master, b"\x1b[A\x03\x1a\t\x7f\r\x1b[<0;7;9M\x1b[200~" +
                     "Привет".encode() + b"\x1b[201~")
            expect(b"BYTES")
            resize(39, 127)
            process.send_signal(signal.SIGWINCH)
            expect(b"RESIZED")
            remaining = memoryview(bytes(range(256)) * 512)
            os.set_blocking(master, False)
            while remaining:
                if not select.select([], [master], [], 5)[1]:
                    raise AssertionError("guest stopped reading paste")
                remaining = remaining[os.write(master, remaining):]
            expect(b"PASTED")
        elif case == "stop":
            process.send_signal(signal.SIGTERM)
        expect(b"\x1b[?1049l")
        code = process.wait(timeout=5)
        assert code == (1 if case == "trap" else 0), (code, bytes(data[-512:]))
        assert old == termios.tcgetattr(slave), case
        print("TTY guest passed", case, flush=True)
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()
        os.close(master)
        os.close(slave)


with tempfile.TemporaryDirectory() as tmp:
    guest = Path(tmp) / "tty.wasm"
    # The port includes the product's embedded menus, unused by this test.
    (Path(tmp) / "assets.h").touch()
    subprocess.run([os.environ.get("ZIG", "zig"), "cc", "-target", "wasm32-wasi", "-O1",
                    "-D_GNU_SOURCE", "-D_WASI_EMULATED_SIGNAL", "-I", HERE,
                    "-I", tmp, "-I", NATIVE, HERE / "check.c", "-lwasi-emulated-signal",
                    "-o", guest], check=True)
    for case in ("io", "stop", "trap"):
        run(guest, case)
