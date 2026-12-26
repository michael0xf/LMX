"""T5. Group undo, projection across archived pages and atomic LMX admission."""
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory

from check_collaboration import session, tree
from check_collaboration_large import Owner, checksum


def small(exe):
    with session(exe) as s:
        # Three logical pages are re-planned only once for this transaction.
        source = '\n'.join(f'{key} :[]char "мяч"' for key in 'abc')
        s.create(source, page_bytes=1)
        s.editor('alice', 'find', query='', error='badQuery')
        assert not s.editor('alice', 'find', query='нет')['found']
        found = s.editor('alice', 'find', query='мяч')
        assert found['count'] == 3
        s.editor('alice', 'replace', query='мяч', text='first', baseRevision=0,
                 beginByte=0, error='noMatch')
        s.editor('alice', 'replace', query='мяч', text='"', baseRevision=0,
                 all=True, error='badTextPage')
        s.verify(source, 0)
        s.request('agent', 'replace', path=s.path, query='мяч', text='x',
                  baseRevision=0, all=True, error='denied')
        reply = s.editor('alice', 'replace', query='мяч', text='ball', all=True,
                         baseRevision=0, request_id='replace')
        assert reply['revision'] == 1 and reply['changed'] == 3
        assert s.editor('alice', 'replace', query='мяч', text='ball', all=True,
                        baseRevision=0, request_id='replace') == reply
        published = source.replace('мяч', 'ball')
        s.verify(published, 1)
        assert s.editor('bob', 'version', revision=0)['text'] == source
        s.editor('alice', 'undo', baseRevision=1)
        s.verify(source, 2)
        s.editor('alice', 'redo', baseRevision=2)
        s.verify(published, 3)
        # A later edit inside the second occurrence must not leave the
        # first or third occurrence half-undone.
        middle = s.editor('bob', 'find', query='ball', fromByte=found['endByte'])['beginByte']
        s.editor('bob', 'replace', query='ball', text='Bob', beginByte=middle, baseRevision=3)
        rejected = s.editor('alice', 'undo', baseRevision=4, error='overlap')
        assert rejected['beginByte'] == middle and rejected['compound']
        edited = published.encode()[:middle]+b'Bob'+published.encode()[middle+4:]
        s.verify(edited.decode(), 4)
        s.editor('bob', 'undo', baseRevision=4)
        s.editor('alice', 'undo', baseRevision=5)
        s.verify(source, 6)
        print('PASS T5 invalid LMX refused atomically, grouped history, undo conflict and retry')

    with session(exe) as s:
        # Undoing a deletion has several insertions at the same byte.
        path = s.request('root', 'create', profile='text', text='xaaaaay')['path']
        c = s.request('alice', 'open', path=path)['cursor']
        s.cursors['alice'] = c
        assert s.editor('alice', 'replace', query='aa', text='', all=True,
                        baseRevision=0)['changed'] == 2
        assert s.editor('alice', 'snapshot')['cells'] == ['xay']
        assert s.editor('alice', 'undo', baseRevision=1)['cells'] == ['xaaaaay']
        assert s.editor('alice', 'redo', baseRevision=2)['cells'] == ['xay']
        changed = s.editor('alice', 'replace', query='a', text='a', all=True, baseRevision=3)
        assert changed['changed'] == 0 and changed['revision'] == 3
        print('PASS T5 adjacent deletions, repeated positions, no-op replace')


def archived(exe):
    with TemporaryDirectory() as scratch, ExitStack() as stack:
        c = Owner(exe, Path(scratch), stack, True)
        ask = c.ask
        original = b'target '*3 + b'\n' + b'x'*40000 + b' target!\n'
        c.upload(original, restart=False)
        path = c.path
        for who, role in [('alice','edit'), ('bob','edit'), ('agent','edit'), ('agent2','suggest')]:
            ask('root', 'setRole', path=path, subject=who, role=role)
        a = ask('alice', 'open', path=path)['cursor']
        b = ask('bob', 'open', path=path)['cursor']
        old_pos = original.rindex(b'target')
        proposal = ask('agent2', 'propose', path=path, baseRevision=0, beginByte=old_pos,
                       endByte=old_pos+6, text='offer')
        # A mutation before each of two archive boundaries leaves different
        # conflicts, with insertions on both sides of the remaining targets.
        state = original
        for i in range(197):
            if i == 0:
                left, right, value = 7, 13, b'b'
            elif i == 64:
                left = state.index(b'target', state.index(b'target')+6)
                right, value = left+6, b'c'
            else:
                left, right, value = 0, 0, b'_'
            assert ask('bob', 'edit', cursor=b, baseRevision=i, beginByte=left, endByte=right,
                       text=value.decode())['revision'] == i+1
            state = state[:left]+value+state[right:]
        c.port = c.run.start()
        # The first stale target changed in an archived page. The last
        # target is untouched and translates through both pages.
        ask('alice', 'edit', cursor=a, baseRevision=0, beginByte=7, endByte=13,
            text='bad', error='staleRevision')
        assert ask('alice', 'presence', cursor=a, baseRevision=197,
                   caret=0)['proposal']['beginByte'] == state.rindex(b'target')
        reply = ask('agent', 'replace', path=path, query='target', text='new',
                    baseRevision=0, all=True)
        assert reply['revision'] == 198 and reply['changed'] == 2, reply
        assert reply['skipped'] == [7,14], reply
        result = state.replace(b'target', b'new')
        assert ask('bob', 'exportBegin', cursor=b)['crc32'] == checksum(result)
        ask('alice', 'accept', cursor=a, baseRevision=198,
            proposalId=proposal['proposalId'], error='staleProposal')
        ask('alice', 'reject', cursor=a, baseRevision=198, proposalId=proposal['proposalId'])
        grant = ask('root', 'setRole', path=path, subject='agent', role='read')
        assert grant['mask'] == 1
        ask('agent', 'undo', path=path, baseRevision=198, error='denied')
        ask('root', 'setRole', path=path, subject='agent', role='edit')
        undo = ask('agent', 'undo', path=path, baseRevision=198)
        assert 'cells' not in undo and 'text' not in undo and undo['revision'] == 199
        assert ask('bob', 'exportBegin', cursor=b)['crc32'] == checksum(state)
        assert ask('agent', 'redo', path=path, baseRevision=199)['revision'] == 200
        assert ask('agent', 'exportBegin', path=path)['crc32'] == checksum(result)
        # Accept a remote suggestion beyond 32 KiB, restore the initial
        # version and undo that restore after another checkpoint.
        pos = result.rindex(b'new')
        p = ask('agent2', 'propose', path=path, baseRevision=200, beginByte=pos, endByte=pos+3, text='OK')
        answer = ask('alice', 'accept', cursor=a, baseRevision=200, proposalId=p['proposalId'])
        assert answer['revision'] == 201 and answer['caret'] == pos+2
        restored = ask('alice', 'restore', cursor=a, revision=0, baseRevision=201)
        assert restored['revision'] == 202
        assert ask('bob', 'exportBegin', cursor=b)['crc32'] == checksum(original)
        c.port = c.run.start()
        assert ask('alice', 'undo', cursor=a, baseRevision=202)['revision'] == 203
        assert ask('bob', 'exportBegin', cursor=b)['crc32'] == checksum(result[:pos]+b'OK'+result[pos+3:])
        print('PASS T5 archived conflict positions, agent rights and undo, remote suggestions, restore')


if __name__ == '__main__':
    exe = tree()
    small(exe)
    archived(exe)
