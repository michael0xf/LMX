"""Test the unmodified signed APK pair in a disposable GitHub AVD."""
import os
import time
from pathlib import Path

from touch import (COMMANDER, adb, check_compact, check_device, focus, keyboard_keys,
                   launch, panel, screen, shell, snapshot)


def panel_changed(before, after):
    return sum(a != b for a, b in zip(panel(before), panel(after), strict=True)) >= 30


def prompt_ink(image):
    # On the portrait AVD the white command text sits below the turquoise
    # menu. Exclude the yellow cursor and the grey shortcut hint on the right.
    w, h, pixels = image
    return sum(min(pixels[i:i + 3]) > 210 for y in range(h // 16, h // 9)
               for i in range(4*y*w, 4*(y*w + w // 3), 4))


def commander(folder):
    folder.mkdir()
    activity = "LmxCommanderActivity"
    launch(folder, COMMANDER, activity)
    time.sleep(2)
    pid = shell("pidof", COMMANDER)

    def capture(name):
        time.sleep(1)
        snapshot(folder, name)
        if not pid or shell("pidof", COMMANDER) != pid or activity not in focus():
            raise RuntimeError(f"Commander lost foreground or restarted at {name}")
        return screen()

    initial = capture("01-start")
    shell("input", "keyevent", "KEYCODE_TAB")
    switched = capture("02-tab")
    if not panel_changed(initial, switched):
        raise RuntimeError("Tab did not visibly switch panels")
    shell("input", "text", "abc")
    if prompt_ink(capture("03-prompt")) <= prompt_ink(switched):
        raise RuntimeError("No visible command text after abc")
    shell("input", "keycombination", "KEYCODE_ALT_LEFT", "KEYCODE_K")
    before = capture("04-keyboard")
    for label, index in (("05-swap", 0), ("06-letter", 1), ("07-return", 0)):
        keys = keyboard_keys(*before, record=print)
        if not keys:
            raise RuntimeError(f"Cannot locate keyboard to tap {label} on {before[0]}x{before[1]}")
        x, y = keys[index]
        print(f"{label} tap {x} {y}", flush=True)
        shell("input", "touchscreen", "tap", str(x), str(y))
        after = capture(label)
        if index == 0 and not panel_changed(before, after):
            raise RuntimeError(f"No visible change from {label}")
        if index == 1 and prompt_ink(after) <= prompt_ink(before):
            raise RuntimeError("Q did not add visible command text")
        before = after
    if not keyboard_keys(*before):
        raise RuntimeError("Keyboard missing after swap back")


def main():
    check_device()
    folder = Path(os.environ["EVIDENCE"])
    apks = Path(os.environ["RUNNER_TEMP"]) / "apks"
    shell("wm", "dismiss-keyguard")
    shell("wm", "size", "720x1280")
    shell("wm", "density", "320")
    shell("settings", "put", "secure", "immersive_mode_confirmations", "confirmed")
    shell("settings", "put", "system", "accelerometer_rotation", "0")
    errors = []
    for package, case in (("LMX", commander), ("LMX-Compact", check_compact)):
        try:
            adb("install", str(apks / (package + ".apk")))
            case(folder / package)
        except Exception as exc:
            snapshot(folder, package + "-failure")
            errors.append(exc)
            print(f"{package}: {exc}", flush=True)
    if errors:
        raise ExceptionGroup("Signed APK check failed", errors)


if __name__ == "__main__":
    main()
