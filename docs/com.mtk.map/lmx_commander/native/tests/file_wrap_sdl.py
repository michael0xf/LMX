"""Check variable-height file cards in an NC_SDL_CHECK build."""
from pathlib import Path
import re
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory
from unicodedata import combining, east_asian_width

from navigation_sdl import Sdl, grid_resizer, tap


DIRECTORY = '00-Каталог-資料保存用-длинное-название-папки-с-кириллицей'
NAME = '01-Длинное-русское-имя-файла-с-переносом-на-следующую-строку.txt'
CONTENTS = 'wrapped file contents'


def cells(text):
    # A double-width CJK character has only one entry in sdl.frame.
    return sum(2 if east_asian_width(c) in 'WF' else 1 for c in text if not combining(c))


def snapshot(ui):
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, bits = unpack_from('<iiHH', bmp, 18)
    assert bits in (24, 32)
    stride = (width * bits + 31) // 32 * 4
    rows = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
    cw, ch = width // len(rows[0]), abs(height) // len(rows)

    def ink(x, y, length=1):
        # Compare glyphs independently of the focus colour.
        pixels = []
        for py in range(y * ch, (y + 1) * ch):
            offset = start + (height - 1 - py if height > 0 else py) * stride
            for px in range(x * cw, (x + length) * cw):
                pos = offset + px * (bits // 8)
                pixels.append(bmp[pos:pos + 3])
        return [p != pixels[0] for p in pixels]

    return ink


def layout(ui):
    frame = ui.wait('03.txt', 5)
    column = [row.partition('│')[0] for row in frame.splitlines()]
    ink = snapshot(ui)

    def row(label):
        return next(i for i, line in enumerate(column) if label in line)

    short = row('00.txt')
    x = column[short].index('00.txt')
    dots = column[short].index('…')
    zero = ink(x, short)
    # The last cell belongs to the double border. Both action cells
    # must remain tappable, with the glyph in the inner one.
    assert any(zero) and column[short][dots:] == '… ', frame
    assert row('03.txt') == row('02.txt') + 2 and row(NAME[:8]) == short + 2, frame

    def card(name, following, info):
        first, after = row(name[:8]), row(following)
        assert info in column[after - 1], frame
        # The action is at the right of the first name line. It never
        # receives a separate row or moves into the continuation or date.
        assert column[first].rstrip().endswith('…'), frame
        assert cells(column[first].split('…')[0]) == dots, frame
        assert all('…' not in line for line in column[first + 1:after]), frame
        parts = [line[x:].partition('…')[0].rstrip() for line in column[first:after - 1]]
        assert len(parts) >= 2 and all(parts) and ''.join(parts) == name, (parts, frame)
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
        return first, len(parts)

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
        ui = Sdl(str(exe), root)
        try:
            for height in (800, 430, 800):
                ui.event(f'resize 1060 {height}')
                frame = ui.wait(names[-1], 5)
                rows = frame.splitlines()
                split = next(row.index('│') for row in rows if 'Name' in row)
                first = [m for row in rows for m in re.findall(r'item\d\.txt', row[:split])]
                second = [m for row in rows for m in re.findall(r'item\d\.txt', row[split:])]
                assert first + second == names, frame
                if height == 800:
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
        ui = Sdl(str(exe), root)
        try:
            resize = grid_resizer(ui)
            resize(84, 38)
            narrow = layout(ui)
            resize(120, 38)
            wide = layout(ui)
            x, dots, (folder, folder_lines), (first, lines) = wide
            assert narrow[2][1] > folder_lines and narrow[3][1] > lines, (narrow, wide)
            # The visible action and the blank continuation of the same
            # hit area both select the right item without changing its size.
            copy_name(ui, dots, folder, DIRECTORY)
            assert layout(ui) == wide
            copy_name(ui, dots + 1, first + 1, NAME)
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
            ui.event(f'tap {x + 1} {first + 1}')
            ui.wait(CONTENTS, 5)
            ui.event('Escape')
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
            lines = [[line[x:].partition('…')[0].rstrip() for line in column[start:stop - 1]]
                     for start, stop in zip(starts, starts[1:])]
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
    fill_down(executable)
    exercise(executable)
    words(executable)
    overflow(executable)
