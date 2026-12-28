"""Run with an NC_SDL_CHECK=1 Commander. No external endpoints or credentials."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from threading import Event, Thread

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'gui'))
from check_live import Sdl


def tap(ui, label):
    frame = ui.frame()
    for y, row in enumerate(frame.splitlines()):
        if label in row:
            ui.event(f'tap {row.index(label) + len(label) // 2} {y}')
            return
    raise AssertionError((label, frame))


class Local(BaseHTTPRequestHandler):
    def do_POST(self):
        payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        messages = payload['messages']
        assert [m['role'] for m in messages] == ['system', 'user']
        word = messages[1]['content']
        self.server.words.append((payload['model'], word))
        if word == 'спасиибо':
            self.server.ready.set()
            assert self.server.proceed.wait(10)
        answer = {'спасиибо': 'спасибо', 'првиет': 'привет'}[word]
        try:
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream')
            self.end_headers()
            for part in (answer[:3], answer[3:]):
                chunk = {'choices': [{'delta': {'content': part}}]}
                self.wfile.write(b'data: ' + json.dumps(chunk).encode() + b'\n\n')
            self.wfile.write(b'data: [DONE]\n\n')
        except (BrokenPipeError, ConnectionResetError):
            pass  # Moving the caret cancels the request.


def exercise(ui, server, file):
    ui.wait('demo.txt', 5)
    ui.event('Down')
    ui.event('F4')
    ui.wait('хвост', 5)
    tap(ui, '[Kbd]')
    ui.wait('SYS', 5)
    tap(ui, 'RU')
    ui.wait('й', 5)
    tap(ui, 'я')
    ui.wait('яхвост', 5)
    ui.event('portrait')
    ui.wait('Bottom', 5)
    ui.event('snapshot')
    bmp = (ui.tmp / 'sdl.bmp').read_bytes()
    assert bmp[:2] == b'BM'
    assert int.from_bytes(bmp[18:22], 'little') < int.from_bytes(bmp[22:26], 'little', signed=True)
    tap(ui, 'ж')
    ui.wait('яжхвост', 5)
    tap(ui, 'EN')
    tap(ui, ' q ')
    ui.wait('яжqхвост', 5)
    tap(ui, 'Swap')
    tap(ui, 'Space')
    ui.wait('яжq хвост', 5)
    tap(ui, 'AI')
    ui.wait('AI+', 5)
    ui.event('text спасиибо ')
    assert server.ready.wait(4)
    ui.event('text првиет ')
    ui.wait('спасиибо првиет хвост', 4)
    server.proceed.set()
    ui.wait('спасибо привет хвост', 5)
    tap(ui, 'Ctrl')
    tap(ui, ' z ')
    ui.wait('спасибо првиет хвост', 5)
    assert server.words == [('local', 'спасиибо'), ('local', 'првиет')]

    # Even returning to the same caret position must not revive a stale reply.
    server.ready.clear()
    server.proceed.clear()
    ui.event('text спасиибо ')
    assert server.ready.wait(4)
    ui.event('Left')
    ui.event('Right')
    ui.wait('спасиибо хвост', 4)
    server.proceed.set()
    ui.event('text првиет ')
    ui.wait('спасиибо привет', 5)
    ui.event('F2')
    ui.wait('SAVE', 5)
    tap(ui, 'Esc Cancel')
    ui.wait('SYS', 5)
    assert file.read_text(encoding='utf-8') == 'хвост'
    ui.event('F2')
    ui.wait('SAVE', 5)
    tap(ui, 'Y Confirm')
    ui.wait('Saved', 5)
    assert file.read_text(encoding='utf-8') == 'яжq спасибо првиет спасиибо привет хвост'
    ui.event('Alt+K')
    ui.event('Escape')
    ui.wait('[Kbd]', 5)


def run(exe):
    with ThreadingHTTPServer(('127.0.0.1', 0), Local) as server, TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        file = root / 'Left/demo.txt'
        file.write_text('хвост', encoding='utf-8')
        server.words = []
        server.ready, server.proceed = Event(), Event()
        url = f'http://127.0.0.1:{server.server_port}/v1/chat/completions'
        ui = Sdl(str(exe), root, LMX_KEYBOARD_URL=url, LMX_KEYBOARD_MODEL='local')
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            exercise(ui, server, file)
        finally:
            server.proceed.set()
            server.shutdown()
            ui.close()
    print('PASS SDL keyboard, portrait, swap, delayed correction, undo, stale reply, save')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('usage: python3 -B keyboard_sdl.py /path/to/lmx_commander')
    run(Path(sys.argv[1]).resolve())
