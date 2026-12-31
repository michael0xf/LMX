"""Check variable-height file cards in an NC_SDL_CHECK build."""
from pathlib import Path
import re
from struct import pack, unpack_from
import sys
from tempfile import TemporaryDirectory
from time import monotonic
from unicodedata import combining, east_asian_width
from zlib import compress, crc32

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


def snapshot(ui):
    cw, ch, pixel = bitmap(ui)

    def ink(x, y, length=1):
        # Compare glyphs independently of the focus colour.
        pixels = []
        for py in range(y * ch, (y + 1) * ch):
            for px in range(x * cw, (x + length) * cw):
                pixels.append(pixel(px, py))
        return [p != pixels[0] for p in pixels]

    def ink_height(x, y, length=1):
        pixels = ink(x, y, length)
        pitch = cw * length
        return sum(any(pixels[i:i + pitch]) for i in range(0, len(pixels), pitch))

    return ink, ink_height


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
            positions.append((rows[y].index(name) - 2, y))
        # Decode happens off the display thread. Wait for both results and
        # inspect each item's actual icon, independently of the footer.
        deadline = monotonic() + 6
        while True:
            cw, ch, pixel = bitmap(ui)
            side = min(2 * cw, ch)
            squares = []
            for col, row in positions:
                x = col * cw + (2 * cw - side) // 2
                y = row * ch + (ch - side) // 2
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
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20')
        try:
            grid_resizer(ui)(84, 38)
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


def card_text(rows, x, name):
    # Find the end of the name even when its last row also contains facts.
    # The logical frame can show fewer characters than the small pixel font.
    parts = []
    rest = name
    for line in rows:
        text = line[x:].partition('…')[0].rstrip()
        if text.startswith(rest):
            parts.append(rest)
            tail = text[len(rest):]
            assert not tail or tail.startswith(' '), (name, rows)
            extra = [row[x:].strip() for row in rows[len(parts):]]
            assert all(extra), (name, rows)
            return parts, tail.strip(), extra
        assert text and rest.startswith(text), (name, rows)
        parts.append(text)
        rest = rest[len(text):].lstrip(' ')
    raise AssertionError((name, rows))


def layout(ui):
    frame = ui.wait('03.txt', 5)
    column = [row.partition('│')[0] for row in frame.splitlines()]
    ink, ink_height = snapshot(ui)

    def row(label):
        return next(i for i, line in enumerate(column) if label in line)

    short = row('00.txt')
    x = column[short].index('00.txt')
    dots = column[short].index('…')
    zero = ink(x, short)
    # The last cell belongs to the double border. Both action cells
    # must remain tappable, with the glyph in the inner one.
    assert any(zero) and column[short][dots:] == '… ', frame
    width = dots - x
    assert '00.txt 5 B' in column[short], frame
    assert 0 < ink_height(x + len('00.txt '), short, 3) < ink_height(x, short), frame
    short_height = row(NAME[:8]) - short
    assert short_height in (1, 2) and row('03.txt') - row('02.txt') == short_height, frame
    if width >= 24:
        assert short_height == 1, frame

    def card(name, following, info):
        first, after = row(name[:8]), row(following)
        # The action is at the right of the first name line. It never
        # receives a separate row or moves into the continuation or date.
        assert column[first].rstrip().endswith('…'), frame
        assert cells(column[first].split('…')[0]) == dots, frame
        assert all('…' not in line for line in column[first + 1:after]), frame
        parts, tail, extra = card_text(column[first:after], x, name)
        assert len(parts) >= 2 and all(parts) and ''.join(parts) == name, (parts, frame)
        room = width - cells(parts[-1]) - 1
        if name == NAME:
            # The size fits after the name. The complete date and time
            # move together to the next line, with no blank spacer row.
            assert tail == info[:room].rstrip(), frame
            assert len(extra) == 1 and re.fullmatch(r'\d\d-\d\d-\d\d \d\d:\d\d', extra[0]), frame
            assert 0 < ink_height(x, after - 1, 3) < ink_height(x, short), frame
        elif room >= len(info):
            assert tail.startswith(info), frame
        else:
            # Do not split 'Folder' across a short tail and the next row.
            assert not tail and extra and extra[0].startswith(info), frame
        # Both long labels start with the same digit as the short file.
        # Fitting a smaller face over the cells would change its bitmap.
        assert ink(x, first) == zero, (name, 'unexpected font size', frame)
        for i, part in enumerate(parts):
            assert any(ink(x, first + i, cells(part))), (part, 'blank line', frame)
            if i:
                # Each component of these hyphenated names fits. Break
                # only after a separator and use the last one that fits.
                previous = parts[i - 1]
                word = re.match(r'[^-.]+[-.]?', part).group()
                assert previous.endswith(('-', '.')) and cells(previous + word) > dots - x, frame
        return first, len(parts), after - 1

    directory = card(DIRECTORY, '00.txt', 'Folder')
    file = card(NAME, '02.txt', f'{len(CONTENTS)} B')
    return x, dots, directory, file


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
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20')
        try:
            resize = grid_resizer(ui)
            for height in (38, 22, 38):
                resize(84, height)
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
            (left / name).write_text(CONTENTS if i == 1 else 'short', encoding='utf-8')
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20')
        try:
            resize = grid_resizer(ui)
            resize(84, 38)
            narrow = layout(ui)
            resize(120, 38)
            wide = layout(ui)
            x, dots, (folder, folder_lines, _), (first, lines, last) = wide
            assert narrow[2][1] > folder_lines and narrow[3][1] > lines, (narrow, wide)
            # The visible action and the blank continuation of the same
            # hit area both select the right item without changing its size.
            copy_name(ui, dots, folder, DIRECTORY)
            assert layout(ui) == wide
            copy_name(ui, dots + 1, first + 1, NAME)
            assert layout(ui) == wide
            ui.event('Down')
            ui.wait('02.txt', 5, occurrences=2)
            copy_name(ui, dots + 1, last, NAME)
            assert layout(ui) == wide

            # Coming back from the opposite column on a continuation
            # row must select the long file, not the short file after it.
            ui.event('Right')
            ui.event('Down')
            # The first line in the opposite column may align with any
            # part of the long item, including the other card's details.
            opposite = next(row.split('│')[1] for row in ui.frame().splitlines()[first + 1:first + 3]
                            if re.search(r'\d{2}\.txt', row.split('│')[1]))
            short = re.search(r'\d{2}\.txt', opposite).group()
            ui.wait(short, 5, occurrences=2)
            ui.event('Left')
            ui.event('Down')
            ui.wait('02.txt', 5, occurrences=2)
            ui.event('Up')
            ui.event('Return')
            ui.wait(CONTENTS, 5)
            ui.event('Escape')
            ui.wait('03.txt', 5)
            # The name, the small size beside its suffix and the date
            # on the following row must all open the very same file.
            for col, y in ((x + 1, first + 1), (dots - 2, first + lines - 1), (x + 1, last)):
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
        token = '02' + 'e\u0301' * 26 + '界' * 9
        for name in (sentence, archive, token, '03.txt'):
            (left / name).touch()
        ui = Sdl(str(exe), root, LMX_SDL_TEST_FONT='20')
        try:
            grid_resizer(ui)(84, 38)
            frame = ui.wait('03.txt', 5)
            column = [row.partition('│')[0] for row in frame.splitlines()]
            starts = [next(y for y, text in enumerate(column) if name in text)
                      for name in ('00 Большая', '01_архив', '02e', '03.txt')]
            x = column[starts[0]].index('00 Большая')
            dots = column[starts[0]].index('…')
            assert dots - x == 15, frame
            lines = [card_text(column[start:stop], x, name)[0]
                     for start, stop, name in zip(starts, starts[1:], (sentence, archive, token))]
            assert lines[0] == ['00 Большая', 'синяя машина', 'фото.png'], frame
            assert lines[1] == ['01_архив_', 'документов_', '2026.zip'], frame
            assert ''.join(lines[2]) == token, frame
            assert [cells(s) for s in lines[2]] == [15, 15, 14, 2], frame
            assert all(not combining(s[0]) for s in lines[2]), frame
            copy_name(ui, dots, starts[0], sentence)
        finally:
            ui.close()
    print('PASS SDL word breaks, file separators and long Unicode words')


def overflow(exe):
    # A name spanning more than the entire pane stays readable by scrolling.
    # Verify the actual sequence, including the suffix split across rows.
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        left = root / 'Left'
        left.mkdir()
        (root / 'Right').mkdir()
        name = 'AAA' + ''.join(f'-{i:02d}-XYZABC' for i in range(23)) + '-DONE.txt'
        (left / name).write_text('yes')
        (left / 'b.txt').write_text('no')
        ui = Sdl(str(exe), root)
        try:
            resize = grid_resizer(ui)
            resize(46, 17)
            ui.event('Down')
            rows = ui.wait('AAA', 5).splitlines()
            top = next(i for i, line in enumerate(rows) if 'AAA' in line)
            x = rows[top].index('AAA')
            found = ''
            for _ in range(len(name)):
                line = ui.frame().splitlines()[top]
                part = line[x:].partition('…')[0].rstrip()
                assert part and name.startswith(found + part), (part, found, line)
                found += part
                if name[len(found):] in ''.join(
                        s[x:].partition('│')[0].strip()
                        for s in ui.frame().splitlines()[top + 1:-3]):
                    break
                ui.event('Down')
            assert found != name and len(found) > 10, found
            ui.event('Home')
            ui.event('Down')
            ui.wait('AAA', 5)
        finally:
            ui.close()
    print('PASS SDL scrolling a filename taller than a column')



if __name__ == '__main__':
    executable = Path(sys.argv[1]).resolve()
    previews(executable)
    fill_down(executable)
    exercise(executable)
    words(executable)
    overflow(executable)
