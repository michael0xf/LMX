"""У3. Exhaust independent Mix streams, extend online and recover both generations."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os

from check_collaboration import KEYS, session, tree
from check_restart import call
from check_collaboration_receipts import ticket
from test_keys import system_env


def fill(exe, scratch):
    keys, data = scratch/'keys', scratch/'data'
    if os.name != 'nt':
        for directory in (keys, data):
            directory.mkdir(mode=0o700)
    journal = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data),
                   LMX_TREE_COMPACT='4096', LMX_WWM_ROLES='alice=edit,bob=edit')
    run([exe], env=dict(system_env(), LMX_TREE_MODE='journal-init', **journal),
        check=True, timeout=30)
    with session(exe, **journal) as s:
        create = dict(profile='text', text='one', request_id='initial')
        doc = s.request('root', 'create', **create)
        cursor = s.request('alice', 'open', request_id='opened')['cursor']
        for i in range(4094):
            key = ticket(2, f'desk{i}') if i % 2 else f'old{i}'
            moved = s.request('alice', 'move', request_id=key, cursor=cursor, position=i % 2)
            assert moved['position'] == i % 2
        info = s.request('root', 'receiptStatus')
        assert info['used'] == info['slots'] == 4096 and info['nextSlots'] == 8192, info
        patch = dict(path=doc['path'], baseRevision=0, beginByte=0, endByte=3,
                     text='two', request_id=ticket(1, 'writer'))
        blocked = s.request('bob', 'patch', error='receiptLimit', **patch)
        assert blocked['slots'] == 4096 and 'owner' in blocked['message'], blocked
        assert s.request('bob', 'fragment', path=doc['path'], beginByte=0, endByte=3)['text'] == 'one'
        s.request('alice', 'receiptStatus', error='denied')
        grow = dict(request_id='more', slots=blocked['nextSlots'])
        s.request('alice', 'reserveReceipts', error='denied', **grow)
        s.request('root', 'reserveReceipts', slots=12288, error='badReceiptCapacity')
        assert s.request('root', 'create', **create) == doc
        assert s.request('alice', 'move', request_id=key, cursor=cursor, position=1) == moved
        s.request('alice', 'move', request_id=ticket(1, 'desk4093'), cursor=cursor,
                  position=0, error='receiptExpired')
        reservation = s.request('root', 'reserveReceipts', **grow)
        assert reservation == dict(ok=True, slots=8192)
        assert s.request('root', 'reserveReceipts', **grow) == reservation
        s.request('root', 'reserveReceipts', request_id='more', slots=12288, error='idConflict')
        s.request('root', 'reserveReceipts', slots=8192, error='badReceiptCapacity')
        saved = s.request('bob', 'patch', **patch)
        assert saved['revision'] == 1
        assert s.request('bob', 'patch', **patch) == saved
        assert s.request('root', 'receiptStatus')['used'] == 4098
        print('PASS 4096 independent streams and legacy ids, refusal before execution, '
              'live reads, owner-only expansion, idempotent retry and one new revision')
    # The reservation is in the tail on the first restart, then in the
    # snapshot. Both must preserve the spare slots and the authenticated ids.
    journal['LMX_TREE_COMPACT'] = '2'
    for source in ('tail', 'snapshot'):
        with session(exe, **journal) as s:
            info = s.request('root', 'receiptStatus')
            assert info['used'] == 4098 and info['slots'] == 8192, info
            assert s.request('root', 'reserveReceipts', **grow) == reservation
            assert s.request('root', 'create', **create) == doc
            assert s.request('alice', 'open', request_id='opened')['cursor'] == cursor
            assert s.request('bob', 'patch', **patch) == saved
            s.request('alice', 'move', cursor=cursor, position=0,
                      request_id=ticket(1, 'desk4093'), error='receiptExpired')
            assert s.request('alice', 'move', request_id='old0', cursor=cursor, position=0)['position'] == 0
            assert s.request('alice', 'snapshot', cursor=cursor)['position'] == 1
            assert s.request('bob', 'fragment', path=doc['path'], beginByte=0, endByte=3)['text'] == 'two'
            print(f'PASS {source} recovery with 4098 durable receipts and old replay barriers')
            if source == 'snapshot':
                # Grow again with old rows bound to the document. Revocation must
                # scrub the reply bytes even after copying the scope pointers.
                expanded = s.request('root', 'reserveReceipts', slots=12288)
                assert expanded['slots'] == 12288
                s.request('root', 'setRole', path=doc['path'], subject='bob', role='none')
                denied = s.request('bob', 'patch', error='denied', **patch)
                assert 'cells' not in denied and 'text' not in denied
                assert s.request('root', 'reserveReceipts', **grow) == reservation
                assert s.request('root', 'receiptStatus')['slots'] == 12288
                print('PASS withdrawal after a second extension, original owner receipt still exact')


def bytes_full(exe):
    with session(exe) as s:
        # Read receipts are process-local. Here their bytes, not the count,
        # reach the admission threshold before the next request.
        path = s.request('root', 'create', profile='text', text='a' * 32000)['path']
        for i in range(1200):
            key = f'read{i}'
            answer = call(s.port, KEYS['root'], key, 'snapshot', path=path)
            if not answer['ok']:
                break
        info = s.request('root', 'receiptStatus')
        assert info['used'] < 4096 and info['bytes'] < info['byteLimit'], info
        assert answer.get('error') == 'receiptBudget', answer.get('error')
        assert 'byte' in answer['message'] and answer['byteLimit'] == 32 * 1024 * 1024, answer
        s.request('root', 'reserveReceipts', slots=8192)
        assert s.request('root', 'snapshot', path=path, request_id=key)['cells'] == ['a' * 32000]
        print('PASS byte budget has a separate diagnostic and online extension without a journal')


if __name__ == '__main__':
    exe = tree()
    with TemporaryDirectory() as scratch:
        fill(exe, Path(scratch))
    bytes_full(exe)
