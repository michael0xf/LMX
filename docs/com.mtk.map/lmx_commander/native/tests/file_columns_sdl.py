"""Exercise file columns through the real SDL event queue and rendered frame."""
from pathlib import Path
import re
import struct
import sys
from tempfile import TemporaryDirectory

from font_sdl import capture
from keyboard_sdl import press
from navigation_sdl import Sdl, buttons, click, grid_resizer, tap
from orientation_sdl import touch, viewport


def frames(ui, density, focused=None):
    # Read actual screen pixels, with no dependency on an image library.
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = struct.unpack_from('<I', bmp, 10)
    w, h, _, bits = struct.unpack_from('<iiHH', bmp, 18)
    assert bits in (24, 32) and h != 0
    stride = (w * bits + 31) // 32 * 4
    rows = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
    cw, ch = w // len(rows[0]), abs(h) // len(rows)

    def pixel(x, y):
        offset = start + (h-1-y if h > 0 else y)*stride + x*(bits//8)
        return int.from_bytes(bmp[offset:offset+3], 'little')

    # The first frame already uses the highlighted shortcuts. This also
    # catches stale plain text when nothing else has changed on the bar.
    assert any(pixel(x, y) == 0xffff55 for y in range((len(rows)-1)*ch, len(rows)*ch)
               for x in range(10*cw)), 'F1 shortcut missing on the bottom bar'

    for side, edge in ((0, 0x55ffff), (1, 0x00aaaa)):
        y, positions = buttons(ui, side)
        x = (positions[0] - 1) * cw
        v = (y - 1) * ch
        assert [pixel(x+i, v) for i in range(3*density)] == (
            [edge]*density + [0x010180]*density + [edge]*density)

        # A focused action keeps the original two-row outline and glyph
        # position. Sample away from the caption on both halves.
        if focused is not None:
            for index in (0, 1, 2, 5, 6):
                left = positions[index] * cw
                expected = 0xffff55 if side == 0 and index == focused else 0x010180
                right = left + (positions[1] - positions[0]) * cw
                for x in (left + 5, right - 6):
                    assert pixel(x, v + 1) == 0x00aaaa
                    assert pixel(x, v + 5) == expected
                    assert pixel(x, v + 2*ch - 6) == expected
                    assert pixel(x, v + 2*ch - 2) == 0x00aaaa


def header_focus(ui, density):
    # Expand, keyboard, previous page, half-page up.
    for _ in range(4):
        ui.event('Ctrl+Tab')
    frames(ui, density, 1)
    ui.event('Ctrl+Shift+Tab')
    frames(ui, density, 0)
    # Last action, next page. A click in either half must still work
    # while it has keyboard focus.
    for _ in range(7):
        ui.event('Ctrl+Tab')
    frames(ui, density, 6)
    click(ui, 0, 'next', upper=density == 2)
    assert 'L000.txt' not in ui.frame()
    ui.event('Home')
    ui.wait('L000.txt', 5)
    ui.event('Escape')


def selected(ui, name, size='17 B'):
    # Animated filenames are drawn as a pixel overlay, outside sdl.frame.
    # Match all glyphs of the highlighted item against that pane's footer.
    ui.wait(name, 5)
    cw, ch, rows, mask = capture(ui)
    row = next(i for i, line in enumerate(rows) if name in line)
    col = rows[row].index(name)
    glyphs = mask(col*cw, row*ch + ch//2, len(name)*cw, ch, b'\0\0\0')
    middle = len(rows[0]) // 2
    start = middle if col >= middle else 0
    end = start + middle - 1
    footer = next(i-1 for i, line in enumerate(rows) if 'bytes in' in line[start:end])
    detail = rows[footer][start:end].strip()
    if size:
        assert size in detail, (name, detail)
    # Skip the square icon, upper border and right-aligned file details.
    border = ch // 20
    caption = mask((start+3)*cw, footer*ch+border,
                   (end-start-len(detail)-4)*cw, ch-border, b'\xff\xff\x55')
    assert caption == glyphs, (name, detail, rows[footer])


def opposite(ui, prefix):
    # Both columns contain actual names. The matching footer and the
    # opened contents identify which item was selected, not just its row.
    frame = ui.frame()
    pattern = prefix + r'\d{3}\.txt'
    pairs = []
    rows = frame.splitlines()
    # Two rows per item, including "..". Names in both columns
    # start on the same line, after the mark, picture and number.
    for y, line in enumerate(rows):
        for second in re.finditer(pattern, line):
            sep = line.rfind('│', 0, second.start())
            if sep < 0 or second.start() != sep + 10 or '…' not in line[second.end():]:
                continue
            first = re.search(pattern, line[:sep])
            if first:
                pairs.append((y, line, first, second))
    assert len(pairs) >= 4, frame
    assert all(b[0] - a[0] == 2 for a, b in zip(pairs, pairs[1:])), frame
    y, line, first, second = next(pair for pair in pairs[2:] if frame.count(pair[3].group()) == 1)
    sep = line.index('│', first.end(), second.start())
    x = second.start() + 2
    # Both halves of the number toggle this item even when the other
    # pane had focus. The actions square must not change the mark.
    number = second.start() - 4
    assert line[number:second.start()].strip().isdigit(), line
    ui.event(f'tap {number} {y}')
    marked = ui.wait('1 selected', 5)
    assert marked.splitlines()[y][sep + 1] == '*', marked
    ui.event(f'tap {number + 3} {y + 1}')
    unmarked = ui.wait('bytes in 80 files', 5, occurrences=2)
    assert unmarked.splitlines()[y][sep + 1] != '*' and '1 selected' not in unmarked, unmarked
    more = line.index('…', second.end())
    ui.event(f'tap {more + 3} {y + 1}')
    actions = ui.wait('Копировать имя', 5)
    # The top half of this pane need not fit the whole action list.
    # Check both ends and require that the last item scrolls into view.
    ui.event('End')
    actions += '\n' + ui.wait('Создать папку', 5)
    assert all(label in actions for label in ('Открыть в системе', 'Текстовый редактор',
               'Вставить путь', 'В закладки', 'Контрольные суммы', 'Байты файла')), actions
    assert any('│' in row and 'Копировать имя' in row for row in actions.splitlines()), actions
    ui.event('Escape')
    ui.event(f'righttap {x} {y}')
    ui.wait('Копировать имя', 5)
    tap(ui, 'Копировать имя')
    ui.event('clipboard')
    copied = (ui.tmp / 'sdl.clipboard').read_text()
    assert copied == second.group(), (copied, second.group(), ui.frame())
    selected(ui, second.group())
    ui.event('Shift+Fα')
    ui.wait('Копировать имя', 5)
    ui.event('Escape')
    selected(ui, second.group())
    ui.event(f'tap {x} {y}')
    ui.wait('contents ' + second.group(), 5)
    ui.event('Escape')
    selected(ui, second.group())
    ui.event('Left')
    selected(ui, first.group())
    ui.event('Right')
    selected(ui, second.group())
    ui.event(f'tap {sep} {y}')
    selected(ui, second.group())
    ui.event(f'tap {x} {y}')
    ui.wait('contents ' + second.group(), 5)
    ui.event('Escape')
    selected(ui, second.group())


def divider(ui, density, resize):
    # Measure the distance between the two rendered navigation bars.
    # Turning the window to portrait must leave the bars side by side.
    def check(cut):
        y, first = buttons(ui, 0)
        bottom, second = buttons(ui, 1)
        actual = (second[0] - first[0], bottom - y)
        assert actual == (cut, 0), (actual, cut, ui.frame())
        frame = ui.frame()
        assert 'L000.txt' in frame and 'R000.txt' in frame, frame

    resize(110, 38)
    check(55)
    ui.event('Ctrl+Left')
    check(54)
    ui.event('Ctrl+Right')
    check(55)
    # One Ctrl activation on the on-screen keyboard must move the same
    # divider in both directions, just like the physical shortcuts above.
    ui.event('Alt+K')
    press(ui, 'Ctrl', '←')
    check(54)
    press(ui, '→', 'Ctrl')
    check(55)
    ui.event('Alt+K')
    # A pending command takes precedence over resizing.
    ui.send('echo two words')
    ui.event('Ctrl+Left')
    check(55)
    ui.event('Escape')
    for cut in (66, 44):
        ui.event(f'divider {cut}')
        check(cut)
        frames(ui, density)
    # Drag without releasing. Escape cancels the live movement.
    ui.event('divider hold 55')
    check(55)
    ui.event('Escape')
    ui.event('divider release 55')
    check(44)
    # Visiting full-screen mode leaves the split intact.
    tap(ui, '[+]')
    assert 'R000.txt' not in ui.wait('[−]', 5)
    tap(ui, '[−]')
    check(44)
    # A new grid width scales the 40/60 division. Narrowing the physical
    # window and extending it vertically leaves that same division intact.
    ui.event('columns 120')
    resize(120, 39)
    check(48)
    resize(94, 55)
    check(48)
    ui.event('Ctrl+Down')
    check(48)
    ui.event('Ctrl+Up')
    check(48)
    ui.event('Ctrl+Right')
    check(49)
    ui.event('Ctrl+Left')
    check(48)
    # The keyboard still adjusts the outer divider on the horizontal
    # axis, independently of its own internal split.
    ui.event('Alt+K')
    check(48)
    press(ui, 'Ctrl', '→')
    check(49)
    press(ui, '←', 'Ctrl')
    check(48)
    ui.event('Alt+K')
    for cut in (72, 48):
        ui.event(f'divider {cut}')
        check(cut)
        frames(ui, density)
    ui.event('divider reset')
    check(60)
    ui.event('divider 72')
    ui.event('columns 110')
    resize(110, 38)
    check(66)
    ui.event('divider reset')
    check(55)
    # Back-tab past the command line and ten function keys to the grip.
    for _ in range(12):
        ui.event('Ctrl+Shift+Tab')
    ui.event('Right')
    check(56)
    ui.event('Return')
    check(55)
    ui.event('Escape')
    ui.event('Tab')
    ui.event('columns 102')
    resize(102, 36)


def exercise(exe, density):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for directory in ('Left', 'Right'):
            pane = root / directory
            pane.mkdir()
            for i in range(80):
                name = f'{directory[0]}{i:03d}.txt'
                (pane / name).write_bytes(('contents ' + name).encode())
        ui = Sdl(str(exe), root, LMX_SDL_HIDPI=str(density - 1))
        try:
            # The default 80-character canvas has one list per pane.
            frame = ui.wait('1 360 bytes in 80 files', 8, occurrences=2)
            assert frame.count('Name') == 2, frame
            y, first = buttons(ui, 0)
            y2, second = buttons(ui, 1)
            assert y == y2 and second[0] - first[0] == 40, frame
            default = viewport(ui)
            assert default.canvas_width == 80 * default.cw, default
            frames(ui, density)

            # Request two file columns in each pane without changing
            # the physical window or the current selections.
            ui.event('columns 110')
            frame = ui.wait('1 360 bytes in 80 files', 8, occurrences=2)
            assert frame.count('Name') == 4, frame
            wide = viewport(ui)
            assert wide.canvas_width == 110 * wide.cw, wide
            assert (wide.width, wide.height) == (default.width, default.height), (wide, default)
            frames(ui, density)
            header_focus(ui, density)
            resize = grid_resizer(ui, density)
            divider(ui, density, resize)
            opposite(ui, 'R')
            opposite(ui, 'L')
            ui.event('Home')
            click(ui, 0, 'next', upper=True)
            assert 'L000.txt' not in ui.frame()
            click(ui, 0, 'prev')
            ui.wait('L000.txt', 5)
            # Below 40 cells per pane the unmeasured display uses one column.
            ui.event('columns 64')
            resize(64, 29)
            frame = ui.frame()
            assert frame.count('Name') == 2, frame
            assert frame.count('↑🔍') == frame.count('🔎↓') == frame.count('all') == 2, frame
            click(ui, 0, 'find', upper=True)
            ui.send('L071\r')
            # The narrow footer can abbreviate the name. The match
            # itself has to be displayed in the list and in the field.
            ui.wait('L071.txt', 5)
            assert ui.frame().count('L071') >= 2
            ui.event('columns 102')
            resize(102, 36)
            assert ui.frame().count('Name') == 4
            opposite(ui, 'R')
            ui.event('portrait')
            # The fixed 540-point portrait window can reach the 1.9× canvas
            # limit before 102 columns (e.g. 93 with 22-pixel HiDPI cells).
            view = viewport(ui)
            cols = min(102, view.width * 19 // (10 * view.cw))
            assert view.height > view.width and view.canvas_width == cols * view.cw, view
            if cols < 102:
                narrow = ui.wait('bytes in 80 files', 5, occurrences=2)
                y, first = buttons(ui, 0)
                y2, second = buttons(ui, 1)
                assert y == y2 and second[0] - first[0] == cols // 2, narrow
                # 54 visible cells admit all 102 columns at either density.
                resize(54, 43)
            assert ui.wait('Panel', 5).count('Name') == 4, ui.frame()
            y, first = buttons(ui, 0)
            y2, second = buttons(ui, 1)
            assert y == y2 and second[0] - first[0] == 51, ui.frame()
            # Expose the right pane before exercising its second column.
            # Horizontal scrolling must preserve both directory listings.
            before = ui.frame()
            view = viewport(ui)
            assert view.height > view.width and view.bar > 0 and view.canvas_width == 102 * view.cw, view
            touch(ui, view.width - 2, view.height - view.bar // 2)
            view = viewport(ui)
            assert view.offset == view.canvas_width - view.width > 0, view
            assert ui.frame() == before
            opposite(ui, 'R')
        finally:
            ui.close()
    print(f'PASS SDL {density}x side-by-side file panes, columns, clicks, paging, divider drag and double click')


if __name__ == '__main__':
    for scale in (1, 2):
        exercise(Path(sys.argv[1]).resolve(), scale)
