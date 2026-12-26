"""An editor before a mark and an editor in the next declaration."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import random
import sys

from check_restart import call, owner


def check(exe):
    admin, alice, bob = 'A' * 24, 'E' * 24, 'B' * 24
    env = dict(LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_TOKEN=admin, LMX_WWM_SERVICE='root',
               LMX_WWM_PEERS=f'alice={alice},bob={bob}')
    if os.name == 'nt':
        env['SystemRoot'] = os.environ['SystemRoot']
    with owner(exe, env) as port:
        prefix = 'a :[]char "я{note}'
        suffix = 'b :[]char "б{color:red}в{end}"'
        left = prefix + '!"'
        limit = len((left + '\n' + suffix).encode()) + 5

        def create(key):
            return call(port, admin, key, 'create', profile='lmx', pageBytes=limit,
                        text=left + '\n' + suffix)

        doc = create('doc')
        assert doc['cells'] == [left + '\n' + suffix], doc
        x = len('a :[]char "я'.encode())
        y = len('b :[]char "б'.encode())
        assert call(port, alice, 'half', 'open', path='0', offset=x-1)['error'] == 'badPosition'
        a = call(port, alice, 'a', 'open', path='0', offset=x, bias='left')['cursor']
        b = call(port, bob, 'b', 'open', path='0', offset=len(left.encode())+1+y)['cursor']
        gen = random.Random(751)
        rev = 0
        changes = 0
        for i in range(32):
            width = gen.randint(10, 30) if i % 2 == 0 else gen.randint(1, 3)
            left = prefix + gen.choice(['x', 'ю']) * width + '"'
            replacement = left if len(doc['cells']) == 2 else left + '\n' + suffix
            patch = dict(baseRevision=rev, remove=1, cells=[replacement])
            if i == 0:
                with ThreadPoolExecutor(2) as pool:
                    one = pool.submit(call, port, alice, 'raceA', 'edit', cursor=a, **patch)
                    two = pool.submit(call, port, bob, 'raceB', 'edit', cursor=b, **patch)
                    results = [one.result(), two.result()]
                assert sum(r.get('error') == 'staleRevision' for r in results) == 1, results
                result = next(r for r in results if r['ok'])
            else:
                result = call(port, alice, f'edit{i}', 'edit', cursor=a, **patch)
            rev += 1
            assert result['revision'] == rev and result['ok'], result
            full = create(f'full{i}')
            assert result['cells'] == full['cells'], (result, full)
            assert '\n'.join(result['cells']) == left + '\n' + suffix
            changes += int(len(result['cells']) != len(doc['cells']))
            doc = result
            for token, cursor, key, pos in ((alice, a, 'a', x), (bob, b, 'b', len(left.encode())+1+y)):
                snap = call(port, token, key+str(i), 'snapshot', cursor=cursor)
                base = sum(len(page.encode())+1 for page in snap['cells'][:snap['position']])
                assert base + snap['offset'] == pos, (snap, pos)
                assert snap['cells'][snap['position']].encode()[snap['offset']:].startswith(b'{')
        assert changes == 32
        print('PASS 32 splits/joins vs full parse, marked UTF-8, two live offsets, concurrent edits')


if __name__ == '__main__':
    check(Path(sys.argv[1]).resolve())
