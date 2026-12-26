"""Black-box checks. Only the branch process opens its own database."""
from contextlib import contextmanager
from http.client import HTTPConnection
from pathlib import Path
import json
import secrets
import selectors
import subprocess
import sys
import tempfile


@contextmanager
def serve(executable, work, kind, token, peer):
    env = dict(PATH='', LMX_WWM_LOCAL='1', LMX_WWM_SERVICE=kind, LMX_WWM_TOKEN=token,
               LMX_WWM_PEERS='root=' + peer, LMX_WWM_BIND='127.0.0.1')
    with subprocess.Popen([executable], cwd=work, env=env,
                          stdout=subprocess.PIPE, stdin=subprocess.DEVNULL) as child:
        try:
            with selectors.DefaultSelector() as wait:
                wait.register(child.stdout, selectors.EVENT_READ)
                assert wait.select(60), 'startup timed out'
            port = int(child.stdout.readline())
            assert 0 < port < 65536
            yield port
        finally:
            child.kill()
            child.wait(timeout=10)


def call(port, token, key, op, *, denied=False, **fields):
    args = json.dumps(dict(op=op, **fields), separators=(',', ':'))
    literal = json.dumps(args).replace('{', r'\173')
    message = (f'message:\n    id: "{key}"\n    expression:\n'
               f'        wwm:\n            paramsJson: {literal}\n')
    link = HTTPConnection('127.0.0.1', port, timeout=15)
    try:
        link.request('POST', '/wwm', message, {'Content-Type': 'application/lmx',
                                               'Authorization': 'Bearer ' + token})
        reply = link.getresponse()
        body = reply.read().decode()
        if denied:
            assert reply.status == 403 and 'cells' not in body
            return
        assert reply.status == 200, (op, reply.status, body)
        prefix = (f'message:\n    correlation: "{key}"\n    expression:\n'
                  f'        result:\n            json: ')
        assert body.startswith(prefix)
        return json.loads(json.loads(body[len(prefix):].replace(r'\173', '{')))
    finally:
        link.close()


def check(folder, work, kind, op):
    token, peer = secrets.token_hex(24), secrets.token_hex(24)
    exe = folder / kind / 'product' / 'lmx'
    record = dict(number='A11', sku='B12', qty=3, baseRevision=0,
                  _route=kind + '/', _via='editor')
    with serve(exe, work, kind, token, peer) as port:
        call(port, token + 'x', 'none', 'snapshot', denied=True)
        assert call(port, peer, 'a', 'snapshot')['cells'] == []
        assert call(port, peer, 'b', 'edit', cells=['no'])['error'] == 'denied'
        assert call(port, peer, 'c', 'open', cursor='c0')['error'] == 'unknownCursor'
        assert call(port, peer, 'd', op, number='A1', sku='B1', qty=99999)['error'] == 'invalidRequest'
        made = call(port, peer, 'new', op, **record)
        assert made == dict(ok=True, owner=kind, revision=1), made
        assert call(port, peer, 'new', op, **dict(record, qty=4))['error'] == 'idConflict'
        assert call(port, peer, 'e', op, **record)['error'] == 'staleRevision'
        assert call(port, peer, 'f', op, **dict(record, baseRevision=1))['error'] == 'duplicate'
        assert call(port, peer, 'g', op, number='A22', sku='C2', qty=1)['revision'] == 2
    with serve(exe, work, kind, token, peer) as port:
        assert call(port, peer, 'new', op, **record) == made
        cells = call(port, peer, 'h', 'open')['cells']
        assert len(cells) == 2 and 'A11' in cells[0] and 'A22' in cells[1], cells
        assert call(port, peer, 'i', 'snapshot', path='01')['cells'] == cells[1:]
        assert call(port, peer, 'j', 'snapshot', path='2')['error'] == 'noRoute'
        assert call(port, peer, 'k', 'snapshot', path='1.0')['error'] == 'noRoute'
        assert call(port, token, 'l', op, **record)['error'] == 'denied'
    print(kind, 'PASS')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        for branch, command in [('orders', 'createOrder'), ('stock', 'createStock')]:
            work = Path(tmp) / branch
            work.mkdir()
            check(Path(sys.argv[1]).resolve(), work, branch, command)
