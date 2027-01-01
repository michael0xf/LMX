"""Drive the Node terminal inside a real pseudo-terminal, including raw mode."""
import fcntl
import os
import pathlib
import pty
import select
import struct
import subprocess
import sys
import tempfile
import termios
import time


def expect(text):
    until = time.monotonic() + 8
    data = b""
    while text not in data:
        if not select.select([master], [], [], max(0, until - time.monotonic()))[0]:
            raise AssertionError((text, data[-500:]))
        data += os.read(master, 65536)


with tempfile.TemporaryDirectory() as root:
    folder = pathlib.Path(root) / "test-dir"
    folder.mkdir()
    (folder / "hello.txt").write_text("Привет, WASI!", encoding="utf8")
    master, slave = pty.openpty()
    fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", 25, 100, 0, 0))
    attrs = termios.tcgetattr(slave)
    app = pathlib.Path(sys.argv[1]) / "commander.mjs"
    p = subprocess.Popen(["node", app, root], stdin=slave, stdout=slave, stderr=slave)
    try:
        expect(b"test-dir/")
        os.write(master, b"\r")
        expect(b"hello.txt")
        os.write(master, b"\x1b[B\x1bOR")
        expect("Привет, WASI!".encode())
        os.write(master, b"\x1b")
        expect(b"hello.txt")
        os.write(master, b"\x1bOS")
        expect(b"Edit hello.txt")
        os.write(master, "qqё".encode() + b"\x1bOQ")
        expect(b"Saved hello.txt")
        assert (folder / "hello.txt").read_text(encoding="utf8") == "qqёПривет, WASI!"
        os.write(master, b"q")
        expect(b"\x1b[?1049l")
        assert p.wait(timeout=5) == 0
        assert termios.tcgetattr(slave) == attrs
        print("TTY: navigation, UTF-8 preview, close and raw mode restoration passed")
    finally:
        if p.poll() is None:
            p.kill()
            p.wait()
        os.close(master)
        os.close(slave)
