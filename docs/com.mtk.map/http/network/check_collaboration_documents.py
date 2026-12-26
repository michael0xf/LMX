"""Private documents, one-time invitations and persisted revocation."""
import os
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from check_collaboration import session, tree
from test_keys import system_env


def check(exe, folder, compact):
    keys, data = folder / 'keys', folder / 'data'
    if os.name != 'nt':
        for item in keys, data:
            item.mkdir(mode=0o700)
    options = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data),
                   LMX_TREE_COMPACT=str(compact))
    run([exe], env=dict(system_env(), LMX_TREE_MODE='journal-init', **options),
        check=True, timeout=30)
    title, text = 'Проект', 'План'
    code, other = 'a7' * 12, 'bf' * 12
    with session(exe, **options) as s:
        path = s.request('root', 'create', title='Черновик', profile='text', text=text)['path']
        s.request('root', 'rename', path=path, title=title)
        assert title not in str(s.request('bob', 'snapshot'))
        s.request('bob', 'open', path=path, error='denied')
        s.request('bob', 'invite', path=path, code=code, role='edit', error='denied')
        s.request('root', 'invite', path=path, code=code, role='edit')
        s.request('root', 'invite', path=path, code=other, role='suggest')
        s.request('bob', 'redeem', path=path, code=code, error='badInvite')
    with session(exe, **options) as joined:
        joined.serial = s.serial
        joined.request('bob', 'redeem', path=path, code=other)
        joined.request('alice', 'redeem', path=path, code=other, error='badInvite')
        listing = joined.request('bob', 'documents')['documents']
        assert len(listing) == 1 and listing[0]['title'] == title
        assert not joined.request('alice', 'documents')['documents']
        doc = joined.request('bob', 'open', path=path)
        assert doc['title'] == title and doc['cells'] == [text]
        joined.request('bob', 'rename', path=path, title='Чужой', error='denied')
        people = joined.request('root', 'members', path=path)['people']
        assert {p['name']: p['mask'] for p in people} == {'root': 15, 'bob': 9}, people
        joined.request('root', 'invite', path=path, code=code, role='edit')
        joined.request('root', 'setRole', path=path, subject='bob', role='none')
        joined.request('bob', 'snapshot', cursor=doc['cursor'], error='denied')
    with session(exe, **options) as resumed:
        resumed.serial = joined.serial
        for who, attempt in [('alice', code), ('bob', other)]:
            resumed.request(who, 'redeem', path=path, code=attempt, error='badInvite')
            resumed.request(who, 'open', path=path, error='denied')
            assert title not in str(resumed.request(who, 'snapshot'))
        assert resumed.request('root', 'snapshot', path=path)['cells'] == [text]
    print('PASS private title, invitation replacement, single use, revoke + restart, compact', compact)


if __name__ == '__main__':
    for interval in (1000, 3):
        with TemporaryDirectory() as temp:
            check(tree(), Path(temp), interval)
