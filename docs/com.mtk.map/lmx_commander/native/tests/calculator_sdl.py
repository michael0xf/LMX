"""Exercise the IDE calculator through rendered controls in an NC_SDL_CHECK build."""
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, key, press, tap
from panes_sdl import inner


def button(ui, row_label, caption):
    # Use the painted caption as the target, without duplicating the layout.
    frame = ui.frame()
    for y, row in enumerate(frame.splitlines()):
        if row_label in row and caption in row:
            ui.event(f'tap {row.index(caption) + len(caption) // 2} {y}')
            return
    raise AssertionError((row_label, caption, frame))


def round_hit(ui, frame):
    # A click inside the first key's grid cell but outside the painted
    # circle must not enter a digit. Its centre must enter exactly one.
    rows = (ui.tmp / 'sdl.frame').read_text().splitlines()
    row = next(i for i, line in enumerate(rows) if line.strip().startswith('1   2'))
    column = rows[row].index('2')
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, depth = unpack_from('<iiHH', bmp, 18)
    stride = (width * depth + 31) // 32 * 4
    cw, ch = width // len(rows[0]), abs(height) // len(rows)

    def pixel(x, y):
        address = start + (height - 1 - y if height > 0 else y) * stride + x * (depth // 8)
        return int.from_bytes(bmp[address:address+3], 'little')

    first = rows[row].index('1')
    edge = ((first + column) // 2 + 1) * cw
    points = [(x, y) for y in range((row - 1) * ch, (row + 2) * ch)
              for x in range(cw, edge) if pixel(x, y) == 0x55ffff]
    xs, ys = zip(*points)
    assert max(xs) - min(xs) == max(ys) - min(ys) > cw, points[:5]
    assert pixel(min(xs), min(ys)) == 0x010180
    ui.event(f'pixel {min(xs)} {min(ys)}')
    assert ui.frame() == frame
    ui.event(f'pixel {(min(xs) + max(xs)) // 2} {(min(ys) + max(ys)) // 2}')
    ui.wait('    1 1', 5)
    tap(ui, 'Backspace')


def open_panel(ui):
    ui.send('application: "CALC"\r')
    return ui.wait('Calculator.lmx', 6)


def setup(root):
    for side in ('Left', 'Right'):
        (root / side).mkdir()
        (root / side / f'{side}.txt').touch()


def replace(ui, text):
    ui.event('Ctrl+A')
    ui.event('Delete')
    ui.event('setclip ' + text)
    ui.event('Ctrl+V')


def copy(ui):
    ui.event('Ctrl+A')
    ui.event('Ctrl+C')
    ui.event('clipboard')
    return (ui.tmp / 'sdl.clipboard').read_text()


def exercise(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        setup(root)
        ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
        try:
            ui.wait('Left.txt', 45)
            frame = open_panel(ui)
            assert 'Right.txt' in frame and 'Left.txt' not in frame, frame
            for caption in ('IDE Edit', 'F2 Save', 'F5 Check', 'sin', 'cos', 'tan',
                            'pi', '√', 'Round2', 'Round20', 'Show', 'Space', '↩'):
                assert caption in frame, frame
            for caption in ('Result', 'Backspace', 'Clear variables', 'Eval', 'Del line'):
                assert caption not in frame, frame
            # ClearShell's four number rows share a pitch and a left edge.
            cols = [next(line.index(d) for line in frame.splitlines() if line.lstrip().startswith(d + '   '))
                    for d in '147*']
            assert len(set(cols)) == 1, frame
            round_hit(ui, frame)
            # Tab and pointer clicks activate the same buttons.
            ui.event('Tab')
            ui.event('Tab')
            ui.event('Shift+Tab')
            ui.event('Return')
            ui.wait('    1 1', 5)
            tap(ui, 'Backspace')
            button(ui, '1   2', '2')
            button(ui, '√', '*')
            button(ui, 'Backspace', '3')
            tap(ui, 'Eval')
            frame = ui.wait('2 * 3 # → 6.00', 6)
            assert 'Right.txt' in frame, frame
            tap(ui, '↩')
            tap(ui, 'Result')
            ui.send(' + 1')
            ui.wait('6.00 + 1 # → 7.00', 6)
            # Only arithmetic and mathematical functions produce answers.
            # Simple assignments still supply unrounded values to later rows.
            # Neither a unary sign nor an operator in a note is a calculation.
            plain = 'price := 120 # x + y\ndelivery := 80\n-7\n3.5\nprice\nunknown'
            replace(ui, plain + '\n(price + delivery) * 1.15\nsqrt(9)')
            frame = ui.wait('sqrt(9) # → 3.00', 6)
            assert frame.count('# →') == 2, frame
            tap(ui, 'Eval')
            assert copy(ui) == plain + '\n(price + delivery) * 1.15 # → 230.00\nsqrt(9) # → 3.00'
            # A previous generated suffix disappears when only the literal remains.
            replace(ui, 'x := 7 + 1\nx - 1\n7 % 3\n2 ** 3')
            ui.wait('x := 7 + 1 # → 8.00', 6)
            tap(ui, 'x := 7')
            ui.event('End')
            for _ in ' + 1':
                ui.event('Backspace')
            ui.wait('x - 1 # → 6.00', 6)
            changed = copy(ui)
            assert changed == 'x := 7\nx - 1 # → 6.00\n7 % 3 # → 1.00\n2 ** 3 # → 8.00', changed
            # When pasting an older sheet, let the entire suffix arrive before
            # moving the caret. Its fractional digits must never enter the source.
            replace(ui, 'x := 7 # → 7.00\n2 # → 2.00\nx - 1 # → 6.00\nsqrt(4)')
            ui.wait('sqrt(4) # → 2.00', 6)
            pasted = copy(ui)
            assert pasted == 'x := 7\n2\nx - 1 # → 6.00\nsqrt(4) # → 2.00', pasted
            # Live answers form part of the same editable IDE document.
            replace(ui, 'x := 3\r\nx := x + 1\r\nx * 2 # цена')
            frame = ui.wait('x * 2 # цена # → 8.00', 6)
            assert 'x := x + 1 # → 4.00' in frame and 'Clear' in frame, frame
            tap(ui, 'Eval')
            tap(ui, 'Eval')
            assert 'x := x + 1 # → 4.00' in ui.frame()
            button(ui, 'x := 3', '3')
            ui.event('Delete')
            ui.send('7')
            frame = ui.wait('x * 2 # цена # → 16.00', 6)
            assert 'x := x + 1 # → 8.00' in frame, frame
            assert copy(ui) == 'x := 7\nx := x + 1 # → 8.00\nx * 2 # цена # → 16.00'
            # A document may mix plain comments with declarations, incomplete
            # expressions and indented LMX program text.
            replace(ui, '# пояснение\n1 / 0\n1.0 / 0.0\nunknown + 1\n2+3\nDemo:\n    return: 3\n4 + 1')
            frame = ui.wait('4 + 1 # → 5.00', 6)
            assert frame.count('деление на ноль') == 2 and 'ошибка' not in frame.lower(), frame
            assert 'unknown + 1 # → имя не найдено' in frame and '2+3' in frame, frame
            doc = copy(ui)
            assert doc.startswith('# пояснение\n') and 'Demo:\n    return: 3\n' in doc, doc
            # The movable divider belongs to the calculator, including
            # while its own keypad has been replaced with Клава.
            replace(ui, '(120 + 80) * 1.15')
            ui.wait('(120 + 80) * 1.15 # → 230.00', 6)
            start = inner(ui)
            ui.event('inner 2 9')
            moved = inner(ui)
            assert start != moved and any(row[:3] == (2, 1, 9) for row in moved), moved
            tap(ui, '[Kbd]')
            key(ui, 'US')
            keyboard = ui.frame()
            assert '# → 230.00' in keyboard and inner(ui) == moved, keyboard
            assert all(key not in keyboard for key in ('Round20', 'Backspace', 'Eval')), keyboard
            press(ui, 'US', '↵', '2', '3', '←', '⌫', '1')
            ui.wait('    2 13', 6)
            ui.event('Alt+K')
            frame = ui.wait('Round20', 5)
            assert '    2 13' in frame and '13 # →' not in frame, frame
            ui.event('End')
            ui.send(' + 1')
            ui.wait('13 + 1 # → 14.00', 6)
            ui.event('inner 2 reset')
            assert inner(ui) == start
            # Round changes output precision only. The following line sees
            # the original variable value, not its previous rounded display.
            replace(ui, 'a := 1.0 / 4.0\na * 2')
            ui.wait('a * 2 # → 0.50', 6)
            tap(ui, 'Round20')
            ui.wait('a * 2 # → 0.5' + '0' * 19, 6)
            tap(ui, 'Round2')
            ui.wait('a * 2 # → 0.50', 6)
            ui.event('Return')
            tap(ui, '√')
            ui.send('9) + ')
            button(ui, 'sin', 'cos')
            ui.send('0)')
            ui.wait('sqrt(9) + cos(0) # → 4.00', 6)
            # Both panels host a real, independent editor.
            ui.event('Ctrl+Tab')
            open_panel(ui)
            ui.send('9 + 2')
            frame = ui.wait('9 + 2 # → 11.00', 6)
            assert 'sqrt(9) + cos(0) # → 4.00' in frame, frame
            ui.event('Escape')
            ui.wait('Right.txt', 6)
            ui.event('Ctrl+Tab')
            ui.event('Escape')
            ui.wait('Left.txt', 6)
            assert 'sqrt(9) + cos(0) # → 4.00' in open_panel(ui)
            # The variable controls temporarily replace the keypad. Esc
            # dismisses them even when the calculator fills the whole window.
            tap(ui, '[+]')
            tap(ui, 'Show')
            frame = ui.wait('Variables', 5)
            assert 'a := 0.25' in frame and 'pi :double 3.14' in frame, frame
            ui.event('Escape')
            assert 'Right.txt' not in ui.wait('Round20', 4)
            tap(ui, '[−]')
            tap(ui, 'Show')
            ui.event('Tab')
            ui.event('Return')
            ui.wait('Enter OK', 3)
            ui.send('data')
            ui.event('Tab')
            ui.event('Return')
            ui.wait('Сохранено', 5)
            exported = root / 'Left' / 'data.var'
            assert 'a := 0.25\n' in exported.read_text()
            # A ClearShell import accepts its built-ins and a decimal exponent.
            (root / 'Left' / 'cost.var').write_text(
                'pi=3.141592653589793\ne=2.718281828459045\nc=299792458\nprice=1.20E+2\n')
            (root / 'Left' / 'bad.var').write_text('price=30\nbad=4 + 2\n')
            tap(ui, 'Load .var')
            ui.send('cost.var\r')
            assert 'price := 120' in ui.wait('Загружено', 5)
            ui.event('F3')
            ui.send('bad\r')
            ui.wait('Неверный формат файла переменных', 5)
            ui.event('Escape')
            ui.wait('price := 120', 5)
            ui.event('Escape')
            replace(ui, 'price * 1.15')
            ui.wait('price * 1.15 # → 138.00', 6)
            button(ui, 'Show', 'Clear')
            tap(ui, 'Show')
            frame = ui.wait('Variables', 6)
            assert 'price := 120' not in frame and 'pi :double 3.14' in frame, frame
            ui.event('Escape')
            ui.event('resize 560 540')
            replace(ui, '0.1 + 0.2')
            button(ui, '↩', 'Eval')
            frame = ui.wait('0.1 + 0.2 # → 0.30', 6)
            assert 'Right.txt' in frame, frame
            ui.event('Escape')
            ui.wait('Left.txt', 6)
        finally:
            ui.close()


def restart(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        setup(root)
        for first in (True, False):
            ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
            try:
                ui.wait('Left.txt', 45)
                open_panel(ui)
                if first:
                    ui.send('x := 3\rx := x + 1\ry := x / 2.0\rx := 1.0 / 0.0')
                    ui.wait('x := 1.0 / 0.0 # → деление на ноль', 6)
                    tap(ui, 'Show')
                    ui.wait('x := 4', 6)
                    ui.event('Escape')
                else:
                    ui.send('x + y')
                    ui.wait('x + y # → 6.00', 6)
                    ui.send('\rround(-1.5) + log10(100.0)')
                    ui.wait('round(-1.5) + log10(100.0) # → 1.00', 6)
                ui.event('Escape')
                ui.event('Ctrl+Tab')
                open_panel(ui)
                if first:
                    ui.send('x := 90')
                    ui.wait('x := 90', 6)
                    tap(ui, 'Eval')
                    tap(ui, 'Show')
                    frame = ui.wait('x := 90', 6, occurrences=2)
                    assert '# →' not in frame, frame
                    ui.event('Escape')
                else:
                    ui.send('x + 1')
                    ui.wait('x + 1 # → 91.00', 6)
                ui.event('Escape')
            finally:
                ui.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('usage: python3 -B calculator_sdl.py /path/to/lmx')
    exercise(Path(sys.argv[1]).resolve())
    restart(Path(sys.argv[1]).resolve())
    print('Calculator IDE, editable results, variables, keypad geometry and panels OK')
