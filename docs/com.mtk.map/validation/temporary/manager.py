# TEMPORARY — временная обвязка для проверки черновика Mix.
"""Provider harness for the MixaManager draft. No shell and no disk mutations."""
from dataclasses import dataclass, field
from pathlib import Path
import re
import document as doc
import shlex
import unicodedata

MOVE = {'UP': 1, 'DOWN': 2, 'PGUP': 3, 'PGDN': 4, 'HOME': 5, 'END': 6,
        'WHEELUP': 7, 'WHEELDOWN': 8, 'RESIZE': 9}
EDIT = {'LEFT': 1, 'RIGHT': 2, 'HOME': 3, 'END': 4, 'BACKSPACE': 5, 'DELETE': 6}
ACTIONS = {5: 'Копировать', 6: 'Переместить', 7: 'Новый каталог', 8: 'Удалить'}
MAX_TEXT = 1024 * 1024


def lines(text):
    # LF terminates an item. A final LF does not invent an extra paragraph.
    if not text:
        return []
    result = text.split('\n')
    for i in range(len(result) - 1):
        result[i] = result[i].removesuffix('\r')
    if result[-1] == '':
        result.pop()
    return result


def printable(text):
    return ''.join(ch if ch.isprintable() else '�' for ch in text.expandtabs(4))


def cells(ch):
    if unicodedata.combining(ch):
        return 0
    return 2 if unicodedata.east_asian_width(ch) in ('W', 'F') else 1


@dataclass
class Item:
    key: object
    caption: str
    payload: object = None
    action: str = ''
    detail: str = ''
    selectable: bool = False
    marked: bool = False
    kind: str = 'text'
    target: str = ''


@dataclass
class Page:
    title: str
    items: list
    folder: Path | None = None
    raw: bytes = b''
    source: object = None
    menu: bool = False
    label: str = ''
    query: str = ''
    match: tuple | None = None
    edge: object = None
    focus: int = 0
    top: int = 0
    offset: int = 0
    revision: int = 0
    editor: object = None

    @property
    def current(self):
        return self.items[self.focus] if 0 <= self.focus < len(self.items) else None

    def move(self, engine, height, key=0):
        ok, self.focus, self.top = engine.run(2, len(self.items), height, self.focus, self.top, key)
        if not ok:
            raise ValueError('invalid geometry')


def directory(path, root=None):
    path = path.resolve(strict=True)
    entries = sorted(path.iterdir(), key=lambda p: (not p.is_dir(), p.name.casefold(), p.name))
    items = [] if path.parent == path or path == root else [Item(path.parent, '..', path.parent, 'dir')]
    for p in entries:
        is_dir = p.is_dir()
        items.append(Item(p, p.name + ('/' if is_dir else ''), p, 'dir' if is_dir else 'view',
                          selectable=True))
    return Page(str(path), items, path)


def paragraphs(title, text):
    return Page(title, [Item(i, line, (i, line), 'quote') for i, line in enumerate(lines(text))])


def listing(path):
    if not path.is_file():
        raise ValueError('Нужен обычный файл')
    with path.open('rb') as f:
        data = f.read(MAX_TEXT + 1)
    if len(data) > MAX_TEXT or b'\0' in data:
        raise ValueError('Просмотр только текста до 1 МиБ')
    return paragraphs(path.name, data.decode('utf-8-sig'))


@dataclass
class Console:
    log: list = field(default_factory=lambda: ['MixaManager   ·   F1 помощь   ·   Ctrl+O терминал'])
    text: str = ''
    pos: int = 0

    def edit(self, engine, key):
        if key not in EDIT and (len(key) != 1 or not key.isprintable()):
            return
        op = EDIT.get(key, 7)
        i = self.pos
        self.pos, = engine.run(5, i, len(self.text), op)
        if op == 5:
            self.text = self.text[:self.pos] + self.text[i:]
        elif op == 6:
            self.text = self.text[:i] + self.text[i + 1:]
        elif op == 7:
            self.text = self.text[:i] + key + self.text[i:]

    def display(self, engine, width, height, shown):
        # Keep one line model. A wide character at the right margin starts on
        # the next physical line. A caret exactly at a wrap starts a new line.
        buf = []
        def wrap(text, cursor=None):
            row, x, mark = '', 0, None
            for i, ch in enumerate(printable(text)):
                size = cells(ch)
                if x + size > width:
                    buf.append(row)
                    row, x = '', 0
                if i == cursor:
                    mark = len(buf), x
                row += ch
                x += size
                if x == width:
                    buf.append(row)
                    row, x = '', 0
            if mark is None:
                mark = len(buf), x
            if row or not text or cursor is not None:
                buf.append(row)
            return mark
        for line in self.log[-height:]:
            wrap(line)
        first = len(buf)
        row, col = wrap('> ' + self.text, 2 + self.pos)
        top = max(0, min(row, len(buf) - height))
        physical, painted, column = engine.run(4, first - top, (row - first) * width + col,
                                                width, height, shown)
        return buf[top:top + height], physical, painted, column


@dataclass(frozen=True)
class Plan:
    operation: int
    paths: tuple
    destination: Path
    revision: int
    other_revision: int


@dataclass
class Trail:
    entries: list
    at: int = 0


def matches(page, query):
    if query:
        regex = re.compile(re.escape(query), re.IGNORECASE)
        for i, item in enumerate(page.items):
            for hit in regex.finditer(item.caption):
                yield i, hit.start()


class Manager:
    @classmethod
    def load(cls, engine, left, right, root=None, source='layout.lmx'):
        # The host supplies only named resources. The document instantiates
        # all controls, including the outermost workspace.
        inputs = {'left': left, 'right': right}
        layout = doc.decode(engine, (doc.DRAFT / source).read_bytes())

        def mount(data):
            instance = cls()
            instance.root = root.resolve() if root else None

            def panel(part):
                if 'source' in part:
                    path = instance.checked(inputs[part['source']])
                    return doc.publish(engine, directory(path, instance.root))
                return doc.from_data(engine, part)
            instance.init(engine, [panel(data[k]) for k in ('left', 'right')], data)
            # Only the entry document can name a host resource. Its optional
            # initial path uses stable menu keys and filenames, never offsets.
            for side, field in enumerate(('left', 'right')):
                part = data[field]
                instance.side = side
                if 'menu' in part:
                    instance.menu(part['menu'])
                pick = part.get('select', part.get('open'))
                if pick:
                    page = instance.page
                    for i, item in enumerate(page.items):
                        if (item.key if page.menu else item.caption) == pick:
                            page.focus = i
                            instance.activate(item)
                            break
                if 'find' in part:
                    instance.find(part['find'])
            instance.side = 0
            return instance

        page = doc.from_data(engine, layout, mount)
        workspaces = {i.key: i.payload for i in page.items if i.kind == 'workspace'}
        for i in page.items:
            if i.kind == 'buttons' and i.target in workspaces and i.key == 'menu':
                workspaces[i.target].upper = i.payload
        return page

    @classmethod
    def embedded(cls, engine, data):
        child = cls()
        child.root = None
        def inline(part):
            if 'source' in part:
                # A resource name in a document read from a file is only data.
                # Mount the nested workspace without borrowing live directories.
                return doc.publish(engine, paragraphs(part['source'], 'Источник не подключён'))
            return doc.from_data(engine, part)
        child.init(engine, [inline(data[k]) for k in ('left', 'right')], data)
        return child

    def init(self, engine, pages, data):
        self.engine, self.pages = engine, pages
        self.upper = []
        self.style = data.get('font', {})
        self.terminal_style = data['terminal'].get('font', {})
        self.trails = [Trail([p]) for p in pages]
        line = data['terminal']['line']
        self.console = Console(text=line, pos=len(line))
        self.side, self.shown = 0, 1
        self.running = True
        self.outbox = []
        self.pending = ''
        self.serial = 0
        self.resize(12)

    @property
    def page(self):
        return self.pages[self.side]

    @property
    def trail(self):
        return self.trails[self.side]

    def checked(self, target):
        path = target.resolve(strict=True)
        if self.root and not path.is_relative_to(self.root):
            raise ValueError('За пределами примера')
        return path

    def resize(self, height):
        self.height = max(1, height)
        for p in self.pages:
            p.move(self.engine, self.height, 9)

    def base(self, side):
        trail = self.trails[side]
        return next((p for p in reversed(trail.entries[:trail.at + 1]) if p.folder), None)

    def context(self):
        return next((p for p in reversed(self.trail.entries[:self.trail.at + 1]) if not p.menu), self.page)

    def visit(self, index, page=None):
        t = self.trail
        following = page is not None
        same = following and t.at + 1 < len(t.entries) and t.entries[t.at + 1].edge == page.edge
        pos, = self.engine.run(11, t.at, len(t.entries), index, same, following)
        if pos < 0:
            pos = -pos - 1
            t.entries[pos:] = [page]
        t.at = pos
        self.pages[self.side] = t.entries[pos]
        self.page.move(self.engine, self.height, 0)

    def push(self, page):
        if not page.raw and page.source is None:
            page = doc.publish(self.engine, page)
        page.label = self.pending or page.title
        self.pending = ''
        current = self.page.current
        # Re-entering an identical transition reuses the stored viewport.
        # A new local edit or plan must not silently rebind an old handle.
        page.edge = (page.label, page.raw, current.key if current else None,
                     tuple(i.payload for i in page.items if i.action == 'commit'))
        page.move(self.engine, self.height, 0)
        self.visit(0, page)

    def back(self):
        self.visit(self.trail.at - 1)

    def forward(self):
        self.visit(self.trail.at + 1)

    def change(self, target, refresh=False):
        old = self.base(self.side)
        if old is None:
            return
        new = directory(self.checked(target), self.root)
        self.serial += 1
        new.revision = self.serial if refresh else 0
        new = doc.publish(self.engine, new)
        if refresh:
            marks = {i.key for i in old.items if i.marked}
            for item in new.items:
                item.marked = item.selectable and item.key in marks
            new.top, new.focus = old.top, old.focus
            if old.current:
                new.focus = next((i for i, row in enumerate(new.items) if row.key == old.current.key), old.focus)
        elif old.folder.parent == new.folder:
            new.focus = next((i for i, row in enumerate(new.items) if row.payload == old.folder), 0)
        new.move(self.engine, self.height, 9)
        if refresh and self.page is old:
            new.edge = old.edge
            self.trail.entries[self.trail.at] = self.pages[self.side] = new
        else:
            self.push(new)

    def scroll(self, key):
        p = self.page
        p.top, = self.engine.run(12, len(p.items), self.height, p.top, key)

    def find(self, needle, direction=1):
        p = self.page
        hits = list(matches(p, needle))
        last = -1
        if p.query == needle and p.match in hits and p.top <= p.match[0] < p.top + self.height:
            last = hits.index(p.match)
        elif direction > 0:
            last = sum(i < p.top for i, _ in hits) - 1
        else:
            last = sum(i < p.top + self.height for i, _ in hits)
        p.query = needle
        index, = self.engine.run(13, len(hits), last, direction)
        p.match = hits[index] if index >= 0 else None
        if p.match:
            p.focus, p.offset = p.match[0], max(0, p.match[1] - 12)
            p.move(self.engine, self.height, 9)

    def find_all(self, needle):
        if not needle:
            return
        self.page.query = needle
        rows = []
        for side, t in enumerate(self.trails):
            for index, p in enumerate(t.entries):
                for i, start in matches(p, needle):
                    rows.append(Item(len(rows), p.items[i].caption,
                                     (p, i, start, needle), 'hit',
                                     f'{side + 1}.{index + 1} · {p.title} · {i + 1}'))
        self.push(Page('Все открытые документы · ' + needle, rows))

    def open_file(self, path):
        path = self.checked(path)
        if path.suffix == '.lmx' and path.is_file() and path.stat().st_size <= MAX_TEXT:
            raw = path.read_bytes()
            if raw.lstrip().startswith(b'document:'):
                try:
                    self.push(doc.external(self.engine, raw))
                    return
                except (ValueError, KeyError, TypeError, IndexError, AttributeError, SyntaxError):
                    pass
        self.push(listing(path))

    def menu(self, key):
        if key in ('LEFTMENU', 'RIGHTMENU'):
            self.side = int(key == 'RIGHTMENU')
        choices = {
            'F9': ('Меню', self.upper or [('FILES', 'Files'), ('COMMANDS', 'Commands')]),
            'F2': ('Меню пользователя', [('F1', 'Справка'), ('SAMPLE', 'Вложенный документ'),
                                        ('F3', 'Просмотр'), ('F4', 'Правка строки')]),
            'LEFTMENU': ('Left', [('REFRESH', 'Обновить'), ('SAMPLE', 'Вложенный документ')]),
            'RIGHTMENU': ('Right', [('REFRESH', 'Обновить'), ('SAMPLE', 'Вложенный документ')]),
            'FILES': ('Files', [('F3', 'Просмотр'), ('F4', 'Правка строки')] +
                      [('F' + str(i), label) for i, label in ACTIONS.items()]),
            'COMMANDS': ('Commands', [('F2', 'Меню пользователя'), ('SAMPLE', 'Вложенный документ'),
                                      ('F1', 'Справка')]),
            'OPTIONS': ('Options', [('KEYS', 'Клавиши'), ('FONT', 'Шрифт')])
        }
        title, entries = choices[key]
        self.push(Page(title, [Item(k, label, k, 'key', k) for k, label in entries], menu=True))

    def plan(self, op, leaf=None):
        p, other = self.base(self.side), self.base(1 - self.side)
        if not p or not other:
            return
        names = tuple(item.payload for item in p.items if item.marked)
        if op == 7:
            if leaf is None:
                self.input_page('Имя каталога', '', 'mkdir', None)
                return
            if not leaf or leaf in ('.', '..') or '/' in leaf or '\\' in leaf:
                raise ValueError('Нужно одно имя каталога')
            names = (p.folder / leaf,)
        elif not names and p.current and p.current.selectable:
            names = (p.current.payload,)
        if not names or self.engine.run(6, op, 1, 1, 0) != (1,):
            return
        plan = Plan(op, names, other.folder, p.revision, other.revision)
        items = [Item('cancel', 'Отмена', action='back'), Item('send', 'Записать в план', plan, 'commit')]
        if op in (5, 6):
            items.append(Item('dest', 'Куда', other.folder, detail=str(other.folder)))
        items.extend(Item(f, str(f), f) for f in names)
        self.push(Page(ACTIONS[op] + ' · без записи на диск', items))

    def input_page(self, title, text, operation, payload):
        box = Console(log=[], text=text, pos=len(text))
        page = Page(title, [Item('field', '', payload, operation), Item('cancel', 'Отмена', action='back')],
                    editor=box)
        self.push(page)
        self.edit_field('')

    def edit_field(self, key):
        box = self.page.editor
        box.edit(self.engine, key)
        self.page.items[0].caption = box.text[:box.pos] + '│' + box.text[box.pos:]
        self.page.raw = doc.document(self.page)

    def activate(self, item):
        if not item:
            return
        act, data = item.action, item.payload
        if act == 'back':
            self.back()
        elif act == 'dir':
            self.change(data)
        elif act == 'view':
            self.open_file(data)
        elif act == 'quote':
            self.console.text = printable(data[1])
            self.console.pos = len(self.console.text)
        elif act == 'key':
            self.pending = item.caption
            before = self.page
            try:
                self.press(data)
                if self.page is before:
                    self.push(paragraphs(item.caption, 'Для этого действия выберите подходящую строку.'))
            finally:
                self.pending = ''
        elif act == 'hit':
            original, index, start, query = data
            # Open a view of the result on this side, even if found on the other.
            if original.source is not None:
                self.push(doc.from_data(self.engine, original.source))
            else:
                self.push(doc.publish(self.engine, original))
            p = self.page
            p.focus, p.offset = index, max(0, start - 12)
            p.match, p.query = (index, start), query
            p.move(self.engine, self.height, 9)
        elif act == 'mkdir':
            text = self.page.editor.text
            self.plan(7, text)
        elif act == 'save':
            text = self.page.editor.text
            self.back()
            while self.page.menu and self.trail.at:
                self.back()
            data.caption = text
            data.payload = data.key, text
            data.detail = 'изменено в памяти'
            self.page.revision += 1
            self.page.raw = doc.document(self.page)
        elif act == 'commit':
            here, there = self.base(self.side), self.base(1 - self.side)
            fresh = (here.revision == data.revision and there.revision == data.other_revision
                     and there.folder == data.destination)
            if self.engine.run(6, data.operation, 1, fresh, 1) == (2,):
                self.outbox.append(data)
                self.push(paragraphs('План · диск не изменён', ACTIONS[data.operation] + '\n' +
                                     '\n'.join(map(str, data.paths))))
            else:
                self.push(paragraphs('Устаревший план', 'Панель изменилась. Повторите выбор.'))

    def command(self):
        c = self.console
        text = c.text
        c.log.append('> ' + text)
        c.text, c.pos = '', 0
        words = shlex.split(text)
        if not words:
            return
        op, *args = words
        p = self.base(self.side)
        if p is None and op in ('pwd', 'ls', 'cd'):
            c.log.append('Каталог не подключён')
        elif op == 'pwd':
            c.log.append(str(p.folder))
        elif op == 'ls':
            c.log.extend(i.caption for i in p.items)
        elif op == 'echo':
            c.log.append(' '.join(args))
        elif op == 'clear':
            c.log.clear()
        elif op == 'cd' and len(args) == 1:
            self.change(p.folder / args[0])
        elif op == 'go' and len(args) == 1 and 1 <= int(args[0]) <= len(self.page.items):
            self.page.focus = int(args[0]) - 1
            self.page.move(self.engine, self.height, 9)
        elif op == 'quit':
            self.running = False
        else:
            c.log.append('pwd   ls   cd <путь>   echo   clear   go <номер>   quit')

    def press(self, key):
        code = {'TAB': 9, 'TOGGLE': 15, 'SWAP': 16}.get(key, 0)
        self.side, self.shown, action = self.engine.run(3, self.side, self.shown, code)
        p = self.page
        if action == 0:
            return
        if action == 3:
            self.pages.reverse()
            self.trails.reverse()
            return
        if key == 'F10':
            self.running = False
        elif action == 1 and p.editor and p.focus == 0 and (key in EDIT or len(key) == 1):
            self.edit_field(key)
        elif key == 'ENTER' and (not self.shown or (self.console.text and p.folder is not None)):
            self.command()
        elif action == 2:
            self.console.edit(self.engine, key)
        elif key in MOVE:
            if self.console.text and key in ('HOME', 'END'):
                self.console.edit(self.engine, key)
            else:
                p.move(self.engine, self.height, MOVE[key])
        elif key in ('ESC', 'BACK'):
            self.back()
        elif key == 'BACKSPACE' and not self.console.text:
            if self.trail.at:
                self.back()
            elif p.folder and p.folder != self.root:
                self.change(p.folder.parent)
        elif key == 'ENTER':
            self.activate(p.current)
        elif key == 'INS' and p.current and p.current.selectable:
            p.current.marked = not p.current.marked
            p.move(self.engine, self.height, 2)
        elif key == 'FORWARD':
            self.forward()
        elif key == 'SAMPLE':
            self.push(doc.external(self.engine, (doc.DRAFT / 'example.lmx').read_bytes()))
        elif key == 'FONT':
            self.push(paragraphs('Шрифт', getattr(self, 'font_info', 'Параметры из документа LMX')))
        elif key in ('F1', 'KEYS'):
            self.push(paragraphs('Справка', HELP))
        elif key in ('F2', 'F9', 'LEFTMENU', 'RIGHTMENU', 'FILES', 'COMMANDS', 'OPTIONS'):
            self.menu(key)
        elif key == 'F3':
            self.activate(self.context().current)
        elif key == 'F4':
            p = self.context()
            if p.current and p.current.action == 'view':
                self.push(listing(self.checked(p.current.payload)))
                p = self.page
            if p.current and p.current.action == 'quote':
                self.input_page('Изменить строку · в памяти', p.current.caption, 'save', p.current)
        elif key in ('F5', 'F6', 'F7', 'F8'):
            self.plan(int(key[1]))
        elif key == 'REFRESH' and self.base(self.side):
            self.change(self.base(self.side).folder, refresh=True)
        elif key in ('LEFT', 'RIGHT') and not self.console.text:
            p.offset = max(0, p.offset + (8 if key == 'RIGHT' else -8))
        else:
            self.console.edit(self.engine, key)


HELP = """Tab меняет сторону. Ctrl+U меняет панели местами.
Ctrl+O скрывает или показывает обе панели.
↑ ↓ Home End PgUp PgDn перемещают выделение. Insert ставит метку.
F2 / F9 открывает меню на текущей стороне. Esc возвращает прежний список.
Enter открывает строку или исполняет набранную команду.
F3 открывает файл. F4 правит строку в памяти.
F5–F8 готовят план операции. Диск не изменяется.
Для F7 имя вводится прямо в списке. Ctrl+R обновляет каталог.
Команды   pwd   ls   cd <путь>   echo   clear   go <номер>   quit
Стрелки ← → сдвигают длинный текст, при наборе перемещают каретку.
Ctrl+B / Ctrl+F назад и вперёд. Ctrl+G поиск.\nF10 завершает просмотр."""
