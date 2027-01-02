"""Capture real Android input on a disposable, named x86-64 emulator only."""
import os
import re
import struct
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

ADB = ["adb", "-s", "emulator-5582"]
COMMANDER = "com.mtk.lmx.commander"
COMPACT = "com.mtk.lmx.compact"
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


def keyboard_disks(w, h, pixels):
    """Find ⇄, Q and the bottom controls in either layout from key_faces.h."""
    # The ordinary cyan keys have green 170. Allow for colour conversion.
    mask = pixels[1::4].translate(bytes(int(155 <= g <= 185) for g in range(256)))
    rows = [mask[y:y + w] for y in range(0, len(mask), w)]
    # SDL scales the canvas to the Android surface. A 43-pixel-wide key
    # can be 50 pixels tall, with its single-pixel tip repeated on two rows.
    # Match both tips first and measure the horizontal radius independently.
    tips = []
    for y, line in enumerate(rows):
        xs = {m.start() + 1 for m in re.finditer(b"\0\1\0", line)}
        if len(xs) >= 3:
            tips.append((y, xs))
    bands = {}
    for i, (top, xs) in enumerate(tips):
        for bottom, ends in tips[i+1:]:
            height = bottom - top
            if height > w // 9:
                break
            common = xs & ends
            if height < 12 or len(common) < 3:
                continue
            y = (top + bottom + 1) // 2
            mid = rows[y]
            for r in range(max(6, height * 3 // 8), min(w // 24, height * 5 // 8) + 1):
                centres = [x for x in common if r <= x < w - r and mid[x-r] and mid[x+r]
                           and not mid[x-r-1:x-r].count(1) and not mid[x+r+1:x+r+2].count(1)]
                if len(centres) >= 3:
                    bands.setdefault(r, set()).update((y, x) for x in centres)
    # Alternate keys can have different centre heights. Two tips in the
    # same row are less than one radius apart vertically, whereas different
    # rows are separated by a full diameter. Keep each measured y for taps.
    layouts = []
    for r, scans in bands.items():
        groups = []
        for y, x in sorted(scans):
            if not groups or y - groups[-1][0] >= r:
                groups.append((y, {}))
            groups[-1][1].setdefault(x, y)
        lines = [sorted(group.items()) for _, group in groups if len(group) >= 7]
        if not 5 <= len(lines) <= 7:
            continue
        # Esc aligns with F1 in the seven-row layout, and sits half a
        # step left of 1 when the F keys form a side block. A cropped
        # final row must never turn the number row into the QWERTY row.
        inline = abs(lines[0][0][0] - lines[1][0][0]) <= 1
        expected = 7 if inline else 6
        if len(lines) == expected - 1:
            pitch = lines[1][0][1] - lines[0][0][1]
            if lines[-1][0][1] + pitch + r < h:
                continue
            lines.append([])  # Ctrl and Fn are off-screen. Do not tap them.
        if len(lines) == expected:
            layouts.append((r, lines))
    if len(layouts) != 1:
        return None
    return layouts[0]


def keyboard_keys(w, h, pixels, record=None):
    grid = keyboard_disks(w, h, pixels)
    if not grid:
        return None
    radius, lines = grid
    # F keys are either in a side block or a separate row above the numbers.
    top, letters, bottom = lines[0], lines[-4], lines[-1]
    if len(letters) < 12 or abs(top[0][0] - letters[0][0]) > 1:
        return None
    # Esc to ⇄ spans one key pitch in the wide layout, 1.5 otherwise.
    # Verify Tab, Q, the staggered number row and the two actual tap colours.
    pitch = (letters[7][0] - letters[0][0]) / 7
    if (pitch < 2 * radius or
            any(abs(x - letters[0][0] - i*pitch) > 1.5 for i, (x, _) in enumerate(letters[:8])) or
            abs(lines[-5][0][0] - letters[0][0] - pitch/2) > 1.5 or
            abs(top[1][0] - top[0][0] - (1.5 if len(lines) == 7 else 1)*pitch) > 1.5 or
            any(button_colour((w, h, pixels), (*key, radius)) != "cyan" for key in (top[1], letters[1]))):
        return None
    # A lit dead key near the end of the row can also be yellow.
    odd, even = letters[0][1], letters[1][1]
    if even < odd or any(abs(y - (odd, even)[i % 2]) > 1 for i, (_, y) in enumerate(letters[:8])):
        return None
    if record:
        axis = (even + odd) // 2
        record(f"Keyboard {w}x{h} diameter {2*radius+1}px, measured offsets "
               f"odd {odd-axis:+d}px even {even-axis:+d}px")
    # Ctrl starts the final row, halfway between Tab and Q horizontally.
    # A latched (yellow) modifier is deliberately absent from the cyan mask.
    controls = {}
    if len(bottom) == 9 and abs(2 * bottom[0][0] - letters[0][0] - letters[1][0]) <= 2:
        for name, slot in (("Ctrl", 0), ("Left", 2), ("Right", 3), ("Fn", 5)):
            controls[name] = (*bottom[slot], radius)
    return top[1], letters[1], controls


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


def turn_button(w, h, pixels):
    """Locate the group ↻, Klava, search down, half page, next page.
    Read the cyan, rounded button edges; the font and safe area can change."""
    green = pixels[1::4].translate(bytes(int(154 <= g <= 186) for g in range(256)))
    candidates = []
    for y in range(h-8):
        row = green[y*w:(y+1)*w]
        edges = [(m.start(), m.end()) for m in re.finditer(b"\1{6,}", row)]
        for i in range(4, len(edges)):
            group = edges[i-4:i+1]
            if any(b[0] - a[1] != 4 for a, b in zip(group, group[1:])):
                continue
            if any(not green[(y+3)*w+left-1] or not green[(y+3)*w+right]
                   for left, right in group):
                continue
            left, right = group[0]
            # Body edges continue for the entire height except rounded tips.
            bottom = y+3
            while bottom < h and green[bottom*w+left-1]:
                bottom += 1
            if bottom-y > 8:
                candidates.append((y, group[-1][1], (left+right)//2, (y+bottom)//2))
    if not candidates:
        raise RuntimeError(f"No manual rotation control on {w}x{h}")
    return max(candidates)[2:]


def check_rotation(folder, record, check_alive):
    for label, portrait in (("06-landscape", False), ("06-portrait", True)):
        x, y = turn_button(*screen())
        record(f"{label} tap ↻ at {x} {y}")
        shell("input", "touchscreen", "tap", str(x), str(y))
        for _ in range(20):
            time.sleep(0.4)
            w, h, _pixels = screen()
            if (h > w) == portrait and w != h:
                break
        else:
            raise RuntimeError(f"{label} failed, display stayed {w}x{h}")
        time.sleep(1)
        check_alive()
        w, h = snapshot(folder, label)
        if (h > w) != portrait or w == h:
            raise RuntimeError(f"{label} did not hold")
        record(f"{label} same process {w}x{h}")


def check_engineering(folder, record, check_alive):
    """Compare the ten digit keycaps before and after picking ƒx."""
    before = screen()
    grid = keyboard_disks(*before)
    if not grid:
        raise RuntimeError("Cannot locate the digit row before ƒx")
    radius, rows = grid
    # The current language key is highlighted, to the left of ƒx.
    # Count back from Del, Backspace, AltGr and the symbol selector.
    # F1–F3 can continue the row at the right of Del. Restrict the
    # search to the twelve ordinary columns and half a key at either end.
    band = rows[-5]
    if len(band) < 12:
        raise RuntimeError("Missing original digit keycaps")
    right = band[11][0] + band[1][0] - band[0][0]
    x, y = [key for key in rows[0] if key[0] < right][-5]
    numbers = band[:10]
    record(f"20-engineering tap ƒx at {x} {y}")
    shell("input", "touchscreen", "tap", str(x), str(y))
    time.sleep(0.9)
    check_alive()
    snapshot(folder, "20-engineering")
    after = screen()
    grid = keyboard_disks(*after)
    if not grid or grid[0] != radius or grid[1][-5][:10] != numbers:
        raise RuntimeError("The upper digit row moved in ƒx")
    if button_colour(after, (x, y, radius)) != "yellow":
        raise RuntimeError("ƒx did not activate")

    def face(frame, cx, cy):
        w, h, pixels = frame
        half = radius // 2
        return [pixels[(row*w+cx-half)*4:(row*w+cx+half+1)*4]
                for row in range(cy-half, cy+half+1)]

    if any(face(before, *pos) != face(after, *pos) for pos in numbers):
        raise RuntimeError("The digit labels changed in ƒx")
    record("20-engineering 1–0 stayed on the same keys")


def check_items(folder, record, check_alive):
    """Find the fixture colours in the first pane, independently of the font."""
    colors = [(56, 237, 134), (243, 40, 175), (255, 121, 25)]
    def near(rgb, color):
        return all(abs(a-b) <= 5 for a, b in zip(rgb, color))

    for _ in range(12):
        w, h, pixels = screen()
        boxes = [[], [], []]
        for y in range(h//6, h*2//5):
            for x in range(0, w//9):
                rgb = pixels[4*(w*y+x):4*(w*y+x)+3]
                for color, box in zip(colors, boxes):
                    if near(rgb, color):
                        box.append((x, y))
        if boxes[0] and boxes[1]:
            break
        time.sleep(0.3)
    snapshot(folder, "01-items")
    if min(map(len, boxes[:2])) < 100 or len(boxes[2]) > 8:
        raise RuntimeError(f"Incorrect centre crops: pixel counts {list(map(len, boxes))}")
    prev = 0
    for box in boxes[:2]:
        xs, ys = zip(*box)
        top, bottom = min(ys), max(ys)
        width, height = max(xs)-min(xs)+1, bottom-top+1
        if top <= prev or abs(width-height) > 2 or len(box) < width*height*0.92:
            raise RuntimeError("Expected two separate square previews in filename order")
        prev = bottom
        # On the same line, the small grey facts start after the cyan name.
        bands = [set(), set()]
        for y in range(top, bottom+1):
            for x in range(max(xs)+3, w*9//10):
                rgb = pixels[4*(w*y+x):4*(w*y+x)+3]
                if x < w//3 and near(rgb, (85, 255, 255)):
                    bands[0].add(y)
                if x > w//4 and near(rgb, (170, 170, 170)):
                    bands[1].add(y)
        if not bands[0] & bands[1] or len(bands[1]) >= len(bands[0]):
            raise RuntimeError(f"Name and small caption do not share a line: {bands}")
        record(f"Preview {width}x{height} at y={top}, name and details {list(map(len,bands))} px")
    # Touch the actual dots on the first file. Close the menu before testing other panes.
    y = sum((min(y for _, y in boxes[0]), max(y for _, y in boxes[0]))) // 2
    shell("input", "tap", str(w*15//16), str(y))
    time.sleep(0.5)
    snapshot(folder, "01-actions")
    check_alive()
    shell("input", "keyevent", "KEYCODE_ESCAPE")
    time.sleep(0.4)
    check_alive()


def check_navigation(folder, record, check_alive):
    """Inspect the real SDL cells on run.sh's 720x1280, 320 dpi portrait AVD."""
    def frame():
        w, h, pixels = screen()
        if (w, h) != (720, 1280):
            raise RuntimeError(f"Expected the portrait fixture, got {w}x{h}")
        return pixels

    def pixel(image, x, y):
        offset = (720*y+x)*4
        return image[offset:offset+3]

    def label(image, y, count, start=3):
        # Compare glyph shapes even as the selection changes black text on
        # cyan to white on blue, or a future visit becomes grey on blue.
        cells = []
        for column in range(start, start+count):
            x = 22*column
            background = pixel(image, x, y-18)[1]
            cells.append(bytes(abs(pixel(image, x+i, y+j)[1]-background) > 70
                               for j in range(-15, 15) for i in range(22)))
        return cells

    def folders(image):
        rows = []
        for y in range(700, 1040, 40):
            r, g, b = pixel(image, 44, y)
            if r > 220 and g > 145 and b < 135:
                rows.append(y)
        return rows

    def tap(name, x, y):
        record(f"{name} tap {x} {y}")
        snapshot(folder, name + "-pulse", (x, y))
        time.sleep(0.6)
        snapshot(folder, name)
        check_alive()
        return frame()

    def require(ok, message):
        if not ok:
            raise RuntimeError(message)

    initial = frame()
    rows = folders(initial)
    # AndroidRoots lists HOME, history, the emulator volume, Alarms, DCIM,
    # Documents and Download. No entry is a synthetic test root.
    require(len(rows) >= 5, f"Expected the Roots shortcuts below Applications: {rows}")
    first = rows[0]
    home = label(initial, first, 4)
    require(all(any(c) for c in home) and home[0] == label(initial, rows[1], 1)[0],
            "Missing home and history in the lower pane")
    dots = label(initial, 260, 2)
    require(dots[0] == dots[1] and 10 <= sum(dots[0]) <= 40, "Missing Apps parent row")
    record(f"Applications previews above Roots, home at y={first}")
    # Select a shortcut, then advance with a real D-pad until Download
    # scrolls into view. Verify the selected name against its full path.
    image = tap("01-roots", 120, rows[-1])
    for _ in range(5):
        for y in folders(image):
            if pixel(image, 400, y)[1] < 130:
                continue
            name = label(image, y, 9)
            if all(any(c) for c in name[:8]) and not any(name[8]) and name[1] == name[5] == home[1]:
                break
        else:
            shell("input", "keyevent", "KEYCODE_DPAD_DOWN")
            time.sleep(0.4)
            image = frame()
            continue
        break
    else:
        raise RuntimeError("Cannot select Download in Roots")
    download = name[:8]
    # The selected path is /storage/emulated/0/Download, inset by one cell.
    require(label(image, 1060, 8, 21) == download, "Download path not displayed")
    snapshot(folder, "01-download-selected")

    def opened(image):
        require(first in folders(image) and label(image, first, 2) == dots,
                "Download must show the parent entry on its first line")
        require(label(image, 260, 2) == dots, "The Applications pane changed")

    def returned(image):
        require(any(pixel(image, 400, row)[1] >= 130 and label(image, row, 8) == download
                    for row in folders(image)), "Expected Roots with Download still selected")

    image = tap("01-download", 120, y)
    opened(image)
    # Find the Download label in the actual history, then reuse its position
    # after '..'. A new caption that only shows the current folder must fail.
    title = label(image, 660, 28, 0)
    index = next((i for i in range(10, 21) if title[i:i+8] == download), None)
    require(index is not None, "Expected Roots and Download in the title")
    image = tap("01-dots", 87, first)
    returned(image)
    require(label(image, 660, 8, index) == download, "Forward history disappeared")
    x = index*22
    require(any(155 <= min(pixel(image, x+i, j)) <= 180
                for i in range(22) for j in range(646, 674)), "Forward visit did not dim")
    opened(tap("01-forward", x+66, 660))
    returned(tap("01-back", 110, 660))
    shell("input", "keyevent", "KEYCODE_MOVE_HOME")
    time.sleep(0.5)
    image = frame()
    require(label(image, first, 4) == home, "Home did not restore the first shortcut")
    image = tap("02-home", 100, first)
    require(first in folders(image) and label(image, first, 2) == dots, "Home did not open")
    title = label(image, 660, 28, 0)
    require(not any(title[i:i+8] == download for i in range(21)), "New visit kept Download")
    # Select a row in the seeded range without activating an app or folder.
    shell("input", "keyevent", "KEYCODE_PAGE_DOWN", "KEYCODE_PAGE_DOWN")
    time.sleep(0.5)
    snapshot(folder, "03-file")
    check_alive()
    record("Download → .. → Roots → Download → Roots → home passed in the second pane")


def check_exit(folder, record):
    # The application can finish before a second adb command reaches it.
    # onDraw also records the first actual frame on fast shutdown.
    shell("input", "keycombination", "KEYCODE_ALT_LEFT", "KEYCODE_K")
    time.sleep(0.8)
    snapshot(folder, "21-quit-button")
    w, h, pixels = screen()
    if (w, h) != (720, 1280) or keyboard_disks(w, h, pixels):
        raise RuntimeError("Expected portrait with the keyboard closed before Quit")
    record("21-exit tap Quit at 625 1260")
    shot = adb("exec-out", "input touchscreen tap 625 1260 && sleep 0.04 && screencap -p", binary=True)
    if shot.startswith(b"\x89PNG"):
        (folder / "21-exit.png").write_bytes(shot)
    for _ in range(25):
        current = focus()
        if current and COMMANDER + "/" not in current:
            break
        time.sleep(0.25)
    else:
        raise RuntimeError("Commander remained in front after Exit")
    if "Exit overlay: first frame" not in shell("logcat", "-d", "-s", "LMX:I"):
        raise RuntimeError("No Android exit frame drawn")
    record("Android exit overlay drawn, Commander left foreground")


def panel(image=None):
    """Sample RGB bytes inside the panes, excluding status and navigation bars."""
    w, h, frame = screen() if image is None else image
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
        check_items(folder, record, check_alive)
        check_navigation(folder, record, check_alive)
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
        check_rotation(folder, record, check_alive)
        shell("input", "keycombination", "KEYCODE_ALT_LEFT", "KEYCODE_K")
        time.sleep(0.6)
        snapshot(folder, "07-keyboard")
        check_alive()
        # Re-measure after every tap. Reconnecting changes pane size and can
        # move the function keys from the side block to their own row.
        for label, key in (("08-reconnect", 0), ("09-letter", 1), ("10-return", 0)):
            keys = keyboard_keys(*screen(), record=record)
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
            check_engineering(folder, record, check_alive)
        check_exit(folder, record)


def check_compact_cli(folder):
    cli = Path(os.environ["RUNNER_TEMP"]) / "compact-cli"
    if not cli.exists():  # Old manual runs only supplied the two APKs.
        return
    target = shell("mktemp", "-d", "/data/local/tmp/lmx-cli.XXXXXXXX")
    if not re.fullmatch(r"/data/local/tmp/lmx-cli\.[a-zA-Z0-9]{8}", target):
        raise RuntimeError("Unexpected CLI test directory")
    adb("push", str(cli / "liblmx.so"), str(cli / "lmx"), target + "/")
    shell("chmod", "755", target + "/lmx")
    prefix = f'cd {target} && export LMX_APP_DIR="$PWD" LD_LIBRARY_PATH="$PWD" && ./lmx '
    result = shell(prefix + "check")
    if "OK: embedded graph, signed list" not in result or "target android-x86_64." not in result:
        raise RuntimeError(f"Compact CLI check failed: {result}")
    about = shell(prefix + "about")
    catalogue = shell(prefix + "install list")
    if "MIT License" not in about or "target android-x86_64" not in catalogue:
        raise RuntimeError("Compact CLI did not print the license and catalogue")
    (folder / "terminal.txt").write_text(result + "\n" + about + "\n" + catalogue + "\n")


def check_compact(folder):
    """Compact runs its offline graph and signed catalogue check on launch."""
    folder.mkdir()
    shell("am", "start", "-W", "-n", f"{COMPACT}/.LmxCompactActivity",
          "-a", "android.intent.action.MAIN", "-c", "android.intent.category.LAUNCHER")
    dump = "/data/local/tmp/lmx-compact.xml"
    deadline = time.monotonic() + 40
    buttons = set()
    output = ""
    while time.monotonic() < deadline:
        time.sleep(0.5)
        current = focus()
        if COMPACT + "/" not in current or "LmxCompactActivity" not in current:
            continue
        try:
            shell("uiautomator", "dump", dump)
            tree = ET.fromstring(shell("cat", dump))
        except (subprocess.CalledProcessError, ET.ParseError):
            # The first layout can be replaced while UI Automator is reading it.
            continue
        buttons = set()
        output = ""
        for node in tree.iter("node"):
            if node.get("package") != COMPACT:
                continue
            text = " ".join(node.get("text", "").split())
            if node.get("class") == "android.widget.Button" and node.get("enabled") == "true":
                buttons.add(text.casefold())
            if re.search(r"OK: embedded graph, signed list \d+ \(\d+ records\), target android-x86_64\.", text):
                output = text
        if output and {"check", "about", "install list"} <= buttons:
            snapshot(folder, "01-check")
            (folder / "check.txt").write_text(output + "\n", encoding="utf-8")
            print(f"Compact: {output}", flush=True)
            shell("input", "keyevent", "BACK")
            return
    raise RuntimeError(f"Compact did not finish its startup check with all three buttons: {buttons}")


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
        adb("install", "-t", str(private / "compact.apk"))
        check_compact(results / "compact")
        check_compact_cli(results / "compact")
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
