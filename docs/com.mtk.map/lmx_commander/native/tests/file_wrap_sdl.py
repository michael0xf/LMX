"""Check two-line file items in the logical and rendered SDL frames."""
import os
from pathlib import Path
import re
from struct import pack, unpack_from
import sys
from tempfile import TemporaryDirectory
from time import monotonic
from unicodedata import combining, east_asian_width
from zlib import compress, crc32

from file_columns_sdl import selected
from orientation_sdl import viewport
from navigation_sdl import Sdl, grid_resizer, tap


DIRECTORY = '00-Каталог-資料保存用-длинное-название-папки-с-кириллицей'
NAME = '01-Длинное-русское-имя-файла-с-переносом-на-следующую-строку.txt'
CONTENTS = 'wrapped file contents'


def cells(text):
    # A double-width CJK character has only one entry in sdl.frame.
    return sum(2 if east_asian_width(c) in 'WF' else 1 for c in text if not combining(c))


def bitmap(ui):
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, bits = unpack_from('<iiHH', bmp, 18)
    assert bits in (24, 32)
    stride = (width * bits + 31) // 32 * 4
    rows = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
    cw, ch = width // len(rows[0]), abs(height) // len(rows)

    def pixel(px, py):
        offset = start + (height - 1 - py if height > 0 else py) * stride
        pos = offset + px * (bits // 8)
        return bmp[pos:pos + 3][::-1]

    return cw, ch, pixel


def alignment(ui, x, dots, short, long, files):
    cw, ch, pixel = bitmap(ui)

    def ink(left, row, right):
        # Test the actual pixels. The logical frame records a label only
        # at the upper left of its box, without alignment or small text.
        x0, y0 = left * cw, row * ch
        background = pixel(x0, y0)
        return {(i, j) for j in range(2 * ch) for i in range((right - left) * cw)
                if pixel(x0 + i, y0 + j) != background}

    def bounds(points):
        assert points, 'empty label'
        xs, ys = zip(*points)
        return min(xs), min(ys), max(xs) + 1, max(ys) + 1

    for left in (x - 4, dots):
        points = ink(left, short, left + 4)
        x0, y0, x1, y1 = bounds(points)
        assert abs(x0 + x1 - 4 * cw) <= cw, (left, x0, x1)
        assert abs(y0 + y1 - 2 * ch) <= ch // 2, (left, y0, y1)
        if left == dots:
            columns = {px for px, _ in points}
            assert sum(px - 1 not in columns for px in columns) == 3, columns
    # The first digit has the same size whether the name takes one line
    # or two. Only the one-line name moves to the vertical centre.
    _, t, _, b = bounds(ink(x, short, x + 1))
    assert abs(t + b - 2 * ch) <= ch // 2, (t, b)
    _, top, _, bottom = bounds([(i, j) for i, j in ink(x, long, x + 1) if j < ch])
    assert top < t and bottom - top == b - t, (top, bottom, t, b)

    # Three files in a single frame. First only the size changes,
    # then only the date. Read left to right and keep both at bottom right.
    details = [ink(x + 6, row, dots) for row in files]
    left, top, right, bottom = bounds(details[0])
    assert (dots - x - 6) * cw - right <= cw, (left, right)
    assert 2 * ch - bottom <= ch // 3 and top >= ch, (top, bottom)
    assert 0 < bottom - top < b - t, (bottom - top, b - t)
    size = bounds(details[0] ^ details[1])
    stamp = bounds(details[1] ^ details[2])
    assert size[2] < stamp[0], (size, stamp)


def previews(exe):
    # Use the same wide and tall fixtures as tools/android-touch/Seed.java.
    orange = bytes.fromhex('ff7919')
    green, pink = bytes.fromhex('38ed86'), bytes.fromhex('f328af')

    def png(path, width, height, colour):
        def chunk(tag, body):
            return pack('>I', len(body)) + tag + body + pack('>I', crc32(tag + body))

        left, top = (width - 64) // 2, (height - 64) // 2
        border = b'\0' + orange * width
        middle = b'\0' + orange * left + colour * 64 + orange * left
        data = border * top + middle * 64 + border * top
        header = pack('>2I5B', width, height, 8, 2, 0, 0, 0)
        path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header)
                         + chunk(b'IDAT', compress(data)) + chunk(b'IEND', b''))

    def check(ui, colours):
        rows = ui.wait('!1.png', 5).splitlines()
        positions = []
        for name in ('!0.png', '!1.png'):
            y = next(i for i, row in enumerate(rows) if name in row)
            positions.append((rows[y].index(name) - 8, y))
        # Decode happens off the display thread. Wait for both results and
        # inspect each item's actual icon, independently of the footer.
        deadline = monotonic() + 6
        while True:
            cw, ch, pixel = bitmap(ui)
            side = 2 * ch
            assert abs(4 * cw - side) <= 2, (cw, ch)
            squares = []
            for col, row in positions:
                x = col * cw + (4 * cw - side) // 2
                y = row * ch
                squares.append([pixel(x + i, y + j) for j in range(side) for i in range(side)])
            if all(square.count(c) >= side * side * 9 // 10 for square, c in zip(squares, colours)):
                assert all(orange not in square for square in squares), 'uncropped orange bars'
                return
            if monotonic() >= deadline:
                counts = [[s.count(c) for c in (green, pink, orange)] for s in squares]
                raise AssertionError((positions, side, counts, ui.frame()))

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        left = root / 'Left'
        left.mkdir()
        (root / 'Right').mkdir()
        png(left / '!0.png', 192, 64, green)
        png(left / '!1.png', 64, 192, pink)
        for i in range(80):
            (left / f'item{i:02}.txt').touch()
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20', LMX_SDL_COLS='120')
        try:
            grid_resizer(ui)(120, 38)
            check(ui, (green, pink))
            ui.event('End')
            assert '!0.png' not in ui.wait('item79.txt', 5)
            ui.event('Home')
            check(ui, (green, pink))
            # A directory refresh must invalidate both cached paths.
            png(left / '!0.png', 192, 64, pink)
            png(left / '!1.png', 64, 192, green)
            ui.event('Ctrl+R')
            check(ui, (pink, green))
        finally:
            ui.close()
    print('PASS SDL square image previews, scroll and refresh with unchanged filenames')


def card_text(rows, x):
    assert len(rows) == 2 and '…' in rows[0] and '…' not in rows[1], rows
    return [line[x:].partition('…')[0].rstrip() for line in rows]


def layout(ui):
    frame = ui.wait('04.txt', 5)
    column = [row.partition('│')[0] for row in frame.splitlines()]

    def row(label):
        return next(i for i, line in enumerate(column) if label in line)

    parent, folder, short, first, *files = [
        row(label) for label in ('..', DIRECTORY[:8], '00.txt', NAME[:8], '02.txt', '03.txt', '04.txt')]
    x = column[short].index('00.txt')
    dots = column[short].index('…')
    # One cell for the marker and one to protect the right border.
    assert x == 9 and column[short][dots:] == '…    ', frame
    for i, start in enumerate((parent, folder, short, first, *files)):
        assert start == parent + 2 * i, frame
        line = column[start]
        assert cells(line.split('…')[0]) == dots, frame
        assert '…' not in column[start + 1], frame
        assert line[x - 4:x].strip() == str(i + 1), line
    assert card_text(column[short:short + 2], x) == ['00.txt', ''], frame
    for start, name in ((folder, DIRECTORY), (first, NAME)):
        parts = card_text(column[start:start + 2], x)
        assert all(parts) and name.startswith(''.join(parts)) and ''.join(parts) != name, (name, parts)
        assert max(map(cells, parts)) <= dots - x, parts
        assert parts[0].endswith('-'), parts
    if dots - x >= 20:
        alignment(ui, x, dots, short, first, files)
    return x, dots, folder, first, card_text(column[first:first + 2], x)


def copy_name(ui, x, y, expected):
    ui.event(f'tap {x} {y}')
    tap(ui, 'Копировать имя')
    ui.event('clipboard')
    copied = (ui.tmp / 'sdl.clipboard').read_text(encoding='utf-8')
    assert copied == expected, (copied, expected, ui.frame())


def fill_down(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        names = [f'item{i}.txt' for i in range(9)]
        for name in names:
            (root / 'Left' / name).touch()
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20', LMX_SDL_COLS='120')
        try:
            resize = grid_resizer(ui)
            for height in (38, 22, 38):
                resize(120, height)
                frame = ui.wait(names[-1], 5)
                rows = frame.splitlines()
                split = next(row.index('│') for row in rows if 'Name' in row)
                first = [m for row in rows for m in re.findall(r'item\d\.txt', row[:split])]
                second = [m for row in rows for m in re.findall(r'item\d\.txt', row[split:])]
                assert first + second == names, frame
                if height == 38:
                    assert not second, frame
                else:
                    assert first and second, frame
                    # The first item of the second column starts alongside "..".
                    assert any('..' in row[:split] and second[0] in row[split:] for row in rows), frame
        finally:
            ui.close()
    print('PASS SDL short directories fill down, overflow right, then reflow on resize')


def exercise(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        left = root / 'Left'
        (left / DIRECTORY).mkdir(parents=True)
        (root / 'Right').mkdir()
        for i in range(40):
            name = NAME if i == 1 else f'{i:02d}.txt'
            content = CONTENTS if i == 1 else 'longer!!' if i in (3, 4) else 'short'
            path = left / name
            path.write_text(content, encoding='utf-8')
            stamp = 946684800 if i != 4 else 1530494200
            os.utime(path, (stamp, stamp))
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20', LMX_SDL_COLS='120')
        try:
            resize = grid_resizer(ui)
            resize(120, 38)
            narrow = layout(ui)
            # With a 60-cell viewport, 120 columns exceed the 1.9x cap.
            # Within the cap a narrower viewport preserves the text layout.
            resize(60, 38)
            view = viewport(ui)
            assert view.canvas_width == 114 * view.cw == view.width * 19 // 10, view
            assert layout(ui)[1] < narrow[1]
            resize(64, 38)
            assert layout(ui) == narrow
            resize(148, 38)
            assert layout(ui) == narrow
            ui.event('columns 148')
            wide = layout(ui)
            x, dots, folder, first, parts = wide
            assert narrow[2:4] == wide[2:4] and cells(narrow[-1][0]) < cells(parts[0]), (narrow, wide)
            # The entire actions square, including the blank lower
            # half, addresses the original untruncated name.
            copy_name(ui, dots, folder, DIRECTORY)
            assert layout(ui) == wide
            copy_name(ui, dots + 3, first + 1, NAME)
            assert layout(ui) == wide
            ui.event('Down')
            selected(ui, '02.txt', '5 B')
            copy_name(ui, dots + 1, first, NAME)
            assert layout(ui) == wide

            # The opposite column aligns exactly, even for long names.
            ui.event('Right')
            opposite = ui.frame().splitlines()[first].split('│')[1]
            short = re.search(r'\d{2}\.txt', opposite).group()
            selected(ui, short, '5 B')
            ui.event('Left')
            ui.event('Down')
            selected(ui, '02.txt', '5 B')
            ui.event('Up')
            ui.event('Return')
            ui.wait(CONTENTS, 5)
            ui.event('Escape')
            ui.wait('03.txt', 5)
            # The first line, second line and bottom-right facts all open
            # the same item, even after the preceding keyboard navigation.
            for col, y in ((x + 1, first), (x + 1, first + 1), (dots - 1, first + 1)):
                ui.event(f'tap {col} {y}')
                ui.wait(CONTENTS, 5)
                ui.event('Escape')
                ui.wait('03.txt', 5)
        finally:
            ui.close()
    print('PASS SDL wrapped UTF-8 file and directory names, focus, reflow, actions and arrows')


def words(exe):
    # A 15-cell column exercises spaces, file separators and the fallback
    # for an indivisible word with combining marks and double-width glyphs.
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        left = root / 'Left'
        left.mkdir()
        (root / 'Right').mkdir()
        sentence = '00 Большая синяя машина фото.png'
        archive = '01_архив_документов_2026.zip'
        token = '02' + 'e\u0301' * 11 + '界' * 9
        for name in (sentence, archive, token, '03.txt'):
            (left / name).touch()
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20', LMX_SDL_COLS='120')
        try:
            grid_resizer(ui)(120, 38)
            frame = ui.wait('03.txt', 5)
            column = [row.partition('│')[0] for row in frame.splitlines()]
            starts = [next(y for y, text in enumerate(column) if name in text)
                      for name in ('00 Большая', '01_архив', '02e', '03.txt')]
            x = column[starts[0]].index('00 Большая')
            dots = column[starts[0]].index('…')
            assert dots - x == 15, frame
            lines = [card_text(column[start:stop], x) for start, stop in zip(starts, starts[1:])]
            assert lines[0][0] == '00 Большая' and lines[0][1].startswith('синяя'), lines
            assert lines[1][0] == '01_архив_' and lines[1][1].startswith('доку'), lines
            assert token.startswith(''.join(lines[2])) and cells(lines[2][0]) == 15, lines
            assert all(s and not combining(s[0]) for s in lines[2]), lines
            copy_name(ui, dots, starts[0], sentence)
        finally:
            ui.close()
    print('PASS SDL word breaks, file separators and long Unicode words')


def overflow(exe):
    # A long name is clipped to two rows. Down advances to the next
    # item immediately. The underlying name must stay intact.
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        left = root / 'Left'
        left.mkdir()
        (root / 'Right').mkdir()
        name = 'AAA' + ''.join(f'-{i:02d}-XYZABC' for i in range(23)) + '-DONE.txt'
        (left / name).write_text('yes')
        (left / 'b.txt').write_text('no')
        ui = Sdl(str(exe), root, LMX_SDL_COLS='46')
        try:
            resize = grid_resizer(ui)
            # Three complete two-row cards below the two-row controls.
            resize(46, 21)
            ui.event('Down')
            rows = ui.wait('AAA', 5).splitlines()
            top = next(i for i, line in enumerate(rows) if 'AAA' in line)
            assert 'b.txt' in rows[top + 2] and 'DONE.txt' not in ''.join(rows[top:top + 2]), rows
            ui.event('Down')
            selected(ui, 'b.txt', None)
            ui.event('Up')
            ui.event('Return')
            ui.wait('yes', 5)
            ui.event('Escape')
            ui.wait('AAA', 5)
        finally:
            ui.close()
    print('PASS SDL clipped long filename, selection and opening')


if __name__ == '__main__':
    executable = Path(sys.argv[1]).resolve()
    previews(executable)
    fill_down(executable)
    exercise(executable)
    words(executable)
    overflow(executable)
