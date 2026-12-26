"""R5. Retried requests and live permissions, through a checkpoint and a relay."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os

from check_collaboration import KEYS, session, span, tree
from check_restart import call, owner
from test_keys import system_env


def revoked(exe, work, compact):
    keys, data = work / 'keys', work / 'data'
    if os.name != 'nt':
        for folder in keys, data:
            folder.mkdir(mode=0o700)
    env = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data),
               LMX_WWM_ROLES='alice=edit,bob=edit,agent=suggest', LMX_TREE_COMPACT=str(compact))
    run([exe], env=dict(system_env(), LMX_TREE_MODE='journal-init', **env),
        check=True, timeout=30)
    with session(exe, **env) as s:
        text = 'a :int 1\nb :int 2'
        s.create(text)
        patch = dict(request_id='modify', baseRevision=0, text='7', **span(text, '1'))
        changed = s.editor('bob', 'edit', **patch)
        assert changed['revision'] == 1
        previous = s.editor('bob', 'snapshot', request_id='cached')
        assert previous['cells'] == ['a :int 7\nb :int 2']
        original = s.request('root', 'open', path=s.path)['cursor']
        s.editor('alice', 'presence', baseRevision=1, caret=0)
        s.request('agent', 'fragment', path=s.path, beginByte=7, endByte=8)
        frame = s.request('root', 'presence', cursor=original, baseRevision=1, caret=1)
        assert frame['mask'] == 15
        assert {p['subject']: p['caret'] for p in frame['people']} == {
            'root': 1, 'agent': 7, 'alice': 0}, frame
        s.request('root', 'setRole', subject='bob', role='none', path=s.path)
        assert 'cells' not in s.editor('bob', 'snapshot', request_id='cached', error='denied')
        assert 'cells' not in s.editor('bob', 'edit', error='denied', **patch)
    with session(exe, **env) as r:
        r.serial, r.cursors, r.path = s.serial, s.cursors, s.path
        assert 'cells' not in r.editor('bob', 'edit', error='denied', **patch)
        r.editor('bob', 'version', revision=0, error='denied')
        r.editor('bob', 'presence', baseRevision=0, caret=0, error='denied')
        # Releasing the handle must not disclose the snapshot.
        closed = r.editor('bob', 'close')
        assert 'cells' not in closed, closed
        frame = r.editor('alice', 'presence', baseRevision=1, caret=0)
        assert [p['name'] for p in frame['people']] == ['alice'], frame
        assert frame['lastAuthor'] == 'bob'
        assert r.editor('alice', 'version', revision=0)['text'] == text
        print('PASS revocation before retries, no snapshot on close, ephemeral participants, compact', compact)


def mounted(exe):
    token, edge = 'D'*24, 'K'*24
    env = dict(system_env(), LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='desk', LMX_WWM_TOKEN=token, LMX_WWM_PEERS='root='+edge,
               LMX_WWM_ROLES='root/alice=edit,root/agent=read')
    with owner(exe, env) as desk, session(exe, LMX_WWM_LINKS=f'desk=127.0.0.1:{desk}/{edge}') as s:
        assert s.request('root', 'attach', target='desk')['path'] == '0'
        assert call(desk, token, 'doc', 'create', profile='lmx', text='a :int 1')['path'] == '0'
        key = s.request('alice', 'open', path='0.0')['cursor']
        s.request('alice', 'presence', baseRevision=0, cursor=key, caret=7)
        rows = s.request('agent', 'documents', path='0')['documents']
        assert rows == [dict(path='0.0', revision=0)], rows
        assert s.request('agent', 'fragment', path='0.0', around='alice', radius=1)['text'] == ' 1'
        old = dict(path='0.0', request_id='sameRead')
        assert s.request('agent', 'snapshot', **old)['cells'] == ['a :int 1']
        assert call(desk, token, 'block', 'setRole', path='0', subject='root/agent', role='none')['ok']
        assert 'cells' not in s.request('agent', 'snapshot', error='denied', **old)
        assert s.request('agent', 'documents', path='0')['documents'] == []
        print('PASS mounted document, scoped participant, stale relay receipt refused')


if __name__ == '__main__':
    app = tree()
    for every in (0, 4):
        with TemporaryDirectory() as directory:
            revoked(app, Path(directory), every)
    mounted(app)
