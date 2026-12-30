"""Check the pixels produced by editing a live Math document in SDL."""
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory
from time import sleep

from calculator_sdl import copy, replace, setup
from keyboard_sdl import Sdl, tap


def pixels(ui, colour):
    """Find one exact RGB colour on the plot side of the rendered BMP."""
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    start, = unpack_from('<I', bmp, 10)
    width, height, _, depth = unpack_from('<iiHH', bmp, 18)
    assert depth in (24, 32), depth
    stride = (width * depth + 31) // 32 * 4
    rgb = colour.to_bytes(3, 'little')
    points = set()
    pos = bmp.find(rgb, start)
    while pos >= 0:
        row, offset = divmod(pos - start, stride)
        x, extra = divmod(offset, depth // 8)
        if not extra and width // 2 < x < width and row < abs(height):
            points.add((x, height - row - 1 if height > 0 else row))
        pos = bmp.find(rgb, pos + 1)
    return points


def exercise(ui):
    ui.wait('Left.txt', 45)
    ui.send('application: "MATH"\r')
    ui.wait('import: @Plot', 35)
    ui.event('F3')
    ui.wait('note  # 4', 35)
    curve = 0x52E5EA
    original = pixels(ui, curve)
    assert len(original) > 100, (len(original), ui.frame())

    # Change just the equation, leaving both parameters and the note alone.
    source = copy(ui)
    equation = '(x - h) * (x - h)'
    assert source.count(equation) == 1, source
    replace(ui, source.replace(equation, '2.0 * ' + equation))
    ui.wait('note  # 8', 35)
    narrow = pixels(ui, curve)
    assert len(narrow) > 100 and len(original ^ narrow) > 100
    tap(ui, 'Сравнить')
    assert len(pixels(ui, 0xAA83FF)) > 100
    tap(ui, 'Скрыть')
    assert not pixels(ui, 0xAA83FF) and pixels(ui, curve) == narrow

    # The kernel must run a user method with arrays and the matrix product.
    # The second row of a times the first column of b gives 3*5 + 4*7.
    matrix = r'''import: @Plot
TestMat:
    return: int
    run:
        a :[2][2]int [1 2 3 4]
        b :[2][2]int [5 6 7 8]
        p :[2][2]int (a [*] b)
        return: p[1][0]
x :int TestMat\run()
note\show(x)'''
    replace(ui, matrix)
    ui.wait('note  # 43', 35)

    # The registration affects the next graph read by this program.
    # Send the fixture in chunks smaller than an SDL test event.
    operator = Path(__file__).with_name('math_operator.lmx').read_text(encoding='utf-8')
    plotted = []
    for text, expected in ((operator, 420), (operator.replace('5 * 2', '(5 * 2)'), 220)):
        replace(ui, text[:850])
        for i in range(850, len(text), 850):
            ui.event('setclip ' + text[i:i+850])
            ui.event('Ctrl+V')
        ui.wait(f'note  # {expected}', 35)
        point = pixels(ui, 0xEB705C)
        assert len(point) == 1, point
        plotted.append(min(point))
    assert plotted[0][0] > plotted[1][0] and plotted[0][1] == plotted[1][1]

    # A new document uses no names or formulas from any built-in example.
    marks = r'''import: @Plot
count :int 0
while: count < 3
    step :double count * 0.15
    dot\draw(step 0.0 1 0x2973B5)
    count += 1
note\show(count)'''
    replace(ui, marks)
    ui.wait('note  # 3', 35)
    blue = pixels(ui, 0x2973B5)
    assert len(blue) == 3 and not pixels(ui, curve), blue
    marks = marks.replace('0x2973B5', '0xE163BF')
    replace(ui, marks)
    ui.wait('note  # 3', 35)
    assert pixels(ui, 0xE163BF) == blue and not pixels(ui, 0x2973B5)
    marks = marks.replace('count < 3', 'count < 5')
    replace(ui, marks)
    ui.wait('note  # 5', 35)
    pink = pixels(ui, 0xE163BF)
    assert len(pink) == 5 and blue < pink, pink

    # The last good picture survives an incomplete edit and its correction.
    ui.event('text )')
    ui.wait('Проверьте код', 35)
    assert pixels(ui, 0xE163BF) == pink
    ui.event('Backspace')
    ui.wait('note  # 5', 35)
    assert pixels(ui, 0xE163BF) == pink

    # Let the edit delay expire so the worker has started. A new revision
    # must cancel an endless loop without publishing its unfinished layer.
    stuck = marks.replace('0xE163BF', '0x2973B5')
    replace(ui, stuck + '\nwhile: count = 5\n    count := 5')
    ui.wait('Вычисление', 35)
    sleep(0.6)
    assert pixels(ui, 0xE163BF) == pink and not pixels(ui, 0x2973B5)
    replace(ui, marks.replace('count < 5', 'count < 6'))
    ui.wait('note  # 6', 35)
    six = pixels(ui, 0xE163BF)
    assert len(six) == 6 and pink < six, six

    # Stop is available while running and leaves the last frame alone.
    replace(ui, stuck + '\nwhile: count = 5\n    count := 5')
    ui.wait('F8 Стоп', 35)
    tap(ui, 'F8 Стоп')
    ui.wait('Вычисление остановлено', 8)
    assert pixels(ui, 0xE163BF) == six and 'F8 Стоп' not in ui.frame()

    # A runtime failure after drawing different dots must also be atomic.
    replace(ui, marks.replace('0xE163BF', '0x2973B5') + '\nnote\\show(1.0 / 0.0)')
    ui.wait('Нет конечного результата', 35)
    assert pixels(ui, 0xE163BF) == six and not pixels(ui, 0x2973B5)
    ui.event('F12')
    ui.wait('note  # 4', 35)
    assert pixels(ui, curve) == original and not pixels(ui, 0xE163BF)


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        setup(root)
        ui = Sdl(str(Path(sys.argv[1]).resolve()), root)
        try:
            exercise(ui)
        finally:
            ui.close()
    print('PASS SDL Math source, formula, matrix product, colours, loop cancellation and reset')
