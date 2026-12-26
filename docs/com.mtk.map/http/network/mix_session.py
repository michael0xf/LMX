"""Shared HTTP driver for the Python cases still using the session."""
from contextlib import contextmanager
from http.client import HTTPException
from pathlib import Path
import sys
import json
from subprocess import PIPE, Popen

from check_restart import call, owner
from test_keys import client_exe, line, system_env


# Synthetic identities, used only by the temporary loopback owner.
KEYS = dict(root='A' * 24, alice='E' * 24, bob='B' * 24, agent='G' * 24)
EDITORS = ('alice', 'bob')


def tree():
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(f'usage: python3 -B {Path(sys.argv[0]).name} TREE')
    return Path(sys.argv[1]).resolve()


def span(text, token):
    """Return byte bounds of a unique substring, independently of page layout."""
    source, part = text.encode(), token.encode()
    assert part and source.count(part) == 1, (text, token)
    start = source.index(part)
    return dict(beginByte=start, endByte=start + len(part))


def same(snapshot, expected, revision):
    assert snapshot['revision'] == revision, (snapshot, revision)
    assert '\n'.join(snapshot['cells']) == expected, (snapshot, expected)


class Session:
    def __init__(self, port):
        self.port = port
        self.serial = 0
        self.cursors = {}

    def fresh(self):
        self.serial += 1
        return f'mix{self.serial}'

    def request(self, who, op, *, error=None, request_id=None, **params):
        key = request_id or self.fresh()
        try:
            answer = call(self.port, KEYS[who], key, op, **params)
        except (OSError, HTTPException) as exc:
            print(f"Failed {op}, id={key}, part={params.get('part')}, {exc!r}",
                  file=sys.stderr, flush=True)
            raise
        if error is None:
            assert answer['ok'], (who, op, params, answer)
        else:
            assert not answer['ok'] and answer['error'] == error, (who, op, params, answer)
        return answer

    def create(self, text, page_bytes=32):
        doc = self.request('root', 'create', profile='lmx', text=text, pageBytes=page_bytes)
        same(doc, text, 0)
        self.path = doc['path']
        for who in EDITORS:
            opened = self.request(who, 'open', path=self.path)
            same(opened, text, 0)
            self.cursors[who] = opened['cursor']
        return doc

    def editor(self, who, op, **params):
        return self.request(who, op, cursor=self.cursors[who], **params)

    def edit(self, who, revision, source, old, new, **params):
        return self.editor(who, 'edit', baseRevision=revision, text=new,
                           **span(source, old), **params)

    def verify(self, text, revision):
        for who in EDITORS:
            same(self.editor(who, 'snapshot'), text, revision)


@contextmanager
def session(exe, *, trace_owner=None, **options):
    env = dict(system_env(), LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_WWM_TOKEN=KEYS['root'],
               LMX_WWM_PEERS=','.join(f'{k}={v}' for k, v in KEYS.items() if k != 'root'))
    with owner(exe, dict(env, **options), trace=trace_owner) as port:
        yield Session(port)


@contextmanager
def agent(exe, owner):
    # No inherited user or operator settings. Only the agent's own fixture
    # token reaches this process. The text port goes through the HTTP owner.
    env = dict(system_env(), LMX_WWM_LOCAL='1', LMX_TREE_MODE='agent',
               LMX_TREE_IP='127.0.0.1', LMX_TREE_PORT=str(owner.port),
               LMX_TREE_TOKEN=KEYS['agent'])
    with Popen([client_exe(exe)], env=env, stdin=PIPE, stdout=PIPE) as child:
        def ask(op, *, error=None, request_id=None, **params):
            command = dict(id=request_id or owner.fresh(), op=op, **params)
            child.stdin.write(json.dumps(command, ensure_ascii=False).encode() + b'\n')
            child.stdin.flush()
            result = json.loads(line(child))
            if error is None:
                assert result['ok'], (command, result)
            else:
                assert not result['ok'] and result['error'] == error, (command, result)
            return result
        try:
            yield ask
            child.stdin.close()
            assert child.wait(timeout=15) == 0
        finally:
            if child.poll() is None:
                child.kill()
