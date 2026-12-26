"""T2. Old undo/redo stacks and pending suggestions cross encrypted pages."""
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory

from check_collaboration import same, span, tree
from check_collaboration_link import Run, TOKENS
from check_restart import call


def check(exe, folder):
    with ExitStack() as owner:
        run = Run(exe, folder, owner, 117, 0, 0)
        run.env['LMX_TREE_COMPACT'] = '64'
        port = run.start()
        source = run.text()
        path = call(port, TOKENS['root'], 'new', 'create', profile='lmx',
                    pageBytes=55, text=source)['path']
        assert call(port, TOKENS['root'], 'grant', 'setRole', path=path, subject='agent2', role='suggest')['ok']
        a = call(port, TOKENS['alice'], 'openA', 'open', path=path)['cursor']
        b = call(port, TOKENS['bob'], 'openB', 'open', path=path)['cursor']
        index = 0

        def edit(who, op, **params):
            nonlocal index
            index += 1
            result = call(port, TOKENS[who], f'Wtest_{index:012d}', op,
                          cursor=a if who == 'alice' else b, **params)
            assert result['ok'], (who, op, result)
            return result

        edit('alice', 'edit', baseRevision=0, text='two!', **span(source, 'two'))
        suggestion = call(port, TOKENS['agent2'], 'offer', 'propose', path=path,
                          baseRevision=1, text='vier', **span(source.replace('two','two!'), 'four'))
        assert suggestion["ok"], suggestion
        current = source.replace('two', 'two!')
        for i in range(2, 260):
            new = 'ONE!'+str(i)
            old = 'one' if i == 2 else 'ONE!'+str(i-1)
            edit('bob', 'edit', baseRevision=i-1, text=new, **span(current, old))
            current = current.replace(old, new)
        owner.close()
        port = run.start()
        current = current.replace('two!', 'two')
        same(edit('alice', 'undo', baseRevision=259), current, 260)
        owner.close()
        port = run.start()
        current = current.replace('two', 'two!')
        same(edit('alice', 'redo', baseRevision=260), current, 261)
        current = current.replace('four', 'vier')
        same(edit('bob', 'accept', baseRevision=261, proposalId=suggestion['proposalId']), current, 262)
        same(edit('alice', 'restore', baseRevision=262, revision=0), source, 263)
        same(edit('alice', 'undo', baseRevision=263), current, 264)
        owner.close()
        port = run.start()
        assert call(port, TOKENS['alice'], 'version', 'version', path=path, revision=1)['text'] == source.replace('two','two!')
        print('PASS disk undo, redo after restart, reproject proposal, restore and undo restore')
        for _ in range(64):
            edit('bob', 'move', position=0)
        owner.close()
        pages = list((folder/'data').glob('*.?????????'))
        assert len(pages) >= 2
        for file in pages:
            data = file.read_bytes()
            assert b'ONE!' not in data
            file.write_bytes(bytes([data[0] ^ 1]) + data[1:])
        owner.close()
        port = run.start()
        same(call(port, TOKENS['alice'], 'latest', 'snapshot', path=path), current, 264)
        damaged = call(port, TOKENS['alice'], 'readold', 'version', path=path, revision=1)
        assert damaged.get('error') == 'historyUnavailable', damaged
        print('PASS startup reads no old pages, damaged pages fail on use')


if __name__ == '__main__':
    with TemporaryDirectory() as scratch:
        check(tree(), Path(scratch))
