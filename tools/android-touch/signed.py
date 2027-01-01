"""Test the unmodified signed APK pair in a disposable GitHub AVD."""
import os
import time
from pathlib import Path

from touch import (COMMANDER, adb, check_compact, check_device, focus, keyboard_keys,
                   launch, panel, screen, shell, snapshot)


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
        return panel()

    initial = capture("01-start")
    shell("input", "keyevent", "KEYCODE_TAB")
    switched = capture("02-tab")
    if sum(a != b for a, b in zip(initial, switched, strict=True)) < 30:
        raise RuntimeError("Tab did not visibly switch panels")
    shell("input", "text", "abc")
    capture("03-prompt")
    shell("input", "keycombination", "KEYCODE_ALT_LEFT", "KEYCODE_K")
    before = capture("04-keyboard")
    for label, index in (("05-swap", 0), ("06-letter", 1), ("07-return", 0)):
        keys = keyboard_keys(*screen(), record=print)
        if not keys:
            raise RuntimeError(f"Cannot locate keyboard to tap {label}")
        x, y = keys[index]
        print(f"{label} tap {x} {y}", flush=True)
        shell("input", "touchscreen", "tap", str(x), str(y))
        after = capture(label)
        if index == 0 and sum(a != b for a, b in zip(before, after, strict=True)) < 30:
            raise RuntimeError(f"No visible change from {label}")
        before = after
    if not keyboard_keys(*screen()):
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
