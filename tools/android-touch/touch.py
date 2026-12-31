"""Capture real Android input on a disposable, named x86-64 emulator only."""
import os
import re
import struct
import subprocess
import sys
import time
from pathlib import Path

ADB = ["adb", "-s", "emulator-5582"]
COMMANDER = "com.mtk.lmx.commander"
CLEAR = "com.mtk.shell"


def adb(*args, binary=False):
    proc = subprocess.run([*ADB, *args], stdout=subprocess.PIPE, timeout=45, check=True)
    return proc.stdout if binary else proc.stdout.decode(errors="replace").strip()


def shell(*args):
    return adb("shell", *args)


def check_device():
    run = os.environ.get("GITHUB_RUN_ID", "")
    if not run.isdigit() or os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted":
        raise RuntimeError("Requires an isolated GitHub runner")
    if adb("emu", "avd", "name").splitlines()[0] != f"lmx_touch_{run}":
        raise RuntimeError("Unexpected AVD")
    if not any(shell("getprop", prop) == "1" for prop in ("ro.kernel.qemu", "ro.boot.qemu")):
        raise RuntimeError("Requires an emulator")
    for prop, value in (("ro.product.cpu.abi", "x86_64"), ("ro.build.version.sdk", "34")):
        if shell("getprop", prop) != value:
            raise RuntimeError(f"Unexpected {prop}")


def focus():
    return next((s.strip() for s in shell("dumpsys", "window").splitlines()
                 if "mCurrentFocus=Window{" in s), "")


def snapshot(folder, name, tap=None):
    # Issue the tap and screenshot on the device in one adb round trip.
    # The application displays the touch pulse for only 330 ms.
    cmd = "screencap -p"
    if tap is not None:
        x, y = tap
        cmd = f"input touchscreen tap {x} {y} && sleep 0.07 && {cmd}"
    frame = adb("exec-out", cmd, binary=True)
    if not frame.startswith(b"\x89PNG\r\n\x1a\n"):
        raise RuntimeError("Invalid screencap")
    (folder / f"{name}.png").write_bytes(frame)
    return struct.unpack_from(">II", frame, 16)


def screen():
    """Android's raw RGBA / RGBX screen, without the versioned header."""
    frame = adb("exec-out", "screencap", binary=True)
    w, h, fmt = struct.unpack_from("<III", frame)
    start = len(frame) - w * h * 4
    if fmt not in (1, 2) or start not in (12, 16) or min(w, h) < 100:
        raise RuntimeError(f"Unexpected raw Android screen {w}x{h}, format {fmt}")
    return w, h, frame[start:]


def keyboard_keys(w, h, pixels):
    """Find the two key centres in either keyboard layout from key_faces.h."""
    # The ordinary cyan keys have green 170. Allow for colour conversion.
    mask = pixels[1::4].translate(bytes(int(155 <= g <= 185) for g in range(256)))
    rows = [mask[y:y + w] for y in range(0, len(mask), w)]
    bands = {}
    for top, line in enumerate(rows):
        # At the very top of each disk there is one isolated pixel. Verify
        # bottom, left and right edges too, so text doesn't look like a key.
        tips = [m.start() + 1 for m in re.finditer(b"\0\1\0", line)]
        if len(tips) < 7:
            continue
        for r in range(6, min(w // 24 + 1, (h - top + 1) // 2)):
            mid = rows[top + r]
            bottom = rows[top + 2 * r]
            centres = [x for x in tips if r <= x < w - r
                       and bottom[x-1:x+2] == b"\0\1\0"
                       and mid[x-r:x-r+2] == mid[x+r-1:x+r+1] == b"\1\1"
                       and not mid[x-r-1:x-r].count(1) and not mid[x+r+1:x+r+2].count(1)]
            if len(centres) >= 7:
                bands.setdefault(r, []).append((top + r, centres))
    layouts = [lines for lines in bands.values() if len(lines) in (6, 7)]
    if len(layouts) != 1:
        return None
    lines = layouts[0]
    y, top = lines[0]
    # F keys are either in a side block or a separate row above the numbers.
    qy, letters = lines[-4]
    if len(letters) < 12 or abs(top[0] - letters[0]) > 1:
        return None
    return (top[1], y), (letters[1], qy)  # Esc, ⇄ ... and Tab, Q ...


def panel():
    """Sample RGB bytes inside the panes, excluding status and navigation bars."""
    w, h, frame = screen()
    return [frame[offset:offset + 3] for y in range(h // 6, h * 3 // 4, 3)
            for offset in range((y * w + w // 10) * 4,
                                (y * w + w * 9 // 10) * 4, 12)]


def launch(folder, package, activity):
    # Only satisfy the two startup runtime prompts on this empty emulator.
    for permission in ("CAMERA", "READ_CONTACTS"):
        shell("pm", "grant", package, f"android.permission.{permission}")
    shell("am", "start", "-W", "-n", f"{package}/.{activity}",
          "-a", "android.intent.action.MAIN", "-c", "android.intent.category.LAUNCHER")
    time.sleep(2)
    dismissed = False
    for _ in range(20):
        current = focus()
        if package + "/" in current:
            if "AppPermissionsActivity" in current and not dismissed:
                snapshot(folder, "00-startup-permissions")
                shell("input", "keyevent", "BACK")
                dismissed = True
            elif activity in current:
                return
        time.sleep(1)
    raise RuntimeError(f"Expected {activity} in foreground, saw {current}")


def exercise(folder, package, activity):
    folder.mkdir()
    launch(folder, package, activity)
    time.sleep(2)
    pid = shell("pidof", package)
    w, h = snapshot(folder, "01-start")
    steps = folder / "gestures.txt"

    def record(message):
        print(message, flush=True)
        with steps.open("a", encoding="utf-8") as log:
            print(message, file=log)

    def check_alive():
        current = focus()
        if not pid or shell("pidof", package) != pid or package + "/" not in current or activity not in current:
            raise RuntimeError(f"Expected the same foreground activity, saw {current}")

    record(f"{package} {w}x{h}")
    check_alive()
    if package == COMMANDER:
        for label, x in (("02-tap-right", 3 * w // 4), ("03-tap-left", w // 4)):
            record(f"{label} tap {x} {h // 3}")
            snapshot(folder, label + "-pulse", (x, h // 3))
            time.sleep(0.8)
            snapshot(folder, label)
            check_alive()
        before = panel()

    x, y1, y2 = w // 4, h * 2 // 3, h // 4
    record(f"04-swipe swipe {x} {y1} {x} {y2} 1500ms")
    shell("settings", "put", "system", "show_touches", "1")
    try:
        with subprocess.Popen([*ADB, "shell", "input", "touchscreen", "swipe",
                               str(x), str(y1), str(x), str(y2), "1500"]) as swipe:
            try:
                time.sleep(0.55)
                snapshot(folder, "04-swipe")
                if swipe.wait(timeout=10):
                    raise RuntimeError("Android rejected the swipe")
            finally:
                if swipe.poll() is None:
                    swipe.kill()
    finally:
        shell("settings", "put", "system", "show_touches", "0")
    time.sleep(1.2)
    snapshot(folder, "05-after")
    check_alive()
    if package == COMMANDER:
        after = panel()
        changed = sum(a != b for a, b in zip(before, after, strict=True))
        record(f"Changed panel samples after swipe: {changed}/{len(before)}")
        if changed < 30:
            raise RuntimeError("No visible panel response after the swipe")
        # Send hardware keys without focusing the command line. Capture the
        # first character and the manual keyboard separately for inspection.
        shell("input", "text", "abc")
        time.sleep(0.5)
        snapshot(folder, "06-prompt")
        shell("input", "keycombination", "KEYCODE_ALT_LEFT", "KEYCODE_K")
        time.sleep(0.6)
        snapshot(folder, "07-keyboard")
        check_alive()
        # Re-measure after every tap. Reconnecting changes pane size and can
        # move the function keys from the side block to their own row.
        for label, key in (("08-reconnect", 0), ("09-letter", 1), ("10-return", 0)):
            keys = keyboard_keys(*screen())
            if not keys:
                record(f"::warning::{label}: keyboard disks not recognized, stopping taps")
                snapshot(folder, label + "-unrecognized")
                break
            x, y = keys[key]
            record(f"{label} tap {x} {y}")
            snapshot(folder, label + "-pulse", (x, y))
            time.sleep(0.8)
            snapshot(folder, label)
            check_alive()


def main():
    private = Path(sys.argv[1])
    results = Path(os.environ["EVIDENCE"])
    check_device()
    shell("wm", "dismiss-keyguard")
    shell("wm", "size", "720x1280")
    shell("wm", "density", "320")
    shell("settings", "put", "secure", "immersive_mode_confirmations", "confirmed")
    shell("settings", "put", "system", "accelerometer_rotation", "0")
    for apk in ("commander.apk", "fixture.apk"):
        adb("install", "-t", str(private / apk))
    fixture = shell("am", "instrument", "-w", "lmx.touch/.Seed")
    if "rows=160" not in fixture or "INSTRUMENTATION_CODE: -1" not in fixture:
        raise RuntimeError(f"Failed to create synthetic files: {fixture}")
    try:
        exercise(results / "commander", COMMANDER, "LmxCommanderActivity")
    except Exception:
        snapshot(results, "failure")
        raise
    if os.environ.get("REFERENCE", "").lower() == "true":
        try:
            shell("am", "force-stop", COMMANDER)
            ref = Path(os.environ["RUNNER_TEMP"]) / "reference.apk"
            if not ref.is_file():
                raise RuntimeError("No ClearShell debug APK")
            adb("install", "-t", str(ref))
            exercise(results / "clearshell", CLEAR, "ClearShell")
        except Exception as exc:
            (results / "reference-error.txt").write_text(str(exc), encoding="utf-8")
            print("::warning::Optional ClearShell comparison unavailable")


if __name__ == "__main__":
    main()
