"""Two HTTP editors, standard LMX and ordinary cells under the same owner."""
import os
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

from check_restart import call, owner


def check(exe, work, compact):
    admin, alice, bob = 'A' * 24, 'E' * 24, 'B' * 24
    keys, data = work / 'keys', work / 'data'
    env = dict(LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_WWM_TOKEN=admin,
               LMX_WWM_PEERS=f'alice={alice},bob={bob}',
               LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data))
    if os.name == 'nt':
        env['SystemRoot'] = os.environ['SystemRoot']
    else:
        for folder in (keys, data):
            folder.mkdir(mode=0o700)
    run([exe], env=dict(env, LMX_TREE_MODE='journal-init'), check=True, timeout=30)
    if compact:
        env['LMX_TREE_COMPACT'] = '5'
    pages = ['a :int 1', 'b :[]char "строка{note}!"', 'c :int 3']
    linked = 'value :int 7\nother :@int @value'
    with owner(exe, env) as port:
        def create(key, text, **more):
            return call(port, admin, key, 'create', profile='lmx', text=text, pageBytes=1, **more)

        assert create('mixed', linked, cells=[])['error'] == 'badProfile'
        assert create('spaces', 'x  :int 4')['error'] == 'badText'
        old = call(port, admin, 'old', 'create', cells=[{'profile': 'lmx'}, 5])
        assert old['path'] == '0' and 'profile' not in old
        assert create('linked', linked)['cells'] == [linked]
        doc = create('doc', '\n'.join(pages))
        assert doc['path'] == '2' and doc['profile'] == 'lmx' and doc['cells'] == pages, doc
        assert call(port, admin, 'child', 'create', path='2', cells=[])['error'] == 'textPageOnly'
        a = call(port, alice, 'left', 'open', path='2', position=1, bias='right')['cursor']
        b = call(port, bob, 'right', 'open', path='2', position=2, bias='left')['cursor']
        pages[1] = 'b :[]char "ещё{note}!"'
        patch = dict(cursor=a, baseRevision=0, remove=1, cells=[pages[1]])
        first = call(port, alice, 'one', 'edit', **patch)
        assert first['cells'] == pages and first['revision'] == 1 and first['position'] == 1, first
        assert call(port, bob, 'late', 'edit', cursor=b, baseRevision=0,
                    remove=1, cells=['c :int 8'])['error'] == 'staleRevision'
        pages[2] = 'c :int 8'
        result = call(port, bob, 'two', 'edit', cursor=b, baseRevision=1, remove=1, cells=[pages[2]])
        assert result['revision'] == 2 and result['cells'] == pages, result
        # Cross the LF between two pages without exposing a partial document.
        begin = len(pages[0].encode()) + 1 + len('b :[]char "'.encode())
        end = len('\n'.join(pages).encode()) - 1
        cross = dict(cursor=a, baseRevision=2, beginByte=begin, endByte=end,
                     text='да{note}!"\nc :int 4')
        changed = call(port, alice, 'cross', 'edit', **cross)
        pages[1:] = ['b :[]char "да{note}!"', 'c :int 48']
        assert changed['revision'] == 3 and changed['cells'] == pages, changed
    if compact:
        assert (data / 'vault.alt').exists()
    with owner(exe, env) as port:
        assert call(port, alice, 'one', 'edit', **patch) == first
        assert call(port, alice, 'cross', 'edit', **cross) == changed
        same = call(port, alice, 'repeat', 'edit', cursor=a, baseRevision=3, remove=1, cells=[pages[1]])
        assert same['revision'] == 3 and same['cells'] == pages and same['position'] == 1
        for i, cells in enumerate(([], [5], ['b :int a'], ['a :int 1'], ['b :int  1'], pages)):
            bad = call(port, alice, f'bad{i}', 'edit', cursor=a, baseRevision=3, remove=1, cells=cells)
            assert bad['error'] == 'badTextPage' and bad['revision'] == 3, bad
        snap = call(port, bob, 'read', 'snapshot', cursor=b)
        assert snap['profile'] == 'lmx' and snap['cells'] == pages and snap['revision'] == 3, snap
        old = call(port, bob, 'ordinary', 'open', path='0')
        assert 'profile' not in old and old['cells'] == [{'profile': 'lmx'}, 5]
        assert call(port, bob, 'insert', 'edit', cursor=old['cursor'], baseRevision=0,
                    remove=0, cells=[True])['cells'] == [True, {'profile': 'lmx'}, 5]
    print('PASS two editors, stale and invalid edits, retry, old cells and',
          'checkpoint' if compact else 'journal replay')


if __name__ == '__main__':
    for compact in (False, True):
        with TemporaryDirectory() as folder:
            check(Path(sys.argv[1]).resolve(), Path(folder), compact)
