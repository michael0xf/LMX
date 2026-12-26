"""R3. A separate text client reads the documents, fragments and revisions."""
from contextlib import contextmanager
import json
from subprocess import PIPE, Popen

from check_collaboration import KEYS, same, session, span, tree
from test_keys import client_exe, line, system_env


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


def fragment(reply, revision, source, part):
    assert reply['revision'] == revision and 'cells' not in reply, reply
    assert reply['text'] == part, (reply, part)
    bounds = span(source, part)
    assert all(reply[k] == v for k, v in bounds.items()), (reply, bounds)


def check(exe):
    with session(exe) as s, agent(exe, s) as ask:
        text = 'a :[]char "далеко"\nb :[]char "яю{note}"'
        s.create(text)
        path = s.path
        point = span(text, 'ю')['beginByte']
        s.editor('bob', 'presence', baseRevision=0, caret=point)
        rows = ask('documents')['documents']
        assert any(row['path'] == path and row['revision'] == 0 for row in rows), rows
        assert all('text' not in row and 'cells' not in row for row in rows), rows
        # Both ends of a one-byte radius fall inside UTF-8 characters.
        near = ask('fragment', path=path, around='bob', radius=1)
        fragment(near, 0, text, 'яю')
        part = 'ю{note}'
        wanted = span(text, part)
        fragment(ask('fragment', path=path, **wanted), 0, text, part)
        fragment(s.editor('bob', 'fragment', **wanted), 0, text, part)
        bad = dict(wanted, beginByte=point + 1)
        ask('fragment', path=path, error='badPosition', **bad)
        quiet = ask('watch', path=path, since=0)
        assert quiet['changed'] is False and quiet['revision'] == 0 and 'cells' not in quiet, quiet
        updated = text.replace('далеко', 'рядом')
        same(s.edit('alice', 0, text, 'далеко', 'рядом'), updated, 1)
        event = ask('watch', path=path, since=0)
        assert event['changed'] is True and event['revision'] == 1 and 'cells' not in event, event
        assert 'text' not in event and event['lastAuthor'] == 'alice', event
        assert not s.editor('bob', 'watch', since=1)['changed']
        fragment(ask('fragment', path=path, around='bob', radius=2), 1, updated, 'яю')
        rows = ask('documents')['documents']
        assert any(row['path'] == path and row['revision'] == 1 for row in rows), rows
        s.verify(updated, 1)
        for who in ('bob', 'alice'):
            s.editor(who, 'presence', baseRevision=1, leave=True)
        assert all(row['path'] != path for row in ask('documents')['documents'])
        ask('fragment', path=path, around='bob', radius=2, error='unknownCursor')
        print('PASS R3 agent text client, documents, watch, UTF-8 at a live cursor and byte range')


if __name__ == '__main__':
    check(tree())
