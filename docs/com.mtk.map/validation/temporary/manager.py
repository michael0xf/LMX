# TEMPORARY — временная обвязка для проверки черновика Mix.
"""Provider harness for the LMX Commander draft. Only the local November fixture can copy files."""
from dataclasses import dataclass, field
from pathlib import Path
from desktop import applications
import re
import document as doc
import shlex
from terminals import Hosted, Transcript, PLAIN, INTERACTIVE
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
    ink: str = ''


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
    preview: bool = False
    return_across: bool = False
    collection: bool = False
    location: Path | None = None
    switcher: bool = False
    panel_key: str = ""
    original: list | None = None
    pending: object = None
    diagnostic: tuple = ()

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
                          detail='' if is_dir else f'{p.lstat().st_size} Б', selectable=True))
    return Page(str(path), items, path)


def paragraphs(title, text):
    return Page(title, [Item(i, line, (i, line), 'quote') for i, line in enumerate(lines(text))])


def highlight(engine, page, text):
    page.diagnostic, ink = engine.syntax(text)
    start = 0
    for row in page.items:
        end = start + len(row.caption)
        row.ink = ink[start:end]
        start = end + (2 if text.startswith('\r\n', end) else 1)


def listing(engine, path):
    if not path.is_file():
        raise ValueError('Нужен обычный файл')
    with path.open('rb') as f:
        data = f.read(MAX_TEXT + 1)
    if len(data) > MAX_TEXT or b'\0' in data:
        raise ValueError('Просмотр только текста до 1 МиБ')
    text = data.decode('utf-8-sig')
    page = paragraphs(path.name, text)
    if path.suffix.lower() in ('.lm2', '.lm3', '.lmx'):
        highlight(engine, page, text)
    return page


@dataclass
class Console:
    log: list = field(default_factory=lambda: ['LMX Commander   ·   F1 помощь   ·   Ctrl+O терминал'])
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
    snapshot: tuple
    here: bool
    origin: Path
    slot: int


@dataclass
class Trail:
    entries: list
    at: int = 0
    slot: int = 0


def matches(page, query):
    if query:
        regex = re.compile(re.escape(query), re.IGNORECASE)
        for i, item in enumerate(page.items):
            for hit in regex.finditer(item.caption):
                yield i, hit.start()


class Manager:
    @classmethod
    def load(cls, engine, left, right, root=None, source='layout.lmx', startup=None):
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
                part = (startup or data)[field]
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
                # Initial document content is not a user preview. Only F3
                # or opening a file in a list creates an expandable view.
                if 'initial' in part:
                    row = next((r for r in instance.page.items
                                if r.action == 'view' and r.caption == part['initial']), None)
                    if row:
                        instance.push(listing(engine, instance.checked(row.payload)))
                        instance.page.location = row.payload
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
        self.trails = [Trail([p], slot=i) for i, p in enumerate(pages)]
        self.full, self.whole = 0, None
        self.light = self.pointer = False
        self.notes = ''
        raw_menu = (doc.DRAFT / 'menus.lmx').read_bytes()
        data_menu = doc.decode(engine, raw_menu)
        self.menus = {i['key']: (i['caption'], doc.buttons(i)) for i in data_menu['item']}
        self.modules = engine.tools(raw_menu, self.menus['APPS'][1])
        self.independent_keys = set(data_menu['full'].split())
        if self.root:
            for slot in (0, 1):
                engine.legacy(4, slot=slot)
        line = data['terminal']['line']
        self.console = Console(text=line, pos=len(line))
        self.transcript = Transcript(engine, self.console) if self.root else None
        self.vertical = {'LEFTMENU': data_menu['top'], 'RIGHTMENU': data_menu['bottom']}
        self.vertical.update(LEFTFILES='Сверху', LEFTCOMMANDS='Сверху', RIGHTFILES='Снизу', RIGHTCOMMANDS='Снизу')
        self.title = data_menu['terminalsTitle']
        self.hotkeys = {k: data_menu[k] for k in ('bookmark', 'bookmarkKey', 'terminalsKey', 'toolsKey')}
        self.stacked = self.by_name = False
        self.children, self.paths, self.nextid, self.active_child = {}, [], 0, None
        self.side, self.shown = 0, 1
        self.running = True
        self.outbox = []
        self.pending = ''
        self.serial = 0
        self.resize(12)

    @property
    def page(self):
        if self.full == 1:
            return self.whole.entries[self.whole.at]
        return self.pages[self.side]

    @property
    def trail(self):
        return self.whole if self.full == 1 else self.trails[self.side]

    def checked(self, target):
        path = target.resolve(strict=True)
        if self.root and not path.is_relative_to(self.root):
            raise ValueError('За пределами примера')
        return path

    def resize(self, height):
        self.height = max(1, height)
        for p in self.pages + ([self.page] if self.full == 1 else []):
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
        if self.full != 1:
            self.pages[self.side] = t.entries[pos]
            if self.full == 2 and not self.page.preview:
                self.full = 0
            self.sync_marks()
            if self.page.collection:
                self.review(self.page.pending, replace=True)
            if self.page.switcher:
                self.sync_switchers()
        self.page.move(self.engine, self.height, 0)

    def push(self, page):
        if not page.raw and page.source is None:
            page = doc.publish(self.engine, page)
        page.label = self.pending or page.title
        self.pending = ''
        current = self.page.current
        # Re-entering an identical transition reuses the stored viewport.
        # A new local edit or plan must not silently rebind an old handle.
        page.edge = (page.label, page.raw, page.preview, page.return_across, page.location, current.key if current else None,
                     object() if page.editor or page.collection else None,
                     tuple(i.payload for i in page.items if i.action == 'commit'))
        page.move(self.engine, self.height, 0)
        self.visit(0, page)

    def back(self):
        if self.full == 2 or (self.full == 1 and not self.whole.at):
            self.full = 0
            return
        preview = self.page.return_across
        self.visit(self.trail.at - 1)
        if preview and not self.page.preview:
            self.side = 1 - self.side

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
        self.sync_marks()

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

    def target(self, intent=0):
        return self.engine.run(17, self.side, self.full, intent, self.page.preview)[0]

    def independent(self, page):
        if self.full == 1:
            self.push(page)
        else:
            if not page.raw and page.source is None:
                page = doc.publish(self.engine, page)
            page.label = self.pending or page.title
            self.pending = ''
            self.whole = Trail([page])
            self.full = 1
            page.move(self.engine, self.height, 9)

    def open_file(self, path, target=None):
        if target is None:
            target = self.target(1)
        if target < 0:
            return
        path = self.checked(path)
        page = None
        if path.suffix == '.lmx' and path.is_file() and path.stat().st_size <= MAX_TEXT:
            raw = path.read_bytes()
            if raw.lstrip().startswith(b'document:'):
                try:
                    page = doc.external(self.engine, raw)
                except (ValueError, KeyError, TypeError, IndexError, AttributeError, SyntaxError):
                    pass
        if page is None:
            page = doc.publish(self.engine, listing(self.engine, path))
        page.preview = True
        page.return_across = target != self.side
        page.location = path
        self.side = target
        self.pending = path.name
        self.push(page)

    def menu(self, key):
        if key in ('LEFTMENU', 'RIGHTMENU'):
            self.full = 0
            self.side = int(key == 'RIGHTMENU')
            self.pending = 'Right' if self.side else 'Left'
            key = 'SIDE'
        title, entries = self.menus[key]
        if key == 'F9' and self.upper:
            entries = self.upper
        action = 'media' if self.modules.get(key) == 'audio' else 'key'
        rows = []
        for k, label in entries:
            if k == 'DESKTOP':
                if self.root:
                    rows.extend(Item('desktop:' + a.launcher.name, a.label, a, 'desktop', 'Linux')
                                for a in applications())
            else:
                rows.append(Item(k, label, k, action, k))
        page = Page(title, rows, menu=True)
        if key == 'SIDE':
            page.panel_key = 'RIGHTMENU' if self.side else 'LEFTMENU'
        if key in self.independent_keys:
            self.independent(page)
        else:
            self.push(page)

    def tracks(self, folder, names):
        # Device handles remain in the tab. Only expose names to the ordinary
        # page provider. Such names cannot be opened as paths by a disk action.
        page = self.page
        if (not page.current or page.current.action != 'media' or not isinstance(names, list)
                or not 1 <= len(names) <= 1024 or not isinstance(folder, str)
                or not all(isinstance(n, str) and n.lower().endswith('.mp3') for n in names)
                or not all(0 < len(n) <= 255 and n.isprintable() and '/' not in n for n in [folder, *names])):
            raise ValueError('Нужны имена файлов MP3 одного каталога')
        entries = [row for row in page.items if row.key in ('LOAD', 'FOLDER')]
        for i, name in enumerate(names):
            key = f'TRACK-{i}'
            entries.append(Item(key, name, key, 'media'))
        shown = doc.publish(self.engine, Page(folder, entries, menu=True))
        page.title, page.items, page.raw = shown.title, shown.items, shown.raw
        page.focus, page.top, page.offset = 2, 0, 0
        page.query, page.match = '', None
        page.move(self.engine, self.height)

    def files(self, op, path='', side=None):
        side = self.side if side is None else side
        return self.engine.legacy(op, path, self.trails[side].slot)

    @property
    def marks(self):
        if not self.root or self.full == 1 or not self.base(self.side):
            return (), ()
        return self.files(7)

    def sync_marks(self):
        if not self.root:
            return
        for side, page in enumerate(self.pages):
            if page.folder or any(item.selectable for item in page.items):
                for item in page.items:
                    item.marked = item.selectable and bool(self.files(1, item.payload, side))

    def path_label(self, path):
        if not self.root:
            return str(path)
        return '/' if path == self.root else '/' + str(path.relative_to(self.root))

    def review(self, pending=None, replace=False):
        selected, exclusions = self.marks
        rows = [Item(path, self.path_label(path), path, 'drop', 'снять') for path in selected]
        rows.extend(Item(path, '− ' + self.path_label(path), path, 'restore', 'вернуть в ' + self.path_label(parent))
                    for path, parent in exclusions)
        if selected:
            rows.extend([Item('clear', 'Снять все', action='clear'),
                         Item('F5', 'Копировать в другую панель', 'F5', 'key'),
                         Item('HERE', 'Копировать сюда', 'HERE', 'key'),
                         Item('GROUP', 'Другие операции', 'FILES', 'key')])
        if pending:
            rows.append(Item('resume', 'Продолжить · ' + pending[0], pending, 'resume'))
        rows.append(Item('cancel', 'Назад', action='back'))
        result = doc.publish(self.engine, Page('Выделения · ' + str(len(selected)), rows, menu=True))
        result.collection = True
        result.pending = pending
        if replace:
            result.label, result.edge = self.page.label, self.page.edge
            result.focus = min(self.page.focus, len(rows) - 1)
            result.move(self.engine, self.height, 9)
            self.trail.entries[self.trail.at] = self.pages[self.side] = result
        else:
            self.push(result)

    def plan(self, op, leaf=None, here=False):
        p = self.base(self.side)
        other = self.base(self.side if here else 1 - self.side)
        if not p or not other:
            return
        snapshot = self.marks
        names, excluded = snapshot
        if op == 7:
            if leaf is None:
                self.input_page('Имя каталога', '', 'mkdir', None)
                return
            if not leaf or leaf in ('.', '..') or '/' in leaf or '\\' in leaf:
                raise ValueError('Нужно одно имя каталога')
            names = (p.folder / leaf,)
        elif not names and p.current and p.current.selectable and not self.page.collection:
            names = (p.current.payload,)
        if not names or self.engine.run(6, op, 1, 1, 0) != (1,):
            return
        plan = Plan(op, names, other.folder, p.revision, other.revision, snapshot, here,
                    p.folder, self.trail.slot)
        real = op == 5 and self.root
        items = [Item('cancel', 'Отмена', action='back'),
                 Item('send', 'Копировать' if real else 'Записать в план', plan, 'commit')]
        if op in (5, 6):
            items.append(Item('dest', 'Куда', other.folder, detail=self.path_label(other.folder)))
        items.extend(Item(f, self.path_label(f), f) for f in names)
        if op != 7:
            items.extend(Item(path, '− ' + self.path_label(path), path, detail=self.path_label(parent)) for path, parent in excluded)
        self.push(Page(ACTIONS[op] + (' · подтвердите' if real else ' · план'), items))

    def commit(self, data):
        here, there = self.base(self.side), self.base(self.side if data.here else 1 - self.side)
        fresh = (here and there and here.folder == data.origin and self.trail.slot == data.slot
                 and here.revision == data.revision and there.revision == data.other_revision
                 and there.folder == data.destination and self.marks == data.snapshot
                 and not any(old is data for old in self.outbox))
        if self.engine.run(6, data.operation, 1, bool(fresh), 1) != (2,):
            self.push(paragraphs('Устаревший план', 'Панель или выделения изменились. Повторите выбор.'))
            return
        if data.operation != 5 or not self.root:
            self.outbox.append(data)
            self.push(paragraphs('План · диск не изменён', ACTIONS[data.operation] + '\n' +
                                 '\n'.join(map(str, data.paths))))
            return
        for path in (*data.paths, data.destination):
            if self.checked(path) != path:
                raise ValueError('Требуется прямой путь внутри примера')
        if not data.snapshot[0] and self.files(2, data.paths[0]):
            raise ValueError('Не удалось выделить файл')
        self.outbox.append(data)
        status = self.files(5, data.destination)
        self.serial += 1
        for trail in self.trails:
            for page in trail.entries:
                if page.folder and page.folder.is_relative_to(data.destination):
                    new = directory(page.folder, self.root)
                    new.revision = self.serial
                    new = doc.publish(self.engine, new)
                    if page.current:
                        page.focus = next((i for i, row in enumerate(new.items)
                                           if row.key == page.current.key), page.focus)
                    page.items, page.raw, page.revision = new.items, new.raw, new.revision
                    page.move(self.engine, self.height, 9)
        self.sync_marks()
        labels = {0: 'Копирование завершено', 104: 'Файл уже существует',
                  107: 'Назначение внутри источника', 105: 'Ошибка ввода-вывода'}
        self.push(paragraphs(labels.get(status, 'Код копирования ' + str(status)),
                             str(data.destination) + '\nОсталось выделений · ' + str(len(self.marks[0]))))

    def tool(self, key):
        module = self.modules.get(key)
        if module == 'calculate':
            self.input_page('Калькулятор', '', 'calculate', None)
        elif module == 'note':
            self.input_page('Блокнот', self.notes, 'note', None)
        elif key == 'HISTORY':
            self.push(paragraphs('История команд', '\n'.join(x[2:] for x in self.console.log if x.startswith('> '))))
        elif key == 'OUTPUT':
            self.push(paragraphs('Терминал', '\n'.join(self.console.log)))
        elif key == 'RUN':
            self.shown = 0
        elif key == 'PLANS':
            self.push(paragraphs('Операции', '\n'.join(ACTIONS[p.operation] + ' · ' +
                                 ', '.join(map(str, p.paths)) for p in self.outbox)))
        elif key == 'PACKAGE':
            roots, exc = self.marks
            self.push(paragraphs('Для передачи', '\n'.join([*map(str, roots), *('− ' + str(p) for p, _ in exc)])))
        elif key in ('BROWSE', 'ROOT', 'FIND', 'ADDRESS') or module == 'archive':
            base = self.base(self.side)
            if not base:
                raise ValueError('Каталог не подключён')
            if key in ('BROWSE', 'ROOT'):
                self.change(self.root if key == 'ROOT' else base.folder)
            elif key == 'FIND':
                self.input_page('Поиск в ' + self.path_label(base.folder), '', 'names', base)
            elif not base.current or not base.current.selectable:
                raise ValueError('Выберите файл')
            elif key == 'ADDRESS':
                self.console.text = str(base.current.payload)
                self.console.pos = len(self.console.text)
                self.push(paragraphs('Путь в терминале', self.console.text))
            else:
                import zipfile
                path = self.checked(base.current.payload)
                if not zipfile.is_zipfile(path):
                    raise ValueError('Выберите ZIP-файл')
                with zipfile.ZipFile(path) as archive:
                    self.push(paragraphs(path.name, '\n'.join(archive.namelist())))
        elif key == 'FONT':
            self.independent(paragraphs('Шрифт', getattr(self, 'font_info', 'Параметры из документа LMX')))
        elif key in ('F1', 'KEYS'):
            self.independent(paragraphs('Справка', HELP))
        elif key in ('COLORS', 'POINTER', 'RESET'):
            if key == 'COLORS':
                self.light = not self.light
            elif key == 'POINTER':
                self.pointer = not self.pointer
            else:
                self.light = self.pointer = False
            self.independent(paragraphs('Оформление', ('Светлая' if self.light else 'Синяя') +
                                        ' палитра\nУказатель · ' + ('крупный' if self.pointer else 'обычный')))
        elif key in INFO:
            show = self.independent if key in self.independent_keys else self.push
            show(paragraphs(*INFO[key]))
        else:
            return False
        return True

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

    def activate(self, item, reviewed=False):
        if not item:
            return
        act, data = item.action, item.payload
        if act == 'switch':
            self.select(*data)
            return
        if act == 'view' and not reviewed and self.marks[0]:
            self.review(('Просмотр', item))
            return
        if act in ('clear', 'drop', 'restore'):
            if self.files({'drop': 3, 'restore': 2, 'clear': 4}[act], data or ''):
                raise ValueError('Не удалось изменить выделение')
            self.sync_marks()
            self.review(self.page.pending, replace=True)
        elif act == 'resume':
            key, row = data
            self.back()
            if row:
                self.activate(row, True)
            else:
                self.press(key, True)
        elif act == 'calculate':
            text = self.page.editor.text
            result = self.engine.legacy(8, text, self.side)
            title, choices = self.menus['CALC_RESULT']
            rows = [Item('result', result, (0, result), 'quote', text)]
            edits = {'CONTINUE': result, 'CORRECT': text, 'CALC': ''}
            rows.extend(Item(k, label, edits[k], 'expression') for k, label in choices)
            self.push(Page(title, rows))
        elif act == 'expression':
            self.input_page('Калькулятор', data, 'calculate', None)
        elif act == 'desktop':
            self.push(paragraphs(data.label, 'Ярлык · ' + str(data.launcher) + '\nЗначок · ' +
                                 (data.icon or 'не задан') + '\nЗапуск выполняет рабочий стол Linux.'))
        elif act == 'note':
            self.notes = self.page.editor.text
            self.push(paragraphs('Блокнот · в памяти', self.notes))
        elif act == 'names':
            query = self.page.editor.text.casefold()
            self.push(Page('Поиск в ' + self.path_label(data.folder),
                           [row for row in data.items if row.selectable and query in row.caption.casefold()]))
        elif act == 'back':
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
                self.press(data, reviewed)
                if self.page is before and self.shown and self.running:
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
            if self.page.diagnostic:
                highlight(self.engine, self.page, '\n'.join(row.caption for row in self.page.items))
            self.page.raw = doc.document(self.page)
        elif act == 'commit':
            self.commit(data)

    def orient(self, stacked):
        if self.stacked != stacked:
            self.stacked = stacked
            self.sync_switchers()

    def oriented(self, entries):
        return [(k, self.vertical.get(k, label) if self.stacked else label) for k, label in entries]

    def location(self, side):
        if not self.root or self.full == 1:
            return None
        trail = self.trails[side]
        for p in reversed(trail.entries[:trail.at + 1]):
            if p.location or p.folder:
                return p.location or p.folder
        return None

    def remember(self):
        path = self.location(self.side)
        if path and path not in self.paths:
            self.paths.append(self.checked(path))
            self.sync_switchers()

    def switch_rows(self):
        labels = self.oriented([('LEFTMENU', 'Left'), ('RIGHTMENU', 'Right')])
        pins = [Item(key, caption, (i, None), 'switch') for i, (key, caption) in enumerate(labels)]
        rows = [Item(f'app-{i}', job.name + f'  #{i}', (2, i), 'switch', 'PTY')
                for i, job in self.children.items()]
        for path in self.paths:
            label = self.path_label(path)
            rows.append(Item('path-' + label, label, (3, path), 'switch', '★'))
        if self.by_name:
            rows.sort(key=lambda row: row.caption.casefold())
        return pins + rows

    def switcher(self):
        self.full, self.shown, self.active_child = 0, 1, None
        if not self.page.switcher:
            p = doc.publish(self.engine, Page(self.title, self.switch_rows(), menu=True))
            p.switcher = True
            self.push(p)
        self.sync_switchers()

    def sync_switchers(self):
        for p in self.pages:
            if not p.switcher:
                continue
            row = p.current
            fresh = doc.publish(self.engine, Page(self.title, self.switch_rows(), menu=True))
            p.items, p.raw = fresh.items, fresh.raw
            p.focus = next((j for j, r in enumerate(p.items) if r.key == row.key), 0)
            p.match = None
            p.move(self.engine, self.height, 9)

    def select(self, kind, value):
        target, = self.engine.run(24, kind, self.side, kind == 2 and value in self.children)
        if target < 0:
            return
        if kind == 3:
            if value not in self.paths:
                return
            path = self.checked(value)
            if path.is_dir():
                self.change(path)
            else:
                self.open_file(path, target)
            return
        if self.page.switcher:
            self.back()
        if target == 2:
            self.active_child = self.children[value]
            self.shown = 0
        else:
            self.side = target
            if self.page.switcher:
                self.back()

    def sort(self, named):
        # Skip the side and sort menus, but keep their trail for Forward.
        while self.page.menu and not self.page.switcher and self.trail.at:
            self.back()
        p = self.page
        if p.switcher:
            self.by_name = named
            self.sync_switchers()
        elif p.items:
            if p.original is None:
                p.original = list(p.items)
            selected = p.current
            p.items = sorted(p.original, key=lambda row: row.caption.casefold()) if named else list(p.original)
            p.focus = p.items.index(selected)
            p.match = None
            p.move(self.engine, self.height, 9)

    def launch(self, name):
        if not self.root or name not in INTERACTIVE or len(self.children) >= 8:
            raise ValueError('Терминал недоступен')
        self.nextid += 1
        host = Hosted(self.engine, self.nextid, name, self.base(self.side).folder)
        self.children[self.nextid] = self.active_child = host
        self.shown = 0
        self.sync_switchers()

    def finish(self, child):
        self.children.pop(child.ident)
        if self.active_child is child:
            self.active_child, self.shown = None, 1
        child.close()
        self.engine.resources.remove(child)
        self.sync_switchers()

    def quit(self):
        for child in list(self.children.values()):
            self.finish(child)
        if self.transcript:
            self.transcript.close()
        self.running = False

    def pump(self):
        if self.transcript:
            self.transcript.pump()
        for child in list(self.children.values()):
            if not child.pump():
                self.finish(child)

    def command(self):
        c = self.console
        end, = self.engine.run(25, len(c.text), c.pos)
        if end < 0:
            raise ValueError('Позиция курсора')
        text, c.text, c.pos = c.text[:end], c.text[end:], 0
        if self.transcript:
            self.transcript.record('> ' + text)
            if self.transcript.job:
                self.transcript.send(text)
                return
        else:
            c.log.append('> ' + text)
        # Reuse the LMX Reader and the same IDs as a click in the menu.
        # The demo exposes only its registered actions and PTY fixtures.
        if re.match(r'\s*[a-zA-Z]+\s*:', text):
            command = doc.decode(self.engine, ('document:\n    ' + text.strip() + '\n').encode())
            if len(command) != 1:
                raise ValueError('Введите одну команду LMX')
            kind, value = next(iter(command.items()))
            if not isinstance(value, str):
                raise ValueError('Ожидается строка')
            if kind == 'command':
                value = doc.canonical_key(value)
            if kind == 'terminal':
                self.launch('cat' if value == 'cat -n' else value)
            elif ((kind == 'application' and value in self.modules)
                  or (kind == 'menu' and value in self.menus and value != 'CALC_RESULT')
                  or (kind == 'command' and value in doc.FUNCTION_KEYS)):
                self.shown = 1
                self.press(value)
            elif kind == 'go' and value.isdecimal() and 1 <= int(value) <= len(self.page.items):
                self.page.focus = int(value) - 1
                self.page.move(self.engine, self.height, 9)
            else:
                raise ValueError('Команда LMX недоступна на стенде')
            return
        # Only the emulated system shell uses shell quoting.
        words = shlex.split(text)
        if not words:
            return
        op, *args = words
        p = self.base(self.side)
        if (p is None or not self.transcript) and op in ('pwd', 'ls', 'cd'):
            c.log.append('Каталог не подключён')
        elif self.transcript and op in PLAIN and not args:
            self.transcript.start(op, p.folder)
        elif op == 'pwd':
            self.transcript.record(str(p.folder))
        elif op == 'ls':
            for item in p.items:
                self.transcript.record(item.caption)
        elif op == 'echo':
            (self.transcript.record if self.transcript else c.log.append)(' '.join(args))
        elif op == 'clear':
            c.log.clear()
        elif op == 'cd' and len(args) == 1:
            self.change(p.folder / args[0])
        else:
            c.log.append('pwd   ls   cd   echo   clear   go: "3"   command: "Fα"')
            if self.transcript:
                c.log.append('uname   date   wc   terminal: "cat -n"   terminal: "less"   Alt+T')

    def press(self, key, reviewed=False):
        key = doc.canonical_key(key)
        route, = self.engine.run(23, self.active_child is not None, self.shown, key == 'TERMINALS')
        if route == 0:
            self.switcher()
            return
        if route == 3:
            if key == 'TOGGLE':
                self.active_child, self.shown = None, 1
            elif key == 'ENDCHILD':
                self.finish(self.active_child)
            else:
                self.active_child.send(key)
            return
        if key == 'CTRL+D' and self.transcript and self.transcript.job:
            self.transcript.send(None)
            return
        if route == 1 and key == 'BOOKMARK':
            self.remember()
            return
        if route == 1 and key in ('SORTNAME', 'SORTORIGINAL'):
            self.sort(key == 'SORTNAME')
            return
        if route == 1 and key == 'CANCEL' and self.transcript and self.transcript.job:
            self.transcript.job.terminate()
            self.shown = 0
            return
        if route == 1 and key == 'DELETE' and self.page.switcher:
            kind, path = self.page.current.payload
            if kind == 3:
                self.paths.remove(path)
                self.sync_switchers()
            return
        if self.shown:
            if key == 'EXPAND':
                if self.target(3) >= 0:
                    self.full = 2
                return
            if key == 'COLLAPSE':
                self.full = 0
                return
            if self.full and key in ('TAB', 'SWAP'):
                return
            if key in ('APPS', 'FILES', 'COMMANDS'):
                # Leave the independent F9 trail. The caller's side owns both
                # the tools list and any documents launched from it.
                self.side = self.target(4)
                self.full = 0
                self.menu(key)
                return
            if key in ('LEFTMENU', 'RIGHTMENU'):
                self.menu(key)
                return
            if self.full == 1 and key not in self.independent_keys and key not in MOVE and key not in (
                    'ENTER', 'ESC', 'BACK', 'FORWARD', 'BACKSPACE', 'LEFT', 'RIGHT', 'TOGGLE', 'Fα'):
                return
            unrelated = key in ('F4', 'F7', 'Fα', 'CALC', 'NOTES', 'PLAYER', 'SAMPLE',
                                'ARCHIVE', 'CONTACTS', 'NOTIFY', 'JOBS', 'CAMERA', 'LOCATION', 'ADDRESS', 'RUN',
                                'PTYCAT', 'PTYLESS')
            if unrelated and self.engine.run(18, bool(self.marks[0]), 1, reviewed)[0]:
                self.review((key, None))
                return
        code = {'TAB': 9, 'TOGGLE': 15, 'SWAP': 16}.get(key, 0)
        self.side, self.shown, action = self.engine.run(3, self.side, self.shown, code)
        p = self.page
        if action == 0:
            return
        if action == 3:
            self.pages.reverse()
            self.trails.reverse()
            return
        if key == 'Fα':
            self.quit()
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
        elif key == 'INS' and p.collection and p.current and p.current.action in ('drop', 'restore'):
            self.activate(p.current)
        elif key == 'INS' and self.root and p.current and p.current.selectable:
            path = p.current.payload
            if self.checked(path) != path or self.files(3 if self.files(1, path) else 2, path):
                raise ValueError('Не удалось изменить выделение')
            self.sync_marks()
            p.move(self.engine, self.height, 2)
        elif key == 'FORWARD':
            self.forward()
        elif key in ('PTYCAT', 'PTYLESS'):
            self.launch(key[3:].lower())
        elif key == 'SAMPLE':
            self.push(doc.external(self.engine, (doc.DRAFT / 'example.lmx').read_bytes()))
        elif key == 'MARKS':
            self.review()
        elif self.modules.get(key) in ('menu', 'audio') or (key in self.menus and key != 'CALC_RESULT'):
            self.menu(key)
        elif key == 'HERE':
            self.plan(5, here=True)
        elif self.tool(key):
            return
        elif key == 'F3':
            item = self.context().current
            if item and item.action in ('view', 'dir'):
                self.activate(item, reviewed)
        elif key == 'F4':
            p = self.context()
            if p.current and p.current.action == 'view':
                self.open_file(p.current.payload)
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
Ctrl+O скрывает обе панели или возвращает их из терминала.
Alt+B сохраняет путь. Alt+T открывает общий список. Delete удаляет закладку.
date, uname, wc используют журнал. Ctrl+D закрывает ввод.
terminal: "cat -n" и terminal: "less" открывают отдельные терминалы.
↑ ↓ Home End PgUp PgDn перемещают выделение. Insert ставит метку.
F2 открывает меню стороны, F9 открывает общее меню. Esc возвращает прежний список.
Alt+Y открывает приложения. В строке ввода работают menu: "FILES" и application: "CALC".
Enter открывает строку или исполняет набранную команду.
F3 открывает файл напротив. «Расширить» разворачивает просмотр. Esc сворачивает его.\nF4 правит строку в памяти.
F5 копирует в другую панель в каталоге примера. F6–F8 готовят план.
Для F7 имя вводится прямо в списке. Ctrl+R обновляет каталог.
Команды   pwd   ls   cd <путь>   echo   clear   go: "3"   command: "Fα"
Стрелки ← → сдвигают длинный текст, при наборе перемещают каретку.
Ctrl+B / Ctrl+F назад и вперёд. Ctrl+G поиск.\nFα завершает просмотр."""

# Host-only ports are explicit, never implicit desktop permissions.
INFO = {
    'ABOUT': ('LMX Commander', 'Mix · документ LMX\nДва списка и терминал · F1'),
    'PROTECTED': ('Выбранные данные', 'Выберите идентификатор поля у владельца Mix.\nКлючи остаются у владельца.'),
    'GRANTS': ('Передача прав', 'Выдача действует только на выбранное поле.\nСрок и права ограничены родительским билетом.'),
    'REVOKE': ('Отзыв', 'Отзыв предка закрывает доступ по всей ветви. Требуется владелец Mix.'),
    'ACCESS': ('Проверка пароля', 'Нужен локальный провайдер Mix. В окне примера пароль не вводится.'),
    'SYSTEM': ('Разрешения устройства', 'Порт приложений Android не подключён.'),
    'SERVICE': ('Служба', 'Порт службы устройства не подключён.'),
    'STARTUP': ('Автозапуск', 'Требуется служба запуска устройства.'),
    'CAMERA': ('Камера', 'Требуется разрешение и порт камеры.'),
    'LOCATION': ('Местоположение', 'Требуется разрешение и порт геолокации.'),
    'NOTIFY': ('Уведомления', 'Системная лента не подключена.'),
    'PHONE': ('Телефонная книга', 'Требуется порт контактов.'),
    'CALL': ('Позвонить', 'Требуется порт телефонии.'),
    'SMS': ('Сообщение', 'Требуется порт SMS.'),
    'EMAIL': ('Почта', 'Почтовый клиент не подключён.'),
    'SEND': ('Передача', 'Нет подключённых приложений.'),
    'CANCEL': ('Остановка', 'Внешних процессов нет.'),
}
