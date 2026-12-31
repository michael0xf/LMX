"""Drive the real MIR application in a temporary profile via PTY or SDL."""

from pathlib import Path
import sys
import tempfile


def check(mode, exe):
    if mode == "terminal":
        from terminal import Terminal as UI
    else:
        from check_live import Sdl as UI
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "Left").mkdir()
        (root / "Left/left.txt").touch()
        (root / "Right/subdir").mkdir(parents=True)
        (root / "Right/subdir/inside.txt").touch()
        ui = UI(str(exe), root, LMX_APPLICATIONS="", LMX_APP_DIR=str(root))
        try:
            if mode == "terminal":
                ui.resize(110, 28)
            frame = ui.wait("left.txt", timeout=120)
            if "subdir" not in frame or "inside.txt" in frame:
                raise AssertionError(frame)
            ui.send("\t\033[B\r")
            frame = ui.wait("inside.txt", timeout=60)
            if "left.txt" not in frame:
                raise AssertionError(frame)
        finally:
            # Both drivers send F10 and check the exit code. The PTY driver
            # also verifies the exact termios settings from before startup.
            ui.close()
        print(f"PASS MIR {mode}: two panels, Tab, Down, Enter, F10")


if __name__ == "__main__":
    check(sys.argv[1], Path(sys.argv[2]).resolve())
