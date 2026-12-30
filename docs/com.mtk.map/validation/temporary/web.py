# TEMPORARY — временная обвязка для проверки черновика Mix.
"""Loopback-only window adapter for an isolated copy of the examples."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json
import re
import sys
import tempfile
from engine import Engine, ROOT
from manager import Manager, paragraphs, cells
from document import DRAFT, canonical_key, decode

def choose_font(engine, samples, faces, target):
    best = None
    for face, size, advances, height, ascent in samples:
        if not (0 <= face < len(faces) and 8 <= size <= 48 and len(advances) == 5):
            raise ValueError('font metrics')
        if engine.run(14, *advances) != (1,):
            continue
        width = (advances[0] + 63) // 64
        take, cw, ch = engine.run(15, target, width, height, best['height'] if best else 0,
                                 not best or face == best['face'])
        if take:
            best = dict(face=face, name=faces[face], size=size, height=height,
                        ascent=ascent, cw=cw, ch=ch)
    if not best:
        raise ValueError('no fixed pitch font')
    return best


def window():
    # Source of truth for the find controls lives on the site.
    reader = (ROOT / 'html/reader.js').read_text()
    start = reader.index('<form class="find-bar"')
    form = reader[start:reader.index('</form>', start) + 7]
    site = (ROOT / 'html/viewer.css').read_text()
    css = '\n'.join(line for line in site.splitlines() if line.startswith('.find-bar'))
    # Only selector names and six-digit EGA values from the site's palette.
    for selectors, colour in re.findall(r'([^{}]+)\{\s*color:\s*(#[0-9a-fA-F]{6});\s*\}', site):
        for role in re.findall(r'\.lmx-token-([a-z]+)\b', selectors):
            css += f'\n.lmx-token-{role}{{color:{colour}}}'
    return (Path(__file__).with_name('viewer.html').read_text().replace('/*site*/', css)
            .replace('<!--form-->', form)).encode()


class Session:
    def __init__(self, engine, root, example=False):
        left, right = root / 'MIX', root / 'LMX'
        left.mkdir()
        right.mkdir()
        for source, target in ((DRAFT, left), (DRAFT.parent / 'http', right)):
            for file in source.iterdir():
                if file.is_file() and file.suffix in ('.lmx', '.lm2'):
                    (target / file.name).write_bytes(file.read_bytes())
        startup = decode(engine, (DRAFT / 'start-example.lmx').read_bytes()) if example else None
        self.doc = Manager.load(engine, left, right, root, startup=startup)
        self.apps = {row.key: row.payload for row in self.doc.items if row.kind == 'workspace'}
        self.app = next(iter(self.apps.values()))
        self.styles, self.fonts = {}, {}
        self.default = self.style(self.doc.source['font'])
        self.focus = '0'
        self.targets = {}
        self.width = 1024
        self.stacked = False
        self.rows = 12

    def style(self, data, inherited=None):
        spec = {**self.styles.get(inherited, {}), **data}
        if spec not in self.styles.values():
            self.styles[str(len(self.styles))] = spec
        return next(k for k, v in self.styles.items() if v == spec)

    def state(self, app, path, parent):
        app.orient(self.stacked)
        font = self.style(app.style, parent)
        terminal = self.style(app.terminal_style, font)
        info = self.fonts.get(font)
        if info:
            app.font_info = f"{info['name']} · {info['size']} px\n{info['cw']} × {info['ch']} px"
        self.targets[path] = app
        height = 4 if '/' in path else self.rows
        if self.stacked and not app.full and app.shown:
            height = max(2, (height - 6) // 2)
        if app.height != height:
            app.resize(height)
        panels = []
        for side, p in enumerate(app.pages):
            if app.full and side != app.side:
                continue
            if app.full:
                p = app.page
            style = self.style((p.source or {}).get('font', {}), font)
            trail = app.trail if app.full else app.trails[side]
            rows = []
            if app.shown:
                for i in range(p.top, min(len(p.items), p.top + app.height)):
                    item = p.items[i]
                    row = dict(i=i, caption=item.caption[p.offset:], detail=item.detail,
                               marked=item.marked, kind=item.kind)
                    if item.ink:
                        row['ink'] = item.ink[p.offset:]
                    if item.action == 'desktop' and item.payload.image:
                        row['icon'] = item.payload.image
                    if item.action == 'switch':
                        row['identity'] = item.key
                    if item.action == 'key' and self.stacked:
                        row['caption'] = app.vertical.get(item.key, row['caption'])
                    if p.match and p.match[0] == i:
                        row['hit'] = [p.match[1] - p.offset, len(p.query)]
                    if item.action == 'media':
                        row['media'] = item.payload
                    if item.kind == 'buttons':
                        row['buttons'] = item.payload
                    if item.kind == 'workspace':
                        child = item.payload
                        row['child'] = self.state(child, f'{path}/{side}.{i}', style)
                    rows.append(row)
            labels = [(app.vertical[entry.panel_key] if self.stacked and entry.panel_key else
                       entry.label or (entry.folder.name if entry.folder else entry.title))
                      for entry in trail.entries]
            place = app.location(side)
            panels.append(dict(side=side, saved=place in app.paths, canSave=place is not None,
                               expand=p.preview and not app.full, slot=trail.slot,
                               media=p.current.payload if p.current and p.current.action == 'media' else '',
                               font=style, title=p.title, trail=labels, at=trail.at, rows=rows, focus=p.focus,
                               diagnostic=p.diagnostic, count=len(p.items), query=p.query, found=p.match is not None, top=p.top))
        width = self.width // (1 if self.stacked else 2 ** path.count('/')) - 32 * path.count('/')
        cols = max(12, (width - 24) // self.fonts.get(terminal, {'cw': 10})['cw'])
        if app.active_child:
            log, actual, cursor, column = app.active_child.display(app.height + 5, cols)
        else:
            log, actual, cursor, column = app.console.display(app.engine, cols, app.height + 5, app.shown)
        index, advance = 0, 0
        for char in log[actual]:
            if advance >= column and cells(char):
                break
            index += 1
            advance += cells(char)
        return dict(path=path, panels=panels, stacked=self.stacked, full=app.full, light=app.light, pointer=app.pointer, active=app.side, shown=app.shown, rows=app.height,
                    font=font, terminal=terminal, lines=[log[actual]] if app.shown else log,
                    cursor=cursor, column=column, index=index, running=app.running,
                    hosted=app.active_child.name if app.active_child else '',
                    bookmark=app.hotkeys['bookmark'] + ' ' + app.hotkeys['bookmarkKey'],
                    switchKey=app.hotkeys['terminalsKey'])

    def update(self, event):
        if 'metrics' in event:
            for key, samples in event['metrics'].items():
                spec = self.styles[key]
                self.fonts[key] = choose_font(self.app.engine, samples,
                                              [i['caption'] for i in spec['item']], int(spec['height']))
        elif 'playlist' in event:
            # Only numeric state crosses this boundary. Files stay in the tab.
            mode, *args = event['playlist']
            if (mode, len(args)) not in ((20, 5), (21, 3)) or not all(type(v) is int for v in args):
                raise ValueError('playlist')
            return self.app.engine.run(mode, *args)[0]
        elif 'width' in event:
            self.width = max(160, min(5000, event['width']))
            self.rows = min(80, max(4, event['height']))
            self.stacked = bool(self.app.engine.run(19, event.get('screenWidth', self.width),
                                                    event.get('screenHeight', 0))[0])
        elif event:
            path = event['path']
            app = self.targets[path]
            self.focus = path
            side = event.get('side', app.side)
            if app.shown and not app.full and side in (0, 1):
                app.side = side
            try:
                if 'tracks' in event:
                    app.tracks(event['folder'], event['tracks'])
                elif 'at' in event:
                    app.visit(event['at'])
                elif 'step' in event:
                    app.scroll(event['step'])
                elif 'search' in event:
                    if event['direction'] == 0:
                        app.find_all(event['search'])
                    else:
                        app.find(event['search'], event['direction'])
                elif 'index' in event:
                    if 0 <= event['index'] < len(app.page.items):
                        if app.page.switcher and app.page.items[event['index']].key != event.get('identity'):
                            return self.update({})
                        app.page.focus = event['index']
                        if event.get('open'):
                            app.activate(app.page.current)
                elif 'key' in event:
                    key = canonical_key(event['key'])
                    if key == 'Fα' and path != '0':
                        self.focus = path.rsplit('/', 1)[0]
                    else:
                        app.press(key)
            except (OSError, ValueError) as exc:
                app.push(paragraphs('Ошибка', str(exc)))
        for app in self.apps.values():
            app.pump()
            app.orient(self.stacked)
        self.targets = {}
        rows = []
        paths = {key: str(i) for i, key in enumerate(self.apps)}
        for row in self.doc.items:
            if row.kind == 'workspace':
                rows.append(dict(child=self.state(row.payload, paths[row.key], self.default)))
            elif row.kind == 'buttons':
                target = paths[row.target]
                if self.apps[row.target].shown:
                    app = self.apps[row.target]
                    cols, leading = app.engine.run(22, self.stacked, row.key == 'keys', len(row.payload))
                    rows.append(dict(buttons=app.oriented(row.payload), path=target, columns=cols, leading=leading,
                                     functions=row.key == 'keys', switchKey=app.hotkeys['terminalsKey'],
                                     toolsKey=app.hotkeys['toolsKey']))
            else:
                rows.append(dict(caption=row.caption))
        if self.focus not in self.targets:
            self.focus = '0'
        return dict(rows=rows, focus=self.focus, styles=self.styles, fonts=self.fonts, font=self.default,
                    polling=any(a.children or (a.transcript and a.transcript.job) for a in self.apps.values()),
                    header=self.doc.source['header']['item'])


class Window(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, content, media):
        self.send_response(200)
        self.send_header('Content-Type', media + '; charset=utf-8')
        self.send_header('Content-Length', str(len(content)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'unsafe-inline'; "
                         "style-src 'unsafe-inline'; img-src data:; media-src blob:; frame-ancestors 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path != '/' or self.headers.get('Host') != self.server.host:
            return self.send_error(404)
        self.reply(window(), 'text/html')

    def do_POST(self):
        if (self.path != '/turn' or self.headers.get('Host') != self.server.host or
                self.headers.get('Origin') != 'http://' + self.server.host or
                self.headers.get('Content-Type') != 'application/json'):
            return self.send_error(403)
        try:
            size = int(self.headers['Content-Length'])
            if not 0 < size < 100000:
                raise ValueError()
            event = json.loads(self.rfile.read(size))
            result = self.server.session.update(event)
        except (ValueError, TypeError, KeyError, IndexError, AttributeError):
            return self.send_error(400)
        self.reply(json.dumps(result).encode(), 'application/json')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp, Engine(sys.argv[1]) as lm:
        with HTTPServer(('127.0.0.1', 0), Window) as server:
            server.host = f'127.0.0.1:{server.server_port}'
            server.session = Session(lm, Path(tmp), example='--example' in sys.argv[2:])
            print('http://' + server.host + '/', flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
