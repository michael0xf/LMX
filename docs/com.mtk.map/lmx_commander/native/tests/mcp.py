"""Exercise the real terminal, the local API and HTTP in one owner process."""
import http.client
import json
from pathlib import Path
import secrets
import socket
import sys
import tempfile
import time
from api import exchange, fields
from terminal import Terminal


def check(exe, sdl):
    device = Terminal
    if sdl:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'gui'))
        from check_live import Sdl
        device = Sdl
    with tempfile.TemporaryDirectory() as work:
        root = Path(work).resolve()
        left, right = root / 'Left', root / 'Right'
        left.mkdir()
        right.mkdir()
        item, dest = left / 'note.txt', right / 'copy.txt'
        item.write_text('hello')
        read, write = secrets.token_hex(20), secrets.token_hex(20)
        with socket.socket() as s:
            s.bind(('127.0.0.1', 0))
            port = s.getsockname()[1]
        pipe = root / 'agent'
        term = device(exe, root, LMX_COMMANDER_PIPE=str(pipe), LMX_MCP_TOKEN=read,
                        LMX_MCP_WRITE_TOKEN=write, LMX_COMMANDER_MCP_PORT=str(port),
                        LMX_MCP_CATALOGUE=str(exe.with_suffix('.sqlite')))

        def request(key, method, params):
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=8)
            try:
                data = dict(jsonrpc='2.0', method=method, params=params, id=1)
                conn.request('POST', '/mcp', json.dumps(data),
                             {'Content-Type': 'application/json', 'Authorization': 'Bearer ' + key})
                response = conn.getresponse()
                assert response.status == 200, response.read()
                return json.loads(response.read())['result']
            finally:
                conn.close()

        def call(name, key=read, failed=False, **arguments):
            result = request(key, 'tools/call', dict(name=name, arguments=arguments))
            assert result['isError'] == failed, result
            return result['structuredContent']

        try:
            if not sdl:
                term.resize(180, 26)
            term.wait('note.txt')
            names = {t['name'] for t in request(read, 'tools/list', {})['tools']}
            assert names == {'status', 'describe', 'list', 'tree', 'catalogue'}, names
            assert 'note.txt' in call('list', side='left')['lmx']
            rows = call('catalogue', write)['actions']
            assert len(rows) == 14 and all(row['compiled'] for row in rows), rows
            proposal = dict(source=str(item), target=str(dest))
            call('copy', read, True, **proposal)
            call('copy', write, True, confirm=True, **proposal)
            assert call('copy', write, **proposal)['status'] == 'pending'
            term.wait('Y Confirm')
            state = call('status')['lmx'] if sdl else exchange(term, pipe, fields('status'))
            assert 'phase: 1' in state, state
            call('confirm', write, True)
            assert not dest.exists()
            term.send('Y')
            until = time.monotonic() + 10
            while time.monotonic() < until:
                term.read_output(.05)
                if dest.exists() and 'phase: 0' in call('status')['lmx']:
                    break
            else:
                raise AssertionError('Commander did not return to idle')
            assert dest.read_bytes() == item.read_bytes()
            print('PASS MCP, catalogue and keyboard-only confirmation in Commander', device.__name__)
        finally:
            term.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) < 2 or sys.argv[2:] not in ([], ['--sdl']):
        raise SystemExit('mcp.py EXECUTABLE [--sdl]')
    check(Path(sys.argv[1]).resolve(), sys.argv[2:] == ['--sdl'])
