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
    # Give the package a fresh desktop profile and the private display only,
    # matching the isolated PTY and SDL fixtures. Do not inherit CI options.
    env = dict(PATH="/usr/bin:/bin", HOME=str(root), TMPDIR=str(root), LC_ALL="C.UTF-8",
               LMX_LEFT="Left", LMX_RIGHT="Right", LMX_APP_DIR=str(root), LMX_APPLICATIONS="",
               DISPLAY=os.environ["DISPLAY"], SDL_VIDEO_DRIVER="x11", SDL_LOGGING="*=debug",
               SDL_FRAMEBUFFER_ACCELERATION="0", XMODIFIERS="@im=none")
    if os.getenv("XAUTHORITY"):
        env["XAUTHORITY"] = os.environ["XAUTHORITY"]
    launch = [str(exe)]
    if sysroot:
        # An empty font directory exercises the face built into libncfont.
        (root / "fonts").mkdir()
        conf = root / "fonts.conf"
        conf.write_text(f"<fontconfig><dir>{root}/fonts</dir>"
                        f"<cachedir>{root}</cachedir></fontconfig>\n")
        # Prove that the window also starts with no sound server present.
        env.update(FONTCONFIG_FILE=str(conf), LMX_LEFT="/Left", LMX_RIGHT="/Right",
                   PULSE_SERVER=f"unix:{root}/no-pulse-server")
        # Invoke exactly the loader and arguments used by the static launcher.
        # A second RV64 execve would require host binfmt registration.
        launch = [os.environ["QEMU_RV"], "-s", "67108864", "-L", str(sysroot),
                  str(exe.with_name("ld-musl-riscv64.so.1")), "--library-path",
                  str(exe.parent), str(exe.with_name("lmx-gui"))]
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
        # Query the window manager's client list directly. SDL uses UTF-8
        # _NET_WM_NAME and Openbox reparents the client below a frame window.
        # Openbox reports its name before publishing the first client list.
        # The list may still be absent while SDL is starting under QEMU.
        clients = subprocess.run(["wmctrl", "-lp"], text=True, timeout=10,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if clients.returncode:
            if "Cannot get client list properties" in clients.stderr:
                return None
            clients.check_returncode()
        for line in clients.stdout.splitlines():
            fields = line.split(None, 4)
            if len(fields) == 5 and ("LMX Commander" in fields[4] or fields[2] == str(app.pid)):
                print("SDL client:", line)
                return fields[0]

    try:
        print("Waiting for the packaged Commander to map its window")
        wid = wait(window, "visible SDL window", 180 if sysroot else 60)
        xdo("windowactivate", "--sync", wid)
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
        subprocess.run(["xwininfo", "-root", "-tree"], timeout=10)
        subprocess.run(["wmctrl", "-lp"], timeout=10)
        if app.poll() is None:
            subprocess.run(["ps", "-p", str(app.pid), "-o", "pid,state,etime,time,wchan,comm"])
            print("Window libraries:", sorted({line.split("/")[-1].strip()
                  for line in Path(f"/proc/{app.pid}/maps").read_text().splitlines()
                  if "/libSDL" in line or "/libX" in line or "/libxcb" in line}))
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
        # Use a desktop window manager for normal X11 mapping and focus events.
        wm = subprocess.Popen(["openbox", "--sm-disable"], env=dict(os.environ, HOME=temp))
        try:
            for _ in range(50):
                if subprocess.run(["wmctrl", "-m"], stdout=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL, timeout=5).returncode == 0:
                    break
                time.sleep(.1)
            else:
                raise RuntimeError("Window manager did not start")
            check(Path(temp), exe, rv_prefix)
        finally:
            wm.terminate()
            wm.wait(timeout=10)
