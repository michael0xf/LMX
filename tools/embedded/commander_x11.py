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

    def window():
        return subprocess.run(["xdotool", "search", "--onlyvisible", "--name",
                               "^LMX Commander$"], text=True, stdout=subprocess.PIPE,
                              check=False).stdout.strip()

    try:
        wid = wait(window, "visible SDL window", 600)
        subprocess.run(["xdotool", "windowfocus", "--sync", wid], check=True)
        print("PASS: SDL window mapped on X11", flush=True)
        # Do not depend on a particular font size or the coordinates of a row.
        time.sleep(2)
        for key in ("Tab", "Down", "Return", "F7", *"lmxcheck", "Return", "y"):
            subprocess.run(["xdotool", "key", key], check=True)
            time.sleep(.25)
        wait((target / "lmxcheck").is_dir, "F7 in the selected right subdirectory")
        print("PASS: Tab, Down, Enter, F7 and text input in the right pane", flush=True)
        subprocess.run(["xdotool", "key", "F10"], check=True)
        if app.wait(timeout=90):
            raise RuntimeError(f"F10 failed ({app.returncode})")
        print("PASS: F10 exited normally")
    finally:
        if app.poll() is None:
            app.kill()
            app.wait()


if __name__ == "__main__":
    exe = Path(sys.argv[1]).resolve(strict=True)
    rv_prefix = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) == 3 else None
    with TemporaryDirectory() as temp:
        check(Path(temp), exe, rv_prefix)
