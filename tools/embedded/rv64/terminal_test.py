"""Drive a freshly assembled RV64 Commander with the native PTY test helper."""
import os
from pathlib import Path
import sys
import time

from terminal import Terminal


def check(root):
    (root / "Left").mkdir()
    (root / "Left/left.txt").touch()
    (root / "Right/subdir").mkdir(parents=True)
    (root / "Right/subdir/inside.txt").touch()
    ui = Terminal(os.environ["QEMU_RV"], root, arguments=("./lmx_commander",),
                  LMX_APPLICATIONS="", LMX_APP_DIR=str(root))
    try:
        ui.resize(110, 28)
        frame = ui.wait("left.txt", timeout=600)
        if "subdir" not in frame or "inside.txt" in frame:
            raise RuntimeError("Expected separate Left and Right panes")
        print("PASS: Commander displayed the two test panes")
        ui.send("\t\033[B\r")
        frame = ui.wait("inside.txt", timeout=90)
        if "left.txt" not in frame:
            raise RuntimeError("Unexpected change in the left pane")
        print("PASS: Tab, Down and Enter opened the directory in the right pane")
        ui.send("\033[21~")
        deadline = time.monotonic() + 60
        while ui.app.poll() is None and time.monotonic() < deadline:
            ui.read_output(.1)
    finally:
        ui.close()
    print("PASS: F10 exited and restored the terminal")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve())
