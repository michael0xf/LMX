"""Reproduce the native Commander manual images on Linux using real SDL events.

python3 -B tests/screenshots.py TEST_GUI TREE OUTPUT [SCENARIO ...]

TEST_GUI is an NC_SDL_CHECK build including its libraries. TREE is the kit's
tree/lmx alongside client/lmx. Pillow reads the unscaled SDL canvas. The two
other images, lmx-commander.png and lmx-commander-vertical.png, belong to the
separate Canvas demonstration in validation/temporary.
"""
from argparse import ArgumentParser
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import time
import re
import sys

from PIL import Image

from keyboard_sdl import Sdl, press, tap

NATIVE = Path(__file__).resolve().parents[1]
NETWORK = NATIVE.parents[1] / 'http/network'
sys.path.insert(0, str(NETWORK))
from check_machine import network, policy
from mix_session import KEYS, session, span
from test_keys import commander_client

POSTER = 'ВЕЧЕР ДЖАЗА\nПятница, 18:00\nЗал 2\n\nВход со стороны сада.\nБилеты в кассе театра.'
REPLY = '''message:
    id: "out-42"
    to:
        route: "/reply"
    correlation: "read-42"
    expression:
        result:
            path: "3.17.4.0.2"
            revision: 8
'''
EDITOR = '''Санкт-Петербург
São Paulo
Αθήνα

Проект LMX
    1. Проверить примеры
    2. Собрать архив
    3. Обновить справку
'''


def keys(ui, *events):
    for event in events:
        ui.event(event)


def snapshot(ui, name, *expected):
    for text in expected:
        ui.wait(text, 6)
    ui.event('snapshot')
    path = options.output / f'lmx-commander-{name}.png'
    with Image.open(ui.tmp / 'sdl.bmp') as canvas:
        canvas.convert('RGB').save(path)
    print(path.name, flush=True)


def project(left, right):
    for name in ('Examples', 'Images', 'Slides'):
        (left / name).mkdir()
    for name in ('Notes.txt', 'Project.lmx', 'Reader.lm2'):
        (left / name).write_text(EDITOR)
    with ZipFile(left / 'Project.zip', 'w') as archive:
        for name in ('address.lm2', 'family.lm2', 'reply.lmx', 'request.lmx', 'transport.lmx'):
            text = REPLY if name == 'reply.lmx' else 'message:\n    id: "42"\n'
            (right / name).write_text(text)
            archive.writestr('Project/' + name, text)


def source(left, right):
    # Use the same folders and example sources as the written walkthrough.
    paths = sorted(NATIVE.parent.glob('*.lm*')) + sorted(NATIVE.glob('*.lm*'))
    for path in paths[:44]:
        (left / path.name).write_bytes(path.read_bytes())
    for name in ('address.lm2', 'admission.lm2', 'failure.lmx', 'owner.lmx', 'reply.lmx',
                 'request.lmx', 'transport.lmx'):
        (right / name).write_text(REPLY if name == 'reply.lmx' else 'message:\n    id: "42"\n')


@contextmanager
def window(setup=project, **env):
    with TemporaryDirectory(prefix='LMX-') as name:
        root = Path(name)
        if setup is source:
            env.update(LMX_LEFT='MIX', LMX_RIGHT='LMX')
        left = root / env.get('LMX_LEFT', 'Left')
        right = root / env.get('LMX_RIGHT', 'Right')
        left.mkdir()
        right.mkdir()
        setup(left, right)
        if env.get('startup'):
            for folder in ('Desktop', 'Documents', 'Downloads', 'Music', 'Pictures', 'Videos'):
                (root / folder).mkdir()
            mounts = root / 'sdl.mountinfo'
            mounts.write_text('1 0 8:1 / / rw - ext4 /dev/sda rw\n'
                              '2 1 8:2 / /media/USB rw - vfat /dev/sdb rw\n')
            env['LMX_SDL_MOUNTINFO'] = str(mounts)
        ui = Sdl(str(options.test_gui), root, LMX_SDL_HIDPI='1', SDL_AUDIO_DRIVER='dummy',
                 XKB_DEFAULT_LAYOUT='us', **env)
        try:
            ui.wait('Panel', 30)
            yield ui
        except BaseException:
            if ui.app.poll() is None:
                print(ui.frame(), file=sys.stderr)
            raise
        finally:
            ui.close()


def choose(ui, caption):
    ui.event('Alt+Y')
    ui.wait('Приложения', 6)
    select(ui, ui.tmp / 'data/app', caption + '.link')
    ui.event('Return')


def select(ui, folder, name):
    names = sorted(p.name for p in folder.iterdir() if p.is_dir())
    names += sorted(p.name for p in folder.iterdir() if p.is_file())
    keys(ui, 'Home', *['Down'] * (names.index(name) + 1))


def startup():
    with window(startup=True, LMX_SDL_TEST_FONT='16') as ui:
        ui.event('resize 1440 1000')
        snapshot(ui, 'start', 'Калькулятор', 'app', 'Documents', '/media/USB')


def desktop():
    with window() as ui:
        ui.event('Down')
        snapshot(ui, 'first', 'Examples', 'reply.lmx')
        select(ui, ui.tmp / 'Left', 'Project.zip')
        choose(ui, 'Архивы ZIP')
        snapshot(ui, 'archives', 'Project/reply.lmx')
    with window() as ui:
        keys(ui, 'Tab')
        select(ui, ui.tmp / 'Right', 'reply.lmx')
        ui.event('F3')
        ui.wait('revision', 3)
        tap(ui, 'Поиск')
        ui.send('revision\r')
        snapshot(ui, 'preview', 'revision: 8', 'reply.lmx')


def files():
    def example(left, right):
        source(left, right)
        (right / 'Пример сообщения с подтверждением доставки.lmx').write_text(REPLY, encoding='utf-8')
    with window(example, LMX_LEFT='MIX', LMX_RIGHT='LMX') as ui:
        left = ui.tmp / 'MIX'
        select(ui, left, 'layout.lmx')
        snapshot(ui, 'files', 'layout.lmx', 'reply.lmx')
        ui.event('Shift+Fα')
        snapshot(ui, 'actions', 'Действия', 'Копировать путь')
        ui.event('Escape')
        for name in ('layout.lmx', 'menus.lmx', 'playlist.lm2'):
            select(ui, left, name)
            ui.event('Insert')
        snapshot(ui, 'marked', 'playlist.lm2')
        ui.event('F3')
        tap(ui, '[+]')
        snapshot(ui, 'selection', 'Выделения', 'playlist.lm2')
        tap(ui, '[−]')
        ui.event('Escape')
        snapshot(ui, 'history', 'Выделения', 'layout.lmx')
        ui.event('portrait')
        snapshot(ui, 'portrait', 'layout.lmx', 'reply.lmx')


def nested():
    with window() as ui:
        ui.event('resize 1080 710')
        for side in range(2):
            keys(ui, 'F2', 'Home', 'Down', 'Return')
            ui.wait('Вложенная рабочая область', 4, occurrences=side + 1)
            ui.event('Tab')
        keys(ui, 'Down', 'Down', 'Return', 'Ctrl+O', 'Return')
        ui.wait('[exit 0]', 6)
        ui.event('Escape')
        frame = ui.frame()
        assert frame.count('[exit 0]') == 1 and frame.count('Черновик') == 1, frame
        snapshot(ui, 'nested', 'Микс', 'Черновик', 'Продолжение')


def apps():
    with window() as ui:
        ui.event('resize 1440 1000')
        choose(ui, 'Блокнот')
        keys(ui, 'Return', 'text Сверить имена файлов', 'Return', 'Down',
             'Return', 'text Собрать Project.zip', 'Return')
        snapshot(ui, 'notes', 'Сверить имена', 'Собрать Project.zip')
    with window(source) as ui:
        ui.event('Alt+Y')
        snapshot(ui, 'tools', 'Приложения', 'LMX Math')
        folder = ui.tmp / 'data/app'
        largest = max((d for d in folder.iterdir() if d.is_dir()), key=lambda d: len(list(d.iterdir())))
        select(ui, folder, largest.name)
        ui.event('Return')
        snapshot(ui, 'apps', 'Приложения', '.link')


def calculator():
    with window(source) as ui:
        ui.event('Tab')
        choose(ui, 'Калькулятор')
        ui.wait('Calculator.lmx', 5)
        ui.send('price := 120\rdelivery := 80\r(price + delivery) * 1.15\r')
        ui.wait('230', 6)
        ui.event('Alt+K')
        snapshot(ui, 'calculator', '230', 'delivery := 80', 'Calculator.lmx')
        press(ui, 'US')
        snapshot(ui, 'calculator-keyboard', '230', 'delivery := 80', 'Calculator.lmx')
        ui.event('Alt+K')
        ui.wait('Calculator.lmx', 5)


def math_app():
    with window(LMX_SDL_TEST_FONT='16') as ui:
        ui.event('resize 1100 1060')
        choose(ui, 'LMX Math')
        ui.wait('Math.lmx', 6)
        tap(ui, 'Примеры')
        tap(ui, 'Спираль квадратов')
        snapshot(ui, 'math-half', 'Math.lmx', 'α :double 4.0', '96 квадратов')
        ui.event('F3')
        snapshot(ui, 'math', 'Math.lmx', 'q :double 0.969', '[−]', '96 квадратов')
        ui.event('Fβ')
        snapshot(ui, 'math-menu', 'Парабола', 'Гармониограф', 'Клиффорд', 'Фигуры Хладни')
        keys(ui, 'Escape', 'F3', 'Escape')


def player():
    def tracks(left, right):
        # 30 seconds of silent MPEG-1 Layer III frames, as in background_mp3.py.
        silent = (bytes.fromhex('fffb10c4') + bytes(100)) * round(44100 * 30 / 1152)
        for hz in (440, 660, 880):
            (right / f'{hz} Гц.mp3').write_bytes(silent)
    with window(tracks) as ui:
        ui.event('Alt+Y')
        ui.event('Tab')
        choose(ui, 'MP3-плеер')
        ui.wait('Enter Play', 4)
        ui.event('Return')
        ui.wait('0:12/0:30', 18)
        snapshot(ui, 'player', '440 Гц.mp3', '0:12/0:30')


def keyboard():
    with window() as ui:
        ui.event('layouts ru pt')
        select(ui, ui.tmp / 'Left', 'Notes.txt')
        keys(ui, 'F4', 'F3', 'Alt+K')
        ui.wait('Санкт-Петербург', 5)
        press(ui, 'US', 'RU')
        snapshot(ui, 'keyboard-wide')
        ui.event('portrait')
        snapshot(ui, 'keyboard')
        for name, labels in [('us', ['US']), ('el', ['αΩ']), ('pt', ['RU', 'RU', '~']),
                             ('accent', ['⌫', '´']), ('altgr', ['⌫', 'US', 'RU', 'Á']),
                             ('fn', ['Á', 'Fn']), ('symbols', ['Fn', '#+=']), ('symbols-more', ['…'])]:
            press(ui, *labels)
            snapshot(ui, 'keyboard-' + name)
        press(ui, 'ƒx', 'sin', 'rad', '3', '0', ')', ')', '↵')
        snapshot(ui, 'keyboard-fx', 'sin(toRadians(30))')
        press(ui, 'F2')
        tap(ui, 'Y Confirm')
        ui.wait('Saved', 6)

    # Open Klava on the right, then move it to the expanded file panel
    # on the left. Rotate with an unfinished command in the top row.
    with window() as ui:
        (ui.tmp / 'Left' / 'Пример сообщения с подтверждением доставки.lmx').write_text(REPLY)
        keys(ui, 'resize 760 480', 'layouts ru pt', 'Ctrl+R')
        select(ui, ui.tmp / 'Left', 'Notes.txt')
        title = ui.wait('[+]', 5, occurrences=2).splitlines()[4]
        ui.event(f'tap {title.rindex("[+]") + 1} 4')
        ui.event('Alt+K')
        press(ui, 'US', '⇄', 'e', 'c', 'h', 'o', '␣', '⇪', 'L', 'M', 'X', '⇪')
        for name in ('keyboard-wide-flip', 'keyboard-side-flip'):
            if name == 'keyboard-side-flip':
                tap(ui, '↻')
                # Fill the portrait display after the dummy desktop has
                # constrained the rotated window to its monitor height.
                keys(ui, 'portrait', 'inner 1 17')
            frame = ui.wait('> echo LMX', 5)
            assert frame.splitlines()[0].lstrip() == '> echo LMX', frame
            snapshot(ui, name, 'Notes.txt', '[−]', '↻')


def start(ui, command):
    ui.send(f'terminal: "{command}"\r')
    ui.wait(command, 4)


def panes():
    with window() as ui:
        ui.event('layouts ru pt')
        start(ui, 'cat -n')
        ui.send('São Paulo\rFlorianópolis\rAçores\r')
        ui.wait('Açores', 5, occurrences=2)
        ui.event('Tab')
        start(ui, 'cat')
        ui.send('Москва\rАфины\rСанкт-Петербург')
        ui.wait('Санкт-Петербург', 5)
        ui.event('Alt+K')
        press(ui, 'US', 'RU')
        snapshot(ui, 'terminal-panes', 'São Paulo', 'Санкт-Петербург')
        ui.event('portrait')
        snapshot(ui, 'terminal-portrait')
        press(ui, '⇄')
        snapshot(ui, 'terminal-flip', 'São Paulo', 'Санкт-Петербург', '[+]')
        press(ui, '⇄')
        ui.wait('Санкт-Петербург', 5)
        ui.event('Alt+Return')
        snapshot(ui, 'terminal-full')
    with window() as ui:
        keys(ui, 'portrait', 'layouts ru pt', 'Ctrl+O')
        ui.send('echo LMX\r')
        ui.wait('[exit 0]', 5)
        # Leave more room for the terminal, then move Klava into the
        # narrower file pane without releasing the custom divider position.
        ui.event('Alt+K')
        press(ui, 'US', 'RU')

        def keypad():
            # Wait for the focus glide before comparing screen coordinates.
            time.sleep(0.35)
            ui.event('keybounds')
            return tuple(map(int, (ui.tmp / 'sdl.bounds').read_text().split()[:4]))

        initial = keypad()
        ui.event('divider hold 48')
        wide = keypad()
        assert wide[0] == 0 and wide[2] > initial[2], (initial, wide)
        ui.event('divider release 48')
        press(ui, '⇄')
        x, y, width, height = keypad()
        assert x > 0 and width < initial[2], (initial, (x, y, width, height))
        snapshot(ui, 'keyboard-side', 'echo LMX', 'reply.lmx')
        press(ui, '⇄')
        assert keypad() == wide
        press(ui, '⇄')
        assert keypad() == (x, y, width, height)


def processes():
    with window() as ui:
        ui.event('resize 1440 760')
        select(ui, ui.tmp / 'Left', 'Notes.txt')
        ui.event('F4')
        ui.wait('Санкт-Петербург', 5)
        choose(ui, 'Калькулятор')
        ui.wait('Calculator.lmx', 5)
        ui.send('25 * 4')
        ui.wait('100.00', 6)
        ui.event('Alt+T')
        snapshot(ui, 'processes', 'Калькулятор', 'Notes.txt', 'PID ', 'Esc Back')


def connections():
    with window() as ui:
        ui.event('resize 1600 760')
        ui.send('application: "DATABASES"\r')
        frame = ui.wait('SQLite Demo', 8)
        snapshot(ui, 'connections', 'SQLite Demo', 'Ins Создать')
        tap(ui, 'SQLite Demo')
        snapshot(ui, 'tables', 'Books', 'Sales', 'Stock', 'sqlite_sequence')
        tap(ui, 'Books')
        snapshot(ui, 'books', 'Евгений Онегин', 'Дон Кихот')
        # The kit supplies both catalogues. A standalone test build may
        # have just the compiler's database or no catalogue at all.
        if 'Ядро LMX' in frame:
            tap(ui, '⌫ Таблицы')
            tap(ui, '⌫ Соединения')
            tap(ui, 'Ядро LMX')
            snapshot(ui, 'catalogue', 'kernel_call', 'walk_recipe')
    with window() as ui:
        ui.event('resize 1440 760')
        choose(ui, 'Права')
        ui.wait('F7 Назначить роль', 6)
        ui.event('F7')
        ui.wait('Предел роли', 6)
        ui.send('window\tkernel_call\talice\treader')
        snapshot(ui, 'roles', 'alice', 'kernel_call', 'Предел роли')
        ui.event('Escape')
        ui.wait('F7 Назначить роль', 6)


def terminal():
    with window(source) as ui:
        keys(ui, 'Tab')
        ui.send('ls\r')
        ui.wait('[exit 0]', 6)
        ui.event('Ctrl+O')
        ui.send('echo LMX')
        snapshot(ui, 'command-line', 'echo LMX', 'reply.lmx')
        ui.event('Ctrl+O')
        snapshot(ui, 'terminal', '[exit 0]', 'echo LMX')
    with window(source) as ui:
        keys(ui, 'Alt+B', 'Tab', 'Alt+B')
        start(ui, 'cat')
        ui.event('Alt+T')
        snapshot(ui, 'bookmarks', 'cat', '★', 'PID ')
    with window() as ui:
        start(ui, 'cat -n')
        ui.event('Alt+Return')
        ui.send('LMX Commander\rHello, LMX!\r')
        ui.wait('Hello, LMX!', 4, occurrences=2)
        snapshot(ui, 'child', 'LMX Commander', 'cat -n')


def remote():
    with TemporaryDirectory() as name, network(options.tree, Path(name)) as (share, doc, env):
        policy(doc, 'see read')
        (share / 'afisha.txt').write_text(POSTER.replace('Зал 2', 'Зал 3').replace('сада', 'набережной'))
        for file in ('tickets.csv', 'contacts.txt', 'expenses.csv', 'venue.lmx', 'program.txt'):
            (share / file).touch()
        with window(**env) as ui:
            keys(ui, 'Alt+F2', 'End', 'Return')
            ui.wait('desk:/', 6)
            frame = ui.wait('afisha.txt', 5).splitlines()
            index = int(re.search(r'(\d+)\s+afisha\.txt', '\n'.join(frame)).group(1))
            keys(ui, 'Home', *['Down'] * (index - 1), 'F3')
            snapshot(ui, 'remote', 'ВЕЧЕР ДЖАЗА', 'desk:/', 'Зал 3')


def mix():
    with session(options.tree, LMX_WWM_ROLES='alice=edit,bob=edit,agent=suggest') as s:
        s.request('root', 'create', profile='text', text=POSTER)
        config = dict(LMX_SDL_COLS='120', LMX_TREE_CLIENT=commander_client(options.tree), LMX_WWM_LOCAL='1',
                      LMX_TREE_IP='127.0.0.1', LMX_TREE_PORT=str(s.port))
        with window(**config, LMX_TREE_TOKEN=KEYS['alice']) as ui:
            ui.event('resize 1240 760')
            ui.event('Alt+N')
            ui.wait('[document]', 6)
            ui.event('F4')
            ui.wait('ВЕЧЕР ДЖАЗА', 6)
            tap(ui, '[+]')
            with window(**config, LMX_TREE_TOKEN=KEYS['bob']) as bob:
                bob.event('Alt+N')
                bob.wait('[document]', 6)
                bob.event('F4')
                bob.wait('ВЕЧЕР ДЖАЗА', 6)
                keys(ui, 'Down', 'End', 'Left', 'Left', 'Left', 'Backspace', 'text 9')
                keys(bob, 'Down', 'Down', 'End', 'Backspace', 'text 3', 'F2')
                bob.wait('Saved', 6)
                ui.event('F2')
                snapshot(ui, 'mix-compare', 'Before', 'Owner', '19:00', 'Зал 3')
                keys(ui, 'F5', 'F2')
                ui.wait('Saved', 6)
                merged = POSTER.replace('18:00', '19:00').replace('Зал 2', 'Зал 3')
                s.request('agent', 'propose', path='0', baseRevision=2, **span(merged, 'сада'),
                          text='набережной')
                snapshot(ui, 'mix-offer', 'Proposal agent', 'набережной', 'Зал 3')
                # Bob confirms the suggestion, so Alice can undo just her
                # own change of time while keeping both other corrections.
                bob.wait('Proposal agent', 6)
                bob.event('F7')
                bob.wait('Accepted', 6)
                ui.wait('Вход со стороны набережной.', 6)
                ui.event('Ctrl+Z')
                snapshot(ui, 'mix-undo', '18:00', 'набережной', 'Зал 3', 'Undone')
                bob.event('Escape')
            ui.event('Escape')


def reader():
    def prepare(left, right):
        # A real multi-page file with complete rows in both columns.
        (left / 'Keys.txt').write_text(
            'LMX Commander\n\nФайлы\n\nF3   Просмотр\nF4   Редактор\nF5   Копировать\n'
            'F6   Переместить\nF7   Новая папка\nF8   Удалить\n\n'
            'Панели\n\nTab   Переход\nCtrl+U   Обмен\nCtrl+O   Терминал\n'
            'Ctrl+R   Обновить\n\nМеню\n\nF1   Справка\nF2   Пользователь\nF9   Верхнее меню\n'
            'Alt+Y   Приложения\nAlt+T   Процессы\nAlt+B   В закладки\nAlt+M   Выделения\n'
            'Alt+K   Клава\n\nНавигация\n\n↑ ↓   Перемещение\nHome   В начало\nEnd   В конец\n'
            'PgUp   Назад\nPgDn   Вперёд\n\nРабочая область\n\nCtrl+Tab   Далее\nCtrl+Shift+Tab   Назад\n'
            'Enter   Выбрать\nEsc   Закрыть\n\nДокументы\n\nCtrl+G   Поиск\n'
            'Alt+N   Документы\nCtrl+Z   Отменить\nCtrl+Y   Повторить\n')
        project(right, left)
    with window(prepare, LMX_SDL_TEST_FONT='16') as ui:
        ui.event('resize 1100 990')
        tap(ui, 'Keys.txt')
        snapshot(ui, 'reader', 'LMX Commander', 'Файлы', 'Панели', 'Меню')


def ide():
    def prepare(left, right):
        (left / 'Price.lmx').write_text(
            'Order:\n    count :int\n    price :double\n    return: double\n'
            '    total:\n        return: count * price\n\nreturn: Order\\total(3 120.0)\n')
        for name in ('Examples', 'Images', 'Slides'):
            (right / name).mkdir()
        (right / 'Price.lmx').write_bytes((left / 'Price.lmx').read_bytes())
    with window(prepare) as ui:
        ui.event('Down')
        choose(ui, 'LMX IDE')
        snapshot(ui, 'ide', 'F2 Save', 'F5 Check', 'Order:')


SCENARIOS = (reader, ide, startup, desktop, files, nested, apps, calculator, math_app, player, keyboard, panes, processes, connections, terminal, remote, mix)
if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('test_gui', type=lambda s: Path(s).resolve(strict=True))
    parser.add_argument('tree', type=lambda s: Path(s).resolve(strict=True))
    parser.add_argument('output', type=Path)
    parser.add_argument('scenarios', nargs='*', help=' '.join(s.__name__ for s in SCENARIOS))
    options = parser.parse_args()
    options.output.mkdir(parents=True, exist_ok=True)
    cases = {s.__name__: s for s in SCENARIOS}
    for scenario in options.scenarios or cases:
        cases[scenario]()
