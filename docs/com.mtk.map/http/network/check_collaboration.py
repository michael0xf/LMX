"""R1. Real WWM owner and two editors. Later checks reuse this small HTTP driver."""
from contextlib import contextmanager
from http.client import HTTPException
from pathlib import Path
import sys
from time import monotonic, sleep

from check_restart import call, owner
from test_keys import system_env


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


def people(reply, who, positions):
    rows = reply['people']
    assert len(rows) == len(positions), (reply, positions)
    assert {p['name']: p['caret'] for p in rows} == positions, (reply, positions)
    assert all(p['self'] is (p['name'] == who) for p in rows), reply


def check(exe):
    with session(exe, LMX_WWM_PRESENCE_TTL='2') as s:
        text = 'a :[]char "я"\nb :[]char "ю{note}"'
        doc = s.create(text, page_bytes=len(text.encode()))
        assert len(doc['cells']) == 1
        a = span(text, 'я')['beginByte']
        b = span(text, '{note}')['beginByte']
        s.editor('alice', 'presence', baseRevision=0, caret=a)
        initial = s.editor('bob', 'presence', baseRevision=0, caret=b)
        assert 'cells' not in initial and initial['caret'] == b, initial
        people(initial, 'bob', dict(alice=a, bob=b))
        # An insertion above Bob splits the page. His late poll must not
        # reset his position to an offset measured in the previous revision.
        patch = 'много букв я'
        saved = s.edit('alice', 0, text, 'я', patch)
        text = text.replace('я', patch)
        same(saved, text, 1)
        assert len(saved['cells']) == 2, saved
        b = span(text, '{note}')['beginByte']
        stale = s.editor('bob', 'presence', baseRevision=0, caret=0)
        same(stale, text, 1)
        assert stale['caret'] == b and stale['lastAuthor'] == 'alice', stale
        a = span(text, 'я')['beginByte']
        fresh = s.editor('alice', 'presence', baseRevision=1, caret=a)
        assert fresh['revision'] == 1 and 'cells' not in fresh, fresh
        people(fresh, 'alice', dict(alice=a, bob=b))
        # A second author and a merge back into a single page.
        saved = s.edit('bob', 1, text, patch, 'ё')
        text = text.replace(patch, 'ё')
        same(saved, text, 2)
        assert len(saved['cells']) == 1, saved
        a = span(text, 'ё')['beginByte']
        b = span(text, '{note}')['beginByte']
        latest = s.editor('alice', 'presence', baseRevision=2, caret=a)
        assert latest['lastAuthor'] == 'bob', latest
        people(latest, 'alice', dict(alice=a, bob=b))
        s.editor('bob', 'presence', baseRevision=2, caret=b, leave=True)
        people(s.editor('alice', 'presence', baseRevision=2, caret=a), 'alice', {'alice': a})
        s.editor('bob', 'presence', baseRevision=2, caret=b)
        people(s.editor('alice', 'presence', baseRevision=2, caret=a), 'alice', dict(alice=a, bob=b))
        # Bob's process vanishes. Keep Alice active until the server drops Bob.
        deadline = monotonic() + 6
        while monotonic() < deadline:
            sleep(.25)
            active = s.editor('alice', 'presence', baseRevision=2, caret=a)
            if len(active['people']) == 1:
                break
        people(active, 'alice', {'alice': a})
        assert active['lastAuthor'] == 'bob', active
        s.verify(text, 2)
        print('PASS R1 UTF-8 peer caret across split/join, stale poll, authors, leave and timeout')


if __name__ == '__main__':
    check(tree())
