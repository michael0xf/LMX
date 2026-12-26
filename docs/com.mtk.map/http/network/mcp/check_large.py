"""T5. Official MCP client on 10 MiB shared with a concurrent human editor."""
import asyncio
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory

from check_sdk import call, connect, tree
from check_collaboration_large import Owner, MIB, checksum
from check_collaboration_link import TOKENS


async def check(exe, folder, stack):
    owner = Owner(exe, folder, stack, journal=False)
    token = 'звезда'.encode()
    stride = 10*MIB // 1000
    payload = (token + b' '*(stride-len(token)))*1000
    payload += b' '*(10*MIB - len(payload))
    owner.upload(payload, False)
    path = owner.path
    for who in ('agent', 'bob'):
        owner.ask('root', 'setRole', path=path, subject=who, role='edit')
    editor = owner.ask('bob', 'open', path=path)['cursor']
    async with connect(exe, owner.port, LMX_WWM_LOCAL='1', LMX_TREE_AGENT_TOKEN=TOKENS['agent']) as client:
        query = dict(path=path, query=token.decode())
        found = await call(client, 'find', fromByte=0, **query)
        assert found['count'] == 1000 and found['beginByte'] == 0, found
        last = await call(client, 'find', fromByte=0, backward=True, **query)
        assert last['beginByte'] == 999*stride, last
        hit = 502*stride
        owner.ask('bob', 'edit', cursor=editor, baseRevision=0, beginByte=hit,
                  endByte=hit+len(token), text='Bob')
        batch = dict(**query, text='X', all=True, baseRevision=found['revision'],
                     requestId='Wsearch_000000000001')
        saved = await call(client, 'replace', **batch)
        assert saved['changed'] == 999 and saved['skipped'] == [hit], saved
        assert saved == await call(client, 'replace', **batch)
        expected = (payload[:hit]+b'Bob'+payload[hit+len(token):]).replace(token, b'X')
        shifted = expected.index(b'Bob')
        assert saved['skippedAt'] == [shifted], saved
        part = await call(client, 'fragment', path=path, beginByte=shifted, endByte=shifted+3)
        assert part['text'] == 'Bob', part
        assert owner.ask('bob', 'exportBegin', path=path)['crc32'] == checksum(expected)
        assert (await call(client, 'find', path=path, query='X'))['count'] == 999
        for action, rev, number in [('undo', 2, 2), ('redo', 3, 3)]:
            response = await call(client, action, path=path, baseRevision=rev,
                                  requestId=f'Wsearch_{number:012d}')
            assert response['revision'] == rev+1 and 'cells' not in response, response
            previous = payload[:hit]+b'Bob'+payload[hit+len(token):]
            model = previous if action == 'undo' else expected
            assert owner.ask('bob', 'exportBegin', path=path)['crc32'] == checksum(model)
        print('PASS MCP 10 MiB, 1000 matches, 999 replacements in one revision, '
              'concurrent editor preserved, one reported conflict, exact retry, personal undo/redo and CRC')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp, ExitStack() as stack:
        asyncio.run(check(tree(), Path(tmp), stack))
