"""Exercise the distributed binary on a private Xvfb display with real key events."""
import os
from pathlib import Path
import subprocess
import sys
import time
from tempfile import TemporaryDirectory


def check(root, exe, sysroot):
    # QEMU maps open("/") to its prefix. Commander opens each ancestor
    # relative to that descriptor, so both panes must live under the prefix.
    tree = sysroot or root
    (tree / "Left").mkdir()
    (tree / "Left/left.txt").touch()
    target = tree / "Right/subdir"
    target.mkdir(parents=True)
    (target / "inside.txt").touch()
    env = dict(os.environ, HOME=str(root), LMX_APP_DIR=str(root),
               LMX_LEFT="Left", LMX_RIGHT="Right", LMX_APPLICATIONS="",
               SDL_VIDEO_DRIVER="x11")
    launch = [str(exe)]
    if sysroot:
        (root / "fonts").mkdir()
        (root / "fonts/mono.ttf").symlink_to("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
        conf = root / "fonts.conf"
        conf.write_text(f"<fontconfig><dir>{root}/fonts</dir>"
                        f"<cachedir>{root}</cachedir></fontconfig>\n")
        env.update(FONTCONFIG_FILE=str(conf), LMX_LEFT="/Left", LMX_RIGHT="/Right")
        launch = [os.environ["QEMU_RV"], "-s", "67108864", "-L", str(sysroot),
                  "-E", f"LD_LIBRARY_PATH={sysroot}/lib", str(exe)]
    app = subprocess.Popen(launch, cwd=root, env=env, stdin=subprocess.DEVNULL)

    def wait(probe, what, timeout=90):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if app.poll() is not None:
                raise RuntimeError(f"Commander exited ({app.returncode}) before {what}")
            result = probe()
            if result:
                return result
            time.sleep(.3)
        raise TimeoutError(what)

    def xdo(*args, check=True):
        return subprocess.run(["xdotool", *args], text=True, stdout=subprocess.PIPE,
                              timeout=10, check=check).stdout.strip()

    def window():
        # On bare Xvfb, SDL can set _NET_WM_NAME before the legacy WM_NAME
        # that xdotool search uses. Inspect mapped top-level windows directly.
        ids = xdo("search", "--onlyvisible", "--maxdepth", "1", "--name", ".*", check=False)
        for wid in ids.split():
            name = xdo("getwindowname", wid, check=False)
            if "LMX Commander" in name:
                return wid
            # Only our application runs on this private 1280 x 900 display.
            # The root and SDL helper windows must never receive test input.
            geometry = xdo("getwindowgeometry", "--shell", wid, check=False)
            bounds = dict(line.split("=", 1) for line in geometry.splitlines() if "=" in line)
            if 640 <= int(bounds.get("WIDTH", 0)) < 1280 and int(bounds.get("HEIGHT", 0)) >= 400:
                print(f"SDL client {wid}, title {name!r}, geometry {bounds}")
                return wid

    try:
        print("Waiting for the packaged Commander to map its window")
        wid = wait(window, "visible SDL window", 300 if sysroot else 90)
        # No window manager runs on Xvfb. Do not wait indefinitely on --sync.
        xdo("windowfocus", wid)
        print(f"PASS: SDL window {wid} mapped on X11")
        time.sleep(2)
        for key in ("Tab", "Down", "Return", "F7", *"lmxcheck", "Return", "y"):
            xdo("key", key)
            time.sleep(.25)
        wait((target / "lmxcheck").is_dir, "F7 in the selected right subdirectory", 30)
        print("PASS: Tab, Down, Enter, F7 and text input in the right pane")
        xdo("key", "F10")
        if app.wait(timeout=45):
            raise RuntimeError(f"F10 failed ({app.returncode})")
        print("PASS: F10 exited normally")
    except Exception:
        print("Visible X11 windows:", xdo("search", "--onlyvisible", "--name", ".*", check=False))
        print("Panel contents:", list((tree / "Right").rglob("*")))
        raise
    finally:
        if app.poll() is None:
            app.kill()
            app.wait()


if __name__ == "__main__":
    exe = Path(sys.argv[1]).resolve(strict=True)
    rv_prefix = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) == 3 else None
    with TemporaryDirectory() as temp:
        check(Path(temp), exe, rv_prefix)
