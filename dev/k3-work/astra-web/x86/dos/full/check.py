#!/usr/bin/env python3
"""Boot the ordinary text EXE, observe VGA memory, and drive real BIOS keys."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import time

here = Path(__file__).resolve().parent


def control(args, *, read_screen=None, observed=None):
    args[args.index("-monitor") + 1] = "stdio"
    guest = subprocess.Popen([os.environ["REAL_QEMU"], *args], stdin=subprocess.PIPE,
                             stdout=subprocess.DEVNULL, text=True)
    def command(text):
        guest.stdin.write(text + "\n")
        guest.stdin.flush()

    def keys(*events):
        for event in events:
            command("sendkey " + event + " 40")
            time.sleep(.3)

    def screen():
        frame = Path("vga.bin")
        frame.unlink(missing_ok=True)
        command("pmemsave 0xb8000 4000 vga.bin")
        for _ in range(100):
            if frame.exists() and frame.stat().st_size == 4000:
                data = frame.read_bytes()[::2].decode("cp866")
                return "\n".join(data[i:i+80] for i in range(0, 2000, 80))
            time.sleep(.02)
        raise RuntimeError("QEMU did not save the text screen")

    def expect(*parts, timeout=12):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            text = read_screen(command) if read_screen else screen()
            if all(part in text for part in parts):
                if observed:
                    observed(text)
                return text
            time.sleep(.5)
        raise RuntimeError(f"Expected {parts!r}\n{text}")

    def launch(name, timeout=12):
        # App shortcuts can be added or renamed without changing the test.
        lines = expect(name, "C:/", "Ctrl+Tab", timeout=timeout).split("\n")
        start = next(i for i,line in enumerate(lines) if line.startswith("/.."))
        target = next(i for i,line in enumerate(lines) if line.lstrip().startswith(name))
        keys("home", *(["down"] * (target - start)), "ret")

    try:
        launch("calc.lnk", timeout=500)
        expect("Calculator.lmx")
        keys("2", "spc", "shift-equal", "spc", "3", "ret")
        expect("2 + 3", "5.00")
        keys("esc", "esc")
        launch("database.lnk")
        expect("SQLite Demo")
        keys("ret")
        expect("Books", "Sales", "Stock")
        keys("ret")
        expect("Евгений Онегин", "Дон Кихот")
        keys("esc", "esc")
        expect("calc.lnk")
        keys("f10")
        if guest.wait(timeout=30):
            raise RuntimeError("guest exited with an error")
        disk = "disk.img@@32256"
        for name in ("::DATA/DEMO.DB", "::DATA/STATE.LMX"):
            subprocess.run(["mdir", "-i", disk, name], stdout=subprocess.DEVNULL, check=True)
    finally:
        if guest.poll() is None:
            guest.kill()
            guest.wait()


def check(out):
    env = os.environ.copy()
    # Exercise the actual package with no DPMI program on the test floppy.
    env["DOS_STANDALONE"] = "1"
    env["REAL_QEMU"] = env.get("QEMU_I386", "qemu-system-i386")
    env.setdefault("MEM", "256")
    env.setdefault("TIMEOUT", "600")
    with tempfile.TemporaryDirectory() as temp:
        runner = Path(temp) / "monitor"
        runner.write_text('#!/bin/sh\nexec python3 "$UI_CHECK" --monitor "$@"\n')
        runner.chmod(0o700)
        env["UI_CHECK"] = str(Path(__file__).resolve())
        env["QEMU_I386"] = str(runner)
        files = [out / "terminal" / ("LMX." + x) for x in ("EXE", "LMX", "DB")]
        for f in files[1:]:
            if f.read_bytes() != (out / "graphics" / f.name).read_bytes():
                raise ValueError(f"Device builds disagree on {f.name}")
        subprocess.run(["sh", here.parent / "threads/boot.sh", "lmx", *files], env=env, check=True)
    print("FreeDOS Commander, Calculator, SQLite, CP866, state and exit OK")


if __name__ == "__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--monitor":
        control(sys.argv[2:])
    elif len(sys.argv)==2:
        check(Path(sys.argv[1]).resolve())
    else:
        sys.exit("usage: python3 check.py BUILD_OUTPUT")
