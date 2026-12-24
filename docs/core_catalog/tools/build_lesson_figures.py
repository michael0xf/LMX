"""Draw the examples in the textbook, semantics and operators using the reading artwork.

Run with --write after changing a drawing, then --check to validate the saved
SVG files and their references in the reader. All distances use one scale on
both axes. The turtle starts looking right and turns clockwise as in the book.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path
from xml.etree import ElementTree as ET

from reading_art_layout import Drawing, BLANK, COLORS, INK
from reading_illustrations import _sequence, _tree
from validate_reading_pages import validate_art_svg

HTML = Path(__file__).resolve().parents[3] / 'html'
DEST = HTML / 'figures'
BOOK = 'textbook/textbook'
SEM = 'LMX_semantics'
GUIDE = 'LMX_semantics_guide'
BLUE, ORANGE = '#185aa5', '#993d0b'


def grid(d, x, y, cols, rows, size):
    for i in range(cols + 1):
        d.line(x+i*size, y, x+i*size, y+size*rows, width=2, color='#567da0')
    for j in range(rows + 1):
        d.line(x, y+j*size, x+size*cols, y+j*size, width=2, color='#567da0')


def draw_walk(d, x, y, steps, scale, color=BLUE, *, marker=True):
    """Given (distance, clockwise turn) commands, return the final pen state."""
    start = x, y
    heading = 0
    for distance, turn in steps:
        a = math.radians(heading)
        xx = x+scale*distance*math.cos(a)
        yy = y+scale*distance*math.sin(a)
        d.line(x, y, xx, yy, width=9, color=color)
        x, y = xx, yy
        heading = (heading + turn) % 360
    d.circle(*start, 9, COLORS[1], width=3)
    if marker:
        a = math.radians(heading)
        d.line(x, y, x+46*math.cos(a), y+46*math.sin(a), width=5, arrow=True)
    return round(x, 6), round(y, 6), heading


def arc(d, x, y, radius, start, end):
    d.path([(x+radius*math.cos(math.radians(t)), y+radius*math.sin(math.radians(t)))
            for t in range(start, end+1, 2)], width=4)


def rows(d, data, *, colors=None, step=182, row_height=88):
    for j, row in enumerate(data):
        for i, label in enumerate(row):
            fill = colors[j][i] if colors else [3, 0, 2, 1][j % 4]
            d.label_box(i*step, j*row_height, step-12, row_height-10,
                        str(label), BLANK if fill is None else COLORS[fill])


def book_figures(add):
    def new(key, title, alt):
        return add(BOOK, key, title, alt)

    d = new('valve', 'Как Кнопка изображала кран',
            'Выход через реле гасит лампочку. Нажатие кнопки приходит на отдельный вход.')
    d.label_box(0, 0, 236, 196, 'Компьютер', COLORS[0])
    for j, (a, b) in enumerate([('Реле', 'Лампочка'), ('Вход', 'Кнопка')]):
        y = 120*j
        d.label_box(318, y, 142, 76, a, COLORS[1])
        d.label_box(548, y, 201, 76, b, COLORS[2])
        for left, right in [(244, 309), (468, 539)]:
            x, xx = (right, left) if j else (left, right)
            d.line(x, y+38, xx, y+38, arrow=True)

    d = new('compilers', 'Два экземпляра компилятора',
            'Работающий на земной машине компилятор переводит собственный исходный текст для машины с Лилит.')
    d.label_box(0, 0, 250, 94, 'Исходный текст', COLORS[0])
    d.label_box(0, 150, 250, 94, 'Компилятор на земной машине', COLORS[1])
    d.label_box(385, 70, 300, 104, 'Компилятор для машины с Лилит', COLORS[2])
    d.line(125, 8+94, 125, 140, arrow=True)
    d.path([(256, 197), (320, 197), (320, 122)], width=5)
    d.line(320, 122, 375, 122, arrow=True)

    d = new('turn', 'Линия одна, направления разные',
            'После шага на четыре клетки оба пера стоят в одной точке. При 90° перо смотрит вниз, при 0° вправо.')
    for y, turn in [(0, 90), (146, 0)]:
        grid(d, 0, y, 4, 1, 58)
        draw_walk(d, 0, y, [(4, turn)], 58)
        d.text(458, y+27, f'walk(4.0 {turn})', width=270, middle=True)

    d = new('square', 'Четыре шага по четыре клетки',
            'Начало в точке (0, 0). Углы после трёх шагов лежат в (4, 0), (4, 4), (0, 4). Четвёртый замыкает квадрат.')
    for i in range(4):
        x, y = (i % 2)*330, (i//2)*305
        grid(d, x, y, 4, 4, 43)
        draw_walk(d, x, y, [(4, 90)]*(i+1), 43)
        d.text(x+86, y+235, str(i+1), width=100)

    d = new('gate', 'Какую сторону удлинить?',
            'Шаги 8, 4, 4, 4 заканчиваются на первой стороне. После шагов 4, 4, 8, 4 остаётся проём в четыре клетки.')
    for j, lengths in enumerate([(8, 4, 4, 4), (4, 4, 8, 4)]):
        x = j*438
        grid(d, x, 0, 8, 4, 44)
        draw_walk(d, x+j*176, 0, [(n, 90) for n in lengths], 44)
        d.text(x+176, 245, '   '.join(map(str, lengths)), width=370)

    d = new('twice', 'На каком углу закончится обход?',
            'Значения счётчика от 0 до 7 дают два обхода. При i = 8 условие i < 8 ложно.')
    rows(d, [['i', 0, 1, 2, 3, 4, 5, 6, 7, 8],
             ['x', 4, 4, 0, 0, 4, 4, 0, 0, '–'],
             ['y', 0, 4, 4, 0, 0, 4, 4, 0, '–']],
         colors=[[3]+[0]*4+[2]*4+[1]]*3, step=82)

    d = new('angle', 'Угол 60°, поворот 120°',
            'Угол внутри треугольника измеряют от пройденной стороны. Поворот пера отсчитывают от её продолжения.')
    draw_walk(d, 0, 0, [(4, 120)]*3, 99, ORANGE, marker=False)
    d.line(400, 0, 665, 0, arrow=True, dash=True, width=4)
    arc(d, 396, 0, 92, 120, 180)
    arc(d, 396, 0, 118, 0, 120)
    d.text(260, 71, '60°', width=100, middle=True)
    d.text(497, 167, '120°', width=135, middle=True)

    d = new('angles', 'Одна тройка у двух функций',
            'У первой функции закреплено 90, у второй 120. Для k = 3 получаются 270 и 360.')
    rows(d, [['k', 'angle90(k)', 'angle120(k)'], [1, 90, 120], [3, 270, 360]], step=235)

    d = new('projection', 'Вторая сторона треугольника',
            'От (4, 0) перо идёт на две клетки влево и на 3,464 клетки вниз. Длина отрезка равна четырём.')
    grid(d, 0, 0, 4, 4, 90)
    x, y, _ = draw_walk(d, 0, 0, [(4, 120), (4, 120)], 90, ORANGE, marker=False)
    d.line(x, y, x, 0, dash=True, width=4)
    d.text(270, -36, '−2', width=140)
    d.text(88, 154, '+3,464', width=164, middle=True)
    d.text(519, 22, '(4, 0)', width=230)
    d.text(475, y+4, '(2; 3,464)', width=260)

    d = new('step', 'Поворот после четвёртого шага',
            'Три шага по клетке с поворотом 0°, затем ещё одна клетка и поворот на 90°.')
    for i in range(4):
        x = i*147
        d.line(x, 0, x+146, 0, width=9, color=BLUE)
        d.circle(x, 0, 8, COLORS[1], width=3)
        d.text(x+74, -40, '1', width=80)
        d.text(x+80, 80, '90°' if i == 3 else '0°', width=120)
    d.line(588, 0, 588, 74, arrow=True, width=5)

    d = new('frames', 'Четверть клетки за один шаг',
            'После 4, 8 и 16 шагов перо прошло одну, две и четыре клетки. После 20 шагов оно ещё на клетку ниже.')
    for i, count in enumerate([4, 8, 16, 20]):
        x, y = (i % 2)*380, (i//2)*230
        grid(d, x, y, 4, 2, 61)
        draw_walk(d, x, y, [(0.25, 90 if k == 16 else 0) for k in range(1, count+1)], 61)
        d.text(x+120, y+181, str(count), width=160)

    d = new('paint', 'Один шаг, две перерисовки',
            'После шага awaitingPaint равен единице. Первый paint его обнуляет и просит новый шаг. Повторный paint письма не посылает.')
    rows(d, [['Вызов', 'Walk', 'paint', 'paint'], ['awaitingPaint', 1, 0, 0],
             ['Next', '–', 'Да', '–']], step=230)

    d = new('remove', 'Рыжий занял место Синего',
            'При удалении записи с индексом 0 вторая запись сдвигается на место первой. Надо снова проверить индекс 0.')
    rows(d, [['Индекс', 0, 1], ['До', 'Синий', 'Рыжий'], ['После', 'Рыжий', '–']],
         colors=[[3, 3, 3], [2, 0, 1], [2, 1, None]], step=192)

    d = new('pens', 'Два пера на одном поле',
            'Квадрат начинается в (−6, 0), треугольник в (2, 0). У обеих фигур сторона равна четырём клеткам.')
    grid(d, 0, 0, 12, 4, 56)
    for start, n, color, label in [(0, 4, BLUE, '(−6, 0)'), (8, 3, ORANGE, '(2, 0)')]:
        draw_walk(d, start*56, 0, [(4, 360//n)]*n, 56, color, marker=False)
        d.text(start*56, -36, label, width=185)

    d = new('next', 'У последнего шага первый ещё впереди',
            'Вызов с индексом 63 обнуляет nextIndex. Отметка first появляется только при последующем вызове с индексом 0.')
    rows(d, [['i', 62, 63, 0], ['first', 0, 0, 1], ['nextIndex', 63, 0, 1]],
         colors=[[3, 0, 2, 1]]*3, step=170)

    d = new('window', 'Какие углы поместятся под стеклом?',
            'На круглый экран радиуса 256 точек наложены окна 512 на 256 и 384 на 192. Только у меньшего окна все четыре угла внутри.')
    for i, dots in enumerate([32, 24]):
        x, y, scale = 430*i, 0, 0.73
        w, h = 8*dots*scale, 4*dots*scale
        d.circle(x, y, scale*256, BLANK)
        d.rect(x-w, y-h, 2*w, 2*h, 'none', radius=0, stroke=BLUE)
        d.line(x, y, x+w, y-h, width=4, dash=True)
        for xx in [x-w, x+w]:
            for yy in [y-h, y+h]:
                d.circle(xx, yy, 8, COLORS[1+i], width=3)
        d.text(x, 60, f'{16*dots} × {8*dots}', width=285, middle=True)
        d.text(x, 244, f'{dots} точки', width=320)

    d = new('laps', 'Когда оба пера вернутся в начало?',
            'При одном шаге каждого пера за кадр первые общие целые обходы завершаются на шаге 192. Это три квадрата и четыре треугольника.')
    for j, (n, fill, label) in enumerate([(64, 0, 'Синий'), (48, 1, 'Рыжий')]):
        y = j*150
        d.text(-106, y+32, label, width=180, middle=True)
        for i in range(192//n):
            d.rect(3.7*n*i, y, 3.7*n-5, 64, COLORS[fill], radius=8)
            d.text(3.7*n*(i+1), y+115, str(n*(i+1)), width=108)
    d = new('keys', 'Как из тройки получилась вытяжка',
            'Треугольник обозначает тройку. Если одновременно нажать пятиконечную звезду и треугольник, получится знак вытяжки.')
    for j in range(2):
        y = j*184
        d.rect(0, y, 136, 138, COLORS[1] if j else BLANK)
        d.rect(203, y, 136, 138, COLORS[1])
        d.path([(68+(50 if k%2 == 0 else 21)*math.sin(k*math.pi/5),
                 y+71-(50 if k%2 == 0 else 21)*math.cos(k*math.pi/5))
                for k in range(10)], close=True, width=5)
        d.path([(271, y+23), (321, y+109), (221, y+109)], close=True, width=5)
        d.line(373, y+69, 458, y+69, arrow=True)
        d.label_box(472, y+17, 231, 104, ['3', 'Вытяжка'][j], COLORS[2])
    d.text(170, 407, 'Жёлтые клавиши нажаты', width=568)

    d = new('still', 'Треугольник в одной точке',
            'При нулевой длине шага координаты остаются прежними. После трёх поворотов перо смотрит вправо.')
    for j, angle in enumerate((120, 240, 0)):
        x, a = j*248, math.radians(angle)
        d.ellipse(x, 0, 90, 90, stroke='#567da0', width=3)
        d.line(x, 0, x+78*math.cos(a), 78*math.sin(a), arrow=True, width=7)
        d.circle(x, 0, 10, COLORS[1], width=3)
        d.text(x, 165, f'{angle}°', width=157)

    d = new('route', 'На каких шагах поворачивает перо?',
            'При четырёх шагах на сторону поворот происходит на элементах массива с индексами 3, 7, 11 и 15.')
    for i in range(16):
        side, step = divmod(i, 4)
        x, y = [(step, 0), (4, step), (4-step, 4), (0, 4-step)][side]
        dx, dy = [(1, 0), (0, 1), (-1, 0), (0, -1)][side]
        u, v = x*115, y*115
        d.line(u+dx*10, v+dy*10, u+dx*106, v+dy*106, arrow=True,
               width=7, color=ORANGE if step == 3 else BLUE)
        d.text(u+dx*57+dy*44, v+dy*57-dx*44, str(i), width=85, middle=True)
    d.text(230, 226, '3, 7, 11, 15', width=336, middle=True)
    d.circle(0, 0, 9, COLORS[1], width=3)

    d = new('escape', 'Когда Рыжий опоздал к нажатию',
            'Синий уже записался. При нажатии клавиши escapeSeen становится единицей. При регистрации Рыжего его правило тоже получает код 27 и отправляет ему Stop.')
    for i, text in enumerate(['Синий', 'Клавиатура', 'Рыжий']):
        x = 310*i
        d.label_box(x, 0, 240, 74, text, COLORS[i])
        d.line(x+120, 85, x+120, 462, dash=True, width=3)
    for n, (a, b, text) in enumerate([(0, 1, 'add'), (1, 0, 'Stop'), (2, 1, 'add'), (1, 2, 'Stop')]):
        x, xx = a*310+120, b*310+120
        sign = 1 if a < b else -1
        y = 147+98*n
        d.line(x+8*sign, y, xx-8*sign, y, arrow=True)
        d.text((x+xx)/2, y-20, text, width=146)
    d.text(580, 231, 'escapeSeen = 1', width=280)

    d = new('lanes', 'Кому досталось окно',
            'Экран и клавиатура обслуживаются на ui. Журнал и оба рисовальщика работают на worker.')
    for i, names in enumerate([['Screen', 'Keyboard'], ['Journal', 'blue', 'orange']]):
        y = i*151
        d.label_box(0, y, 154, 81, ['ui', 'worker'][i], COLORS[3])
        for j, name in enumerate(names):
            d.label_box(197+j*201, y, 190, 81, name, COLORS[i])

    d = new('rgb', 'Из каких трёх чисел получился цвет',
            'У Синего компоненты RGB равны 51, 136 и 255. У Рыжего они равны 255, 136 и 0.')
    for i, color in enumerate(['#3388FF', '#FF8800']):
        y = i*142
        d.rect(0, y, 167, 106, color)
        for j, channel in enumerate('RGB'):
            part = color[1+2*j:3+2*j]
            x = 200+j*182
            if not i:
                d.text(x+80, -43, channel, width=92)
            d.label_box(x, y, 160, 106, f'{part} = {int(part, 16)}', BLANK)

    d = new('last', 'Один шаг до замыкания',
            'После 191 шага Синий остановился на четверть клетки ниже старта. При 24 точках на клетку разрыв равен шести точкам.')
    grid(d, 0, 0, 4, 4, 103)
    draw_walk(d, 0, 0, [(4, 90)]*3+[(3.75, 0)], 103, marker=False)
    d.circle(0, 103/4, 6, COLORS[0], width=2)
    d.line(529, 0, 529, 309, color='#567da0', width=3)
    d.line(529, 0, 735, 0, color=BLUE, width=10)
    d.line(529, 77.25, 529, 309, color=BLUE, width=10)
    d.circle(529, 0, 9, COLORS[1], width=3)
    d.circle(529, 77.25, 7, COLORS[0], width=3)
    d.text(686, 70, '6 точек', width=221)
    d.text(631, 405, '× 3', width=215)


def shared_slots(d, a, b):
    """copy(@Source) makes new slots pointing to the same two targets."""
    for i, (key, val) in enumerate([('x', 5), ('y', 8)]):
        y = i*125
        d.label_box(0, y, 260, 83, a+'\\'+key, COLORS[0])
        d.label_box(350, y, 90, 83, str(val), COLORS[1])
        d.label_box(530, y, 260, 83, b+'\\'+key, COLORS[2])
        d.line(270, y+41, 340, y+41, arrow=True)
        d.line(520, y+41, 450, y+41, arrow=True)


def formulas(d, examples):
    """One reduction per line, with the intermediate expression visible."""
    for i, (left, middle, right) in enumerate(examples):
        y = i*112
        for x, w, value, fill in [(0, 285, left, 0), (360, 245, middle, 1),
                                 (680, 145, right, 2)]:
            d.label_box(x, y, w, 85, value, COLORS[fill])
        for x in [292, 612]:
            d.line(x, y+42, x+58, y+42, arrow=True, width=5)


def operator_figures(add, tr):
    def new(key, title, alt, group='basic'):
        return add('operators/'+group if group else 'operators', key, tr(*title), tr(*alt))

    d = new('counter', ('Куда попал ноль?', 'Where did zero go?'),
            ('Разбор строки даёт поле count со значением 0.', 'Parsing the string yields a count field containing 0.'), '')
    formulas(d, [('{"count":0}', 'count', '0')])

    d = new('swap', ('Можно ли вернуть тройку?', 'Can we recover the three?'),
            ('По очереди оба места получают 7. Одновременная перестановка даёт 7 и 3.',
             'Sequential writes leave two sevens. A simultaneous swap leaves 7 and 3.'))
    rows(d, [[tr('Порядок', 'Order'), tr('До', 'Before'), tr('После', 'After')],
             [tr('По очереди', 'Sequential'), '(3, 7)', '(7, 7)'],
             [tr('Вместе', 'Together'), '(3, 7)', '(7, 3)']], step=216)
    d = new('store', ('Куда пишет p@?', 'Where does p@ write?'),
            ('Запись 7 по адресу x изменяет само x.', 'Writing 7 to the address of x changes x itself.'))
    d.label_box(0, 30, 186, 84, 'p = @x', COLORS[0])
    d.label_box(375, 30, 179, 84, 'x = 7', COLORS[2])
    d.line(196, 72, 365, 72, arrow=True)
    d.text(280, 26, 'p@ := 7', width=166)

    d = new('sum', ('Как растёт сумма', 'How the total grows'),
            ('Начиная с 0, прибавляем 3, 5 и 7. Получаем 3, 8, 15.',
             'Starting from 0, adding 3, 5 and 7 gives 3, 8 and 15.'))
    rows(d, [['item', 3, 5, 7], ['total', '0 + 3', '3 + 5', '8 + 7'],
             ['total', 3, 8, 15]], step=150)

    d = new('power', ('С какой пары начать?', 'Which pair comes first?'),
            ('Степени справа налево дают 512. Группировка слева даёт 64.',
             'Grouping powers from the right gives 512. Grouping from the left gives 64.'), 'math')
    formulas(d, [('2 ** (3 ** 2)', '2 ** 9', 512), ('(2 ** 3) ** 2', '8 ** 2', 64)])

    d = new('slots', ('Копия с общими целями', 'A copy with shared targets'),
            ('Поля x и y двух структур попарно ссылаются на одни и те же записи.',
             'The two x slots share one target. The two y slots share another.'), 'graph')
    shared_slots(d, 'Original', 'Copied')

    d = new('slice', ('Один индекс и срез', 'An index and a slice'),
            ('squares[2] выбирает 9. Срез от 2 до 5 без правой границы даёт 9, 16, 25.',
             'squares[2] selects 9. The slice from 2 up to but excluding 5 gives 9, 16, 25.'), 'seq')
    rows(d, [[0, 1, 2, 3, 4], [1, 4, 9, 16, 25]], step=130,
         colors=[[3, 3, 1, 3, 3], [None, None, 2, 2, 2]])
    d.text(319, 241, 'squares[2:5] = [9 16 25]', width=590)

    d = new('multiply', ('Множитель пропущен или равен нулю?', 'Missing factor or zero?'),
            ('По умолчанию 7 умножается на 2. Явный нуль даёт нуль.',
             'The default factor doubles 7. An explicit factor of zero gives zero.'), 'call')
    formulas(d, [('multiply(7)', '7 × 2', 14), ('multiply(7 0)', '7 × 0', 0)])

    d = new('some', ('Когда понадобится 42?', 'When do we need 42?'),
            ('Резервное значение используется только при отсутствии поля.',
             'The fallback applies only when the field is absent.'), 'maybe')
    formulas(d, [('{"count":0}', 'some(0)', 0), ('{}', 'none()', 42)])

    d = new('parse', ('Где остановилось чтение?', 'Where did parsing stop?'),
            ('При разборе 7x распознана одна цифра. Буква x осталась за ней.',
             'Reading 7x consumes one digit and leaves the letter x.'), 'result')
    rows(d, [[tr('Строка', 'Input'), '0', 'x', '7x'],
             [tr('Цифр', 'Digits'), 1, 0, 1], [tr('Хвост', 'Tail'), '""', 'x', 'x']], step=154)

    d = new('reply', ('Три числа туда, одно обратно', 'Three numbers out, one back'),
            ('Две очереди передают запрос с числами 3, 5, 7 и ответ 15.',
             'One queue carries 3, 5 and 7 to the worker. The other carries 15 back.'), 'message')
    _sequence(d, [tr('Отправитель', 'Sender'), tr('Исполнитель', 'Worker'),
                  'requests  (3, 5, 7)', 'answers  15'])


def semantic_figures(add, tr):
    def new(key, ru, en, alt_ru, alt_en, page=SEM):
        return add(page, key, tr(ru, en), tr(alt_ru, alt_en))

    d = new('city', 'Два адреса в одном городе', 'Two addresses in one city',
            'У каждой записи свой номер дома. Обе ссылаются на одну запись о городе.',
            'Each address has its own house number. Both refer to the same city record.')
    for i, n in enumerate([5, 8]):
        d.label_box(0, i*148, 260, 88, tr(f'Дом {n}', f'House {n}'), COLORS[i])
        d.line(269, 44+148*i, 413, 101+34*i, arrow=True)
    d.label_box(423, 74, 200, 88, tr('Город', 'City'), COLORS[2])

    d = new('linear', 'Одна запись, две группировки', 'Two groupings of one expression',
            'В 2 + 3 * 4 первым идёт умножение. linear начинает со сложения.',
            'Ordinary precedence gives multiplication priority. linear starts with addition.')
    formulas(d, [('2 + (3 × 4)', '2 + 12', 14), ('(2 + 3) × 4', '5 × 4', 20)])

    d = new('matrix', 'Откуда взялись 19, 17 и 5?', 'Where do 19, 17 and 5 come from?',
            'Элемент матричного произведения берёт столбец второй матрицы. На глубине 1 берутся две строки. Поэлементно умножаются два числа.',
            'Matrix multiplication uses a column from the second matrix. Depth 1 pairs rows. Elementwise multiplication takes two numbers.')
    formulas(d, [('a [*] b', '1 × 5 + 2 × 7', 19),
                 ('a .(1)[*] b', '1 × 5 + 2 × 6', 17), ('a * b', '1 × 5', 5)])

    d = new('flat', 'Два ряда по три числа', 'Two rows of three numbers',
            'В массиве с шириной 3 индекс строки 1 и столбца 1 даёт линейный индекс 4, где лежит 5.',
            'With width 3, row 1 and column 1 give flat index 4, containing 5.')
    rows(d, [[1, 2, 3], [4, 5, 6]], colors=[[0]*3, [2, 1, 2]], step=155)
    d.text(225, 238, '1 × 3 + 1 = 4', width=440)

    d = new('point', 'Как прочитать Point', 'Reading Point',
            'В структуре Point первым записано x со значением 2, затем y со значением 3.',
            'In Point, x has value 2 and precedes y with value 3.', GUIDE)
    _tree(d, ['Point', 'x = 2', 'y = 3'])

    d = new('zero', 'Три разных начала', 'Three different starting states',
            'В первом объявлении нет начального адреса. Во втором задан нуль, в третьем адрес myModel.',
            'The first declaration supplies no initial address, the second supplies zero, the third the address of myModel.', GUIDE)
    rows(d, [['ptr :@', 'ptr :@ 0', 'ptr :@ @myModel'],
             [tr('Не задан', 'Unspecified'), '0', '@myModel']], step=283)

    d = new('return', 'Два места для return', 'Two roles for return',
            'DATA описывает целый результат. В CODE метода square выражение x * x получает значение.',
            'DATA describes an integer result. The CODE of square obtains its value from x * x.', GUIDE)
    rows(d, [['DATA', 'SquareData', 'return: int'],
             ['CODE', 'square', 'return: x * x']], step=237)

    d = new('blocks', 'Как закрывается First', 'Where First ends',
            'Child вложен в First. После пустой строки Second начинается на уровне First.',
            'Child belongs to First. After a blank line, Second starts at the same level as First.', GUIDE)
    d.label_box(0, 0, 213, 80, 'First', COLORS[0])
    d.label_box(296, 0, 213, 80, 'Second', COLORS[0])
    d.label_box(0, 166, 213, 80, 'Child', COLORS[2])
    d.line(106, 88, 106, 158, arrow=True)
    d.text(106, 315, 'value = 1', width=223)
    d.text(402, 159, 'value = 2', width=223)

    d = new('code', 'Какие поля видит sum?', 'Which fields can sum see?',
            'sum использует lhs и rhs своего родителя SumContext.',
            'sum uses lhs and rhs from its parent SumContext.', GUIDE)
    _tree(d, ['SumContext', 'lhs', 'rhs', 'sum'])

    d = new('twox', 'Два вхождения имени x', 'Two occurrences of x',
            'У первого x значение 5, у второго 8. Выражение (1)x читает второе вхождение.',
            'The first x holds 5 and the second 8. The expression (1)x reads the second occurrence.', GUIDE)
    rows(d, [['(0)x', '(1)x'], [5, 8]], colors=[[0, 1]]*2, step=224)

    d = new('shared', 'Два набора ячеек после copy', 'Two sets of slots after copy',
            'Сразу после copy у Source и destination разные ячейки с одинаковыми адресами.',
            'Immediately after copy, Source and destination hold the same addresses in separate slots.', GUIDE)
    shared_slots(d, 'Source', 'destination')

    d = new('stride', 'Две записи для одной позиции', 'Two paths to the same position',
            'При ширине 3 обе пары индексов (0, 3) и (1, 0) дают смещение 3 и число 20.',
            'At width 3, both (0, 3) and (1, 0) give offset 3 and value 20.', GUIDE)
    rows(d, [[10, 11, 12], [20, 21, 22]], colors=[[0]*3, [1, 2, 2]], step=156)
    d.text(228, 235, '0 × 3 + 3 = 1 × 3 + 0', width=490)

    d = new('local', 'Почему получилось 95?', 'Why does this return 95?',
            'Локальная переменная равна 9. Чтение исходного графа даёт прежнее число 5.',
            'The local variable holds 9. Reading the source graph still yields 5.', GUIDE)
    rows(d, [['local', 'readSource()', tr('Результат', 'Result')], [9, 5, '9 × 10 + 5']], step=222)

    d = new('prefix', 'С какой стороны стоит восьмёрка?', 'Which side holds the eight?',
            'Справа от acceleration восьмёрка даёт 4, слева 16.',
            'An eight on the right of acceleration gives 4. On the left it gives 16.', GUIDE)
    formulas(d, [('`acceleration`8', '8 / 2', 4), ('8`acceleration`', '8 × 2', 16)])

    d = new('twopaths', 'Одна запись со значением 21', 'One record holding 21',
            'После изменения через copied\\left та же запись доступна через copied\\right и SharedValue.',
            'After the write through copied\\left the same record is visible via copied\\right and SharedValue.')
    for i, label in enumerate(['copied\\left', 'copied\\right']):
        d.label_box(0, 140*i, 237, 78, label, COLORS[i])
        d.line(245, 39+140*i, 380, 91+36*i, arrow=True)
    d.label_box(390, 46, 271, 126, 'SharedValue value = 21', COLORS[2])

    d = new('brackets', 'Размер или число осей?', 'Extent or number of axes?',
            'У массива [3]int одна ось длиной 3. У [](3)int три оси, их размеры не заданы.',
            '[3]int has one axis of length 3. [](3)int has three axes of unspecified lengths.')
    rows(d, [[tr('Тип', 'Type'), tr('Оси', 'Axes'), tr('Размеры', 'Extents')],
             ['[3]int', 1, 3], ['[](3)int', 3, '? × ? × ?']], step=187)

    d = new('iter', 'Что осталось в теле итератора?', 'What does the iterator body do?',
            'С удвоением каждого элемента сумма проходит через 2, 6 и 12. Одно присваивание в скобках даёт 1, 3 и 6.',
            'Doubling each element gives totals of 2, 6 and 12. The single bracketed assignment gives 1, 3 and 6.', GUIDE)
    for j, (label, sums, color) in enumerate([('item × 2', [2, 6, 12], 0), ('item', [1, 3, 6], 2)]):
        y = j*154
        d.label_box(0, y, 200, 90, label, COLORS[color])
        for k, total in enumerate(sums):
            x = 290+k*183
            d.line(x-80, y+45, x-10, y+45, arrow=True)
            d.label_box(x, y, 91, 90, str(total), COLORS[color])

    d = new('eof', 'Три чтения и два прохода', 'Three reads and two passes',
            'После A и B тело выполняется. При EOF остаётся только проверка условия.',
            'A and B each reach the loop body. EOF reaches the condition and stops the loop.', GUIDE)
    rows(d, [['getchar()', 'A', 'B', 'EOF'], ['c != EOF', 1, 1, 0],
             [tr('Проход', 'Pass'), 1, 2, '–']], step=181, colors=[[3, 2, 2, 1]]*3)


def book_scenes(add):
    def new(key, title, alt):
        return add(BOOK, key, title, alt)

    d = new('alarm', 'Когда будить Мануала',
            'С отступом Мануала будят только при незакрытом кране. Без отступа его будят в обоих случаях.')
    rows(d, [['Кран', 'С отступом', 'Без отступа'],
             ['Закрыт', 'Спит', 'Разбудить'], ['Открыт', 'Разбудить', 'Разбудить']],
         colors=[[3]*3, [0, 2, 1], [0, 1, 1]], step=234)

    d = new('fan', 'Одна клавиша, две записи',
            'После переключения на английский знак вытяжки печатает F. После паузы снова получается знак вытяжки.')
    for i, (when, what) in enumerate([('После 0 и 1', 'F'), ('После паузы', 'Вытяжка')]):
        y = i*118
        d.label_box(0, y, 265, 89, when, COLORS[0])
        d.label_box(348, y, 185, 89, 'Вытяжка', COLORS[3])
        d.label_box(618, y, 188, 89, what, COLORS[2-i])
        for x in (275, 543):
            d.line(x, y+44, x+62, y+44, arrow=True)

    d = new('quartz', 'Что осталось в диспетчерской',
            'На кварце обеих машин одинаковый исходный словарь. Переписка землян с первой машиной сохранилась на её диске.')
    rows(d, [['Компьютер', 'Кварц', 'Уроки землян'],
             ['На базе', '1 ТБ', 'На диске'], ['Перевозной', '1 ТБ', 'Нет']],
         step=249, colors=[[3]*3, [0, 2, 1], [0, 2, None]])

    d = new('clock', 'Две дороги к одним часам',
            'Два места в программе ведут к одним часам. У часов один циферблат и одна пара стрелок.')
    for i in range(2):
        y = i*186
        d.label_box(0, y, 227, 90, f'Место {i+1}', COLORS[i])
        d.line(236, y+45, 422, 100+i*76, arrow=True)
    d.circle(561, 138, 129, BLANK)
    for tick in range(12):
        a = math.radians(30*tick)
        d.line(561+104*math.cos(a), 138+104*math.sin(a),
               561+118*math.cos(a), 138+118*math.sin(a), width=4)
    d.line(561, 138, 561, 42, width=6, color=BLUE)
    d.line(561, 138, 615, 107, width=9, color=BLUE)
    d.circle(561, 138, 7, COLORS[1], width=3)

    d = new('rectangle', 'Когда присвоили восьмёрку',
            'Слева длина изменилась после первого вызова. Справа длины 4, 8, 4, 8 дают замкнутый прямоугольник.')
    for i, lengths in enumerate(((4, 8, 8, 8), (4, 8, 4, 8))):
        x = [0, 475][i]
        n = [8, 4][i]
        grid(d, x, 0, n, 8, 39)
        draw_walk(d, x+[156, 0][i], 0, [(v, 90) for v in lengths], 39, marker=False)
        d.text(x+n*19.5, 380, '  '.join(map(str, lengths)), width=237)

    d = new('three', 'Три шага по четыре клетки',
            'Три поворота по 90° оставляют разрыв. При поворотах по 120° перо возвращается в исходное положение.')
    for i, turn in enumerate((90, 120)):
        x = i*406
        grid(d, x, 0, 4, 4, 70)
        draw_walk(d, x, 0, [(4, turn)]*3, 70, ORANGE if i else BLUE)
        d.text(x+140, 358, f'3 × {turn}°', width=252)

    d = new('check', 'Последнее условие ShapeCheck',
            'При положительной длине и допустимых углах программа принимает 4 × 90° и 3 × 120°. Для 3 × 90° она возвращает 0.')
    rows(d, [['Сторон', 'Поворот', 'Всего', 'Ответ'],
             *[[n, f'{a}°', f'{n*a}°', int(n*a == 360)] for n, a in ((4, 90), (3, 90), (3, 120))]],
         step=190, colors=[[3]*4, [0, 0, 2, 2], [0, 0, 1, 1], [0, 0, 2, 2]])

    d = new('twopens', 'Одно поручение разным перьям',
            'Оба пера проходят по четыре клетки и поворачивают вправо. Начальные положения и направления у них разные.')
    grid(d, 0, 0, 9, 5, 62)
    draw_walk(d, 0, 0, [(4, 90)], 62)
    draw_walk(d, 496, 62, [(0, 90), (4, 90)], 62, ORANGE)
    d.text(279, 386, 'walk(4.0 90)', width=378)

    d = new('diff', 'Разность двух направлений',
            'При переходе с 90° на 90° перо идёт прямо. С 90° на 180° оно поворачивает ещё на 90°.')
    formulas(d, [('90° → 90°', '90° − 90°', '0°'), ('90° → 180°', '180° − 90°', '90°')])

    d = new('buffer', 'Что видно во время перерисовки',
            'Пока в памяти собирается второй кадр с новым отрезком, на экране остаётся первый. При показе меняется весь кадр.')
    for i, (label, n) in enumerate([('На экране', 1), ('В памяти', 2), ('После показа', 2)]):
        x = i*292
        d.text(x+111, -42, label, width=264)
        d.rect(x, 0, 222, 152, BLANK, radius=4, width=3)
        draw_walk(d, x+41, 42, [(1, 0)]*n, 54)
    d.line(524, 76, 573, 76, arrow=True, width=5)

    d = new('retire', 'Что осталось после finish',
            'Обнуляются owner и awaitingPaint. Перо и число сделанных шагов сохраняются, поэтому рисунок можно вывести снова.')
    rows(d, [['Поле', 'До', 'После'], ['owner', 'Адрес', '0'], ['awaitingPaint', '1', '0'],
             ['drawn', 'n', 'n'], ['pen', 'Адрес пера', 'Адрес пера']],
         colors=[[3]*3, [0, 1, None], [0, 1, None], [0, 2, 2], [0, 2, 2]], step=256)

    d = new('bandwidth', 'Сколько бит надо передать',
            'В кадре 73 728 точек по 24 бита. При 32 кадрах в секунду получается 56 623 104 бита за секунду.')
    pixels = 384 * 192
    bits = pixels * 24
    def number(n):
        return f'{n:,}'.replace(',', ' ')
    rows(d, [['Точек в кадре', '384 × 192', number(pixels)],
             ['Бит в кадре', number(pixels)+' × 24', number(bits)],
             ['Бит за секунду', number(bits)+' × 32', number(bits*32)]],
         step=296, colors=[[3, 0, 1], [3, 1, 2], [3, 2, 0]])

    d = new('lag', 'У Рыжего задержка на один кадр',
            'При 64, 128 и 192 шагах Синего у Рыжего 63, 127 и 191 шаг. До конца очередного треугольника ему остаётся 33, 17 и 1 шаг.')
    rows(d, [['Синий', 'Рыжий', 'До конца треугольника'],
             *[[i, i-1, (1-i) % 48] for i in (64, 128, 192)]], step=257, row_height=108,
         colors=[[0, 1, 3]]+[[0, 1, 2]]*3)

def reference_scenes(add, tr):
    def pair(page, key, title, alt):
        return add(page, key, tr(*title), tr(*alt))

    d = pair('operators/basic', 'price', ('Выбор цены', 'Selecting a price'),
             ('При member = 1 берётся 2, при member = 0 берётся 10.',
              'With member = 1 the result is 2. With member = 0 it is 10.'))
    formulas(d, [('member = 1', '1 ? 2 : 10', 2), ('member = 0', '0 ? 2 : 10', 10)])
    d = pair('operators/basic', 'guard', ('Когда выполняется деление', 'When division takes place'),
             ('При d = 0 деление пропускается. При d = 3 частное равно 4, при d = 6 оно равно 2.',
              'A zero divisor skips division. For 3 and 6 the quotients are 4 and 2.'))
    rows(d, [['d', 'd ≠ 0', '12 / d', tr('Ответ', 'Result')],
             [0, 0, '—', 0], [3, 1, 4, 1], [6, 1, 2, 0]], step=164,
         colors=[[3]*4, [0, 1, None, 1], [0, 2, 2, 2], [0, 2, 1, 1]])
    d = pair('operators/pattern', 'match', ('Где цифры занимают всю строку?', 'Which string contains only digits?'),
             ('Поиск находит 7 в первых двух строках. Вся строка совпадает только во втором случае.',
              'The first two strings both contain a 7. Only the second matches in full.'))
    no, yes = tr('Нет', 'No'), tr('Да', 'Yes')
    rows(d, [[tr('Текст', 'Text'), tr('Найдено', 'Found'), tr('Вся строка', 'Full match')],
             ['7x', '7', no], ['7', '7', yes], ['x', '—', no]],
         colors=[[3]*3, [0, 2, 1], [0, 2, 2], [0, None, 1]], step=230)
    d = pair('operators/sys', 'read', ('Нуль и отсутствие поля', 'Zero and a missing field'),
             ('Если count найден, сохраняется его значение, в том числе нуль. Только при отсутствии поля берётся 42.',
              'A present count keeps its value, even zero. Only a missing field yields 42.'))
    rows(d, [['count', 'present', tr('Ответ', 'Result')], [0, 1, 0], [7, 1, 7], ['—', 0, 42]],
         step=197, colors=[[3]*3, [0, 2, 0], [0, 2, 0], [None, 1, 1]])

    d = pair(SEM, 'labels', ('Имена и позиции параметров', 'Parameter names and positions'),
             ('Имена count и text выбирают позиции 1 и 2. Метод видит n = 3 и s = "x".',
              'The names count and text select positions 1 and 2. The method sees n = 3 and s = "x".'))
    for i, (given, pos, local) in enumerate([('text := "x"', 2, 's = "x"'), ('count := 3', 1, 'n = 3')]):
        y, target = 152*i, 152*(pos-1)
        d.label_box(0, y, 223, 84, given, COLORS[i])
        d.line(235, y+42, 412, target+42, arrow=True, color=[BLUE, ORANGE][i])
        d.label_box(423, target, 87, 84, pos, COLORS[i])
        d.line(519, target+42, 594, target+42, arrow=True)
        d.label_box(605, target, 162, 84, local, COLORS[i])

    d = pair(SEM, 'scrambled', ('Запись через view', 'Writing through view'),
             ('В модели x идёт первым. В Scrambled меняется последнее поле x с 4 на 9. Значения 7 и 91 сохраняются.',
              'The model starts with x. In Scrambled the last field x changes from 4 to 9. The values 7 and 91 stay put.'))
    rows(d, [['Scrambled', 'y', 'extra', 'x'], [tr('До', 'Before'), 7, 91, 4],
             [tr('После', 'After'), 7, 91, 9]], step=196,
         colors=[[3, 2, None, 1], [3, 2, None, 1], [3, 2, None, 0]])
    d.text(390, 339, '47 × 100 + 9 × 10 + 7 = 4797', width=690)

    d = pair(SEM, 'conditional', ('Какая ветвь вычисляется?', 'Which branch is evaluated?'),
             ('Условие равно единице. Результат равен 42. Вызова fail нет.',
              'The condition is one. The result is 42. No call to fail takes place.'))
    d.label_box(0, 75, 127, 91, '1', COLORS[0])
    for i, (name, caption) in enumerate([('42', tr('Ответ 42', 'Result 42')),
                                         ('Unselected\\fail()', tr('Пропуск', 'Skipped'))]):
        d.line(138, 120, 251, 45+150*i, arrow=i == 0, dash=i == 1)
        d.label_box(262, 150*i, 288, 90, name, COLORS[2] if not i else BLANK)
        d.text(690, 150*i+46, caption, width=235, middle=True)

    d = pair(GUIDE, 'overlap', ('Сдвиг вправо на одно место', 'Shifting right by one position'),
             ('Из исходного массива берутся сразу четыре значения. Они попадают в позиции с 1 по 4.',
              'Four values from the original array are written to positions 1 through 4.'))
    for i in range(5):
        for y, value in [(0, i), (197, max(0, i-1))]:
            used = i < 4 if y == 0 else i > 0
            d.label_box(i*139, y, 114, 85, value, COLORS[value] if used else BLANK)
        if i < 4:
            d.line(i*139+58, 94, (i+1)*139+58, 187, arrow=True)

    d = pair(GUIDE, 'fill', ('Заполнение среза', 'Filling a slice'),
             ('Значение 7 занимает три позиции. Затем только средний элемент меняется на 8.',
              'The value 7 fills three positions. A second write changes only the middle value to 8.'))
    rows(d, [[tr('Начало', 'Start'), 3, 4, 5], [tr('Срез', 'Slice'), 7, 7, 7], ['[1]', 7, 8, 7]],
         step=157, colors=[[3, 0, 0, 0], [3, 2, 2, 2], [3, 2, 1, 2]])

    d = pair(GUIDE, 'occurrence', ('Три позиции и два объекта', 'Three positions, two objects'),
             ('В позициях 0 и 2 стоит ссылка на Item. Позиция 1 ссылается на Other. Значение обоих полей равно 7.',
              'Positions 0 and 2 refer to Item. Position 1 refers to Other. Both fields hold 7.'))
    for i in range(3):
        y, k = 118*i, i % 2
        d.label_box(0, y, 171, 80, f'fields[{i}]', COLORS[k])
        d.line(182, y+40, 442, (50, 250, 96)[i], arrow=True, color=[BLUE, ORANGE][k])
    for i, obj in enumerate(['Item', 'Other']):
        d.label_box(454, 25+i*173, 297, 98, obj+'\\value = 7', COLORS[i])


def illustrations():
    for lang in ('ru', 'en'):
        pages = {}
        def tr(ru, en):
            return ru if lang == 'ru' else en

        def add(page, key, title, description):
            ident = page.split('/')[-1]+'-'+key
            name = ident+'.'+lang+'.svg'
            if name in pages:
                raise ValueError('Duplicate drawing '+name)
            number = sum(1 for other, _ in pages.values() if other == page)
            d = Drawing(title, description, 'scene', seed=f'{page}:{number+1}',
                        creature_count=2+(sum(map(ord, page))+number) % 6)
            d.minimum_scale = 1
            pages[name] = (page, d)
            return d

        if lang == 'ru':
            book_figures(add)
            book_scenes(add)
        operator_figures(add, tr)
        semantic_figures(add, tr)
        reference_scenes(add, tr)
        for name, (page, drawing) in pages.items():
            document = HTML / (page+'.'+lang+'.md')
            prefix = '../' if '/' in page else ''
            # Escape an empty pair in e.g. [](3)int only in Markdown.
            # In the SVG title the LMX type must keep its original spelling.
            alt = drawing.description.replace('[](', r'\[\](')
            reference = f'![{alt}]({prefix}figures/{name})'
            yield document, DEST/name, reference, drawing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    expected = set()
    if args.write:
        DEST.mkdir(exist_ok=True)
    for document, path, link, drawing in illustrations():
        svg = drawing.finish()
        validate_art_svg(ET.fromstring(svg), path.name)
        if args.write:
            path.write_bytes(svg.encode())
        if path.read_bytes() != svg.encode() or document.read_text().count(link) != 1:
            raise ValueError(f'Check {path.name} and its placement in {document.name}')
        expected.add(path)
    if set(DEST.glob('*.svg')) != expected:
        raise ValueError('An illustration has no matching lesson')
    print(f'{len(expected)} illustrated examples checked')


if __name__ == '__main__':
    main()
