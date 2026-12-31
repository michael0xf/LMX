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
    """Find ⇄, Q and the bottom controls in either layout from key_faces.h."""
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
    layouts = [(r, lines) for r, lines in bands.items() if len(lines) in (6, 7)]
    if len(layouts) != 1:
        return None
    radius, lines = layouts[0]
    y, top = lines[0]
    # F keys are either in a side block or a separate row above the numbers.
    qy, letters = lines[-4]
    if len(letters) < 12 or abs(top[0] - letters[0]) > 1:
        return None
    # Ctrl starts the final row, halfway between Tab and Q horizontally.
    # A latched (yellow) modifier is deliberately absent from the cyan mask.
    cy, bottom = lines[-1]
    controls = {}
    if len(bottom) == 9 and abs(2 * bottom[0] - letters[0] - letters[1]) <= 2:
        for name, slot in (("Ctrl", 0), ("Left", 2), ("Right", 3), ("Fn", 5)):
            controls[name] = (bottom[slot], cy, radius)
    return (top[1], y), (letters[1], qy), controls


def button_colour(frame, button):
    """Sample the disk inside the edge and outside the black key glyph."""
    w, h, pixels = frame
    x, y, r = button
    if not (r <= x < w - r and r <= y < h - r):
        return "unknown"
    cyan = yellow = total = 0
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if 55 * r * r <= 100 * (dx * dx + dy * dy) <= 86 * r * r:
                at = 4 * ((y + dy) * w + x + dx)
                red, green, blue = pixels[at:at + 3]
                cyan += red < 30 and 145 < green < 195 and 145 < blue < 195
                yellow += red > 225 and green > 225 and blue < 120
                total += 1
    if cyan * 2 > total:
        return "cyan"
    if yellow * 2 > total:
        return "yellow"
    return "unknown"


def arrow_labels(frame, controls):
    """Black glyph masks, insensitive to a few levels of RGB conversion."""
    w, _, pixels = frame
    labels = []
    for name in ("Left", "Right"):
        x, y, r = controls[name]
        labels.append(bytes(pixels[4 * (j * w + i) + 1] < 85
                            for j in range(y - r, y + r + 1)
                            for i in range(x - r, x + r + 1)))
    return labels


def hold_and_modifiers(folder, record, check_alive):
    keys = keyboard_keys(*screen())
    if not keys or not keys[2]:
        record("::warning::Cannot identify Q and Ctrl after reconnect, skipping hold")
        return
    x, y = map(str, keys[1])
    record(f"11-repeat hold Q at {x} {y} for 800ms")
    shell("input", "touchscreen", "swipe", x, y, x, y, "800")
    released = time.monotonic()
    for label, delay in (("11-repeat-250ms", 0.25), ("12-repeat-900ms", 0.90)):
        time.sleep(max(0, released + delay - time.monotonic()))
        snapshot(folder, label)
    check_alive()
    frame = screen()
    controls = keys[2]
    if keyboard_keys(*frame) != keys or any(
            button_colour(frame, controls[k]) != "cyan" for k in ("Ctrl", "Fn")):
        record("::warning::Keyboard moved or a modifier is not idle, skipping taps")
        return
    plain = arrow_labels(frame, controls)
    # Navigation only. One-shot modifiers would clear on the first arrow.
    # Fn changes Left/Right to Home/End on the emulator's US layout.
    for label, key, expected in (
            ("13-ctrl-on", "Ctrl", "Ctrl"), ("14-ctrl-still-on", "Left", "Ctrl"),
            ("15-ctrl-off", "Ctrl", None), ("16-fn-on", "Fn", "Fn"),
            ("17-fn-home", "Left", "Fn"), ("18-fn-end", "Right", "Fn"),
            ("19-fn-off", "Fn", None)):
        x, y, _ = controls[key]
        record(f"{label} tap {key} {x} {y}")
        shell("input", "touchscreen", "tap", str(x), str(y))
        time.sleep(1.0 if label == "14-ctrl-still-on" else 0.55)
        snapshot(folder, label)
        check_alive()
        frame = screen()
        visible = keyboard_keys(*frame)
        if not visible or visible[:2] != keys[:2]:
            record(f"::warning::{label}: keyboard moved, stopping taps")
            return
        for modifier in ("Ctrl", "Fn"):
            colour = button_colour(frame, controls[modifier])
            record(f"{label} {modifier} disk {colour}")
            want = "yellow" if expected == modifier else "cyan"
            if colour != want:
                record(f"::warning::{label}: expected {want} {modifier}")
                return
        if expected == "Fn" or label == "19-fn-off":
            changed = [a != b for a, b in zip(plain, arrow_labels(frame, controls))]
            if changed != [expected == "Fn"] * 2:
                record(f"::warning::{label}: unexpected arrow label changes {changed}")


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
        # The two panels are stacked on this portrait display. Enter home
        # from Roots and select a seeded file. A tap one third down the
        # screen would launch a shortcut in the Applications panel.
        for label, x, y in (("02-home", w // 4, h * 49 // 80),
                            ("03-file", w // 4, h * 59 // 80)):
            record(f"{label} tap {x} {y}")
            snapshot(folder, label + "-pulse", (x, y))
            time.sleep(0.8)
            snapshot(folder, label)
            check_alive()
        before = panel()

    x, y1, y2 = w // 4, h * 2 // 3, h // 4
    if package == COMMANDER:
        y1, y2 = h * 4 // 5, h * 5 // 8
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
        else:
            hold_and_modifiers(folder, record, check_alive)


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
