"""Black-box test with the official Python MCP client. No bridge imports."""
import asyncio
from contextlib import asynccontextmanager
import json
from pathlib import Path
import subprocess
import sys
from datetime import timedelta
from tempfile import TemporaryDirectory

from mcp import ClientSession, McpError, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from check_collaboration import KEYS, session, span, tree
from check_restart import owner
from test_keys import client_exe, make_keys, system_env


@asynccontextmanager
async def connect(exe, port, **settings):
    options = StdioServerParameters(command=sys.executable, args=[
        '-I', '-B', str(HERE / 'agent.py'), str(client_exe(exe))],
        env=dict(LMX_TREE_IP='127.0.0.1', LMX_TREE_PORT=str(port), **settings))
    async with stdio_client(options) as (rx, tx):
        async with ClientSession(rx, tx, read_timeout_seconds=timedelta(seconds=75)) as client:
            hello = await client.initialize()
            assert hello.serverInfo.name == 'mix-documents'
            assert hello.capabilities.tools is not None
            await client.send_ping()
            yield client


async def call(client, tool, *, denied=False, **args):
    response = await client.call_tool(tool, args)
    result = response.structuredContent
    assert result == json.loads(response.content[0].text)
    assert response.isError is denied and result['ok'] is not denied, (tool, result)
    if denied:
        assert result['error'] == 'denied' and not {'cells', 'text', 'revisions'} & result.keys(), result
    return result


async def check(exe):
    print('MCP client executable:', client_exe(exe))
    with session(exe, LMX_WWM_ROLES='alice=edit,bob=edit,agent=read') as s:
        start = 'a :[]char "утро"\nb :int 2'
        s.create(start)
        bounds = span(start, 'утро')
        s.editor('bob', 'presence', baseRevision=0, caret=bounds['beginByte'])
        path = s.path
        access = dict(LMX_WWM_LOCAL='1', LMX_TREE_AGENT_TOKEN=KEYS['agent'])

        def role(level):
            s.request('root', 'setRole', path=path, subject='agent', role=level)

        async with connect(exe, s.port, **access) as client:
            listing = await client.list_tools()
            names = {t.name for t in listing.tools}
            assert names == {'documents', 'fragment', 'watch', 'propose', 'patch',
                             'revisions', 'version', 'snapshot', 'find', 'replace', 'undo', 'redo'}, names
            for name, args in [('restore', {}), ('fragment', dict(path=path, **bounds, op='setRole')),
                               ('watch', dict(path=path, since=True)),
                               ('find', dict(path=path, query='a', backward=1)),
                               ('replace', dict(path=path, query='a', all=False, text='b',
                                                requestId='missing', baseRevision=0))]:
                try:
                    await client.call_tool(name, args)
                except McpError as exc:
                    assert exc.error.code == -32602
                else:
                    raise AssertionError(name)
            docs = await call(client, 'documents')
            assert any(d['path'] == path for d in docs['documents'])
            assert (await call(client, 'fragment', path=path, **bounds))['text'] == 'утро'
            assert 'утро' in (await call(client, 'fragment', path=path, around='bob', radius=8))['text']
            assert not (await call(client, 'watch', path=path, since=0))['changed']
            print('PASS MCP initialization, discovery, validation, polling and UTF-8 fragments')
            patch = dict(path=path, baseRevision=0, text='день', **bounds)
            await call(client, 'propose', requestId='denied1', denied=True, **patch)
            await call(client, 'undo', path=path, baseRevision=0, requestId='undoDeny', denied=True)
            role('suggest')
            await call(client, 'patch', requestId='denied2', denied=True, **patch)
            offer = await call(client, 'propose', requestId='offer', **patch)
            assert offer == await call(client, 'propose', requestId='offer', **patch)
            s.verify(start, 0)
            s.editor('alice', 'accept', baseRevision=0, proposalId=offer['proposalId'])
            assert (await call(client, 'watch', path=path, since=0))['lastAuthor'] == 'agent'
            role('edit')
            change = dict(path=path, requestId='direct', baseRevision=1,
                          text='ночь', **span(start.replace('утро', 'день'), 'день'))
            applied = await call(client, 'patch', **change)
            assert applied['revision'] == 2
        async with connect(exe, s.port, **access) as client:
            assert (await call(client, 'patch', **change)) == applied
            current = start.replace('утро', 'ночь')
            s.verify(current, 2)
            assert '\n'.join((await call(client, 'snapshot', path=path))['cells']) == current
            rows = (await call(client, 'revisions', path=path, skip=0, limit=2))['revisions']
            assert [r['revision'] for r in rows] == [2, 1] and rows[0]['author'] == 'agent', rows
            assert (await call(client, 'version', path=path, revision=0))['text'] == start
            role('none')
            await call(client, 'patch', denied=True, **change)
            await call(client, 'revisions', path=path, denied=True)
            await call(client, 'version', path=path, revision=0, denied=True)
            await call(client, 'snapshot', path=path, denied=True)
            assert not (await call(client, 'documents'))['documents']
            s.verify(current, 2)
            print('PASS MCP proposal, author, edit, reconnect and exact retry, history and live revocation')


async def search(exe):
    with session(exe, LMX_WWM_ROLES='alice=edit,bob=edit,agent=edit') as s:
        text = 'a :[]char "ёж-ёж-ёж"'
        s.create(text)
        args = dict(path=s.path, query='ёж')
        async with connect(exe, s.port, LMX_WWM_LOCAL='1', LMX_TREE_AGENT_TOKEN=KEYS['agent']) as client:
            first = await call(client, 'find', **args)
            assert first['count'] == 3 and first['revision'] == 0
            second = await call(client, 'find', fromByte=first['endByte'], **args)
            back = await call(client, 'find', fromByte=second['beginByte'], backward=True, **args)
            assert first['beginByte'] == back['beginByte'] < second['beginByte']
            s.editor('bob', 'edit', baseRevision=0, beginByte=second['beginByte'],
                     endByte=second['endByte'], text='кит')
            batch = dict(args, all=True, text='лис', requestId='Wmcp_000000000001', baseRevision=0)
            reply = await call(client, 'replace', **batch)
            assert reply['changed'] == 2 and reply['skipped'] == [second['beginByte']], reply
            assert await call(client, 'replace', **batch) == reply
            s.verify('a :[]char "лис-кит-лис"', 2)
            match = await call(client, 'find', path=s.path, query='кит')
            one = await call(client, 'replace', path=s.path, query='кит', all=False,
                             beginByte=match['beginByte'], baseRevision=2, text='кот',
                             requestId='Wmcp_000000000002')
            assert one['changed'] == 1 and not one['skipped'], one
            s.verify('a :[]char "лис-кот-лис"', 3)
            undo = dict(path=s.path, baseRevision=3, requestId='Wmcp_000000000003')
            moved = await call(client, 'undo', **undo)
            assert moved == await call(client, 'undo', **undo)
            assert moved['revision'] == 4 and not {'cells', 'text'} & moved.keys()
            s.verify('a :[]char "лис-кит-лис"', 4)
            await call(client, 'redo', path=s.path, baseRevision=4, requestId='Wmcp_000000000004')
            s.verify('a :[]char "лис-кот-лис"', 5)
            s.request('root', 'setRole', path=s.path, subject='agent', role='read')
            await call(client, 'replace', denied=True, **dict(batch, requestId='Wmcp_000000000005',
                                                               baseRevision=5))
            s.request('root', 'setRole', path=s.path, subject='agent', role='none')
            await call(client, 'find', denied=True, **args)
            print('PASS MCP next/previous, concurrent replace-all, retry, single replacement, revocation')


async def full(exe):
    """The agent can retry a pending edit, only the owner can add slots."""
    with session(exe, LMX_WWM_ROLES='alice=edit,bob=edit,agent=edit') as s:
        s.create('a :int 1')
        status = s.request('root', 'receiptStatus')
        assert status['slots'] == 4096
        for _ in range(status['slots'] - status['used']):
            s.request('root', 'node')
        access = dict(LMX_WWM_LOCAL='1', LMX_TREE_AGENT_TOKEN=KEYS['agent'])
        async with connect(exe, s.port, **access) as client:
            for name in ('receiptStatus', 'reserveReceipts'):
                try:
                    await client.call_tool(name, {})
                except McpError as error:
                    assert error.error.code == -32602
                else:
                    raise AssertionError(name)
            edit = dict(path=s.path, beginByte=7, endByte=8, text='5',
                        requestId='Wagent_000000000025', baseRevision=0)
            response = await client.call_tool('patch', edit)
            problem = response.structuredContent
            assert response.isError and problem == json.loads(response.content[0].text)
            assert problem['error'] == 'receiptLimit' and 'owner' in problem['message'], problem
            assert problem['nextSlots'] == 8192
            assert not (await call(client, 'watch', path=s.path, since=0))['changed']
            assert (await call(client, 'fragment', path=s.path, beginByte=7, endByte=8))['text'] == '1'
            s.request('root', 'reserveReceipts', slots=problem['nextSlots'])
            done = await call(client, 'patch', **edit)
            assert done['revision'] == 1 and done == await call(client, 'patch', **edit)
            s.verify('a :int 5', 1)
            print('PASS MCP receipt limit, live reads, owner-only extension and exact retry')


async def channel(exe):
    with TemporaryDirectory() as folder:
        keys = make_keys(exe, folder)
        env = dict(system_env(), LMX_TREE_MODE='node', LMX_WWM_TREE='1', LMX_WWM_SERVICE='root',
                   LMX_WWM_BIND='127.0.0.1', LMX_TREE_CHANNEL=str(keys['root']), LMX_TREE_ROLES='or---')
        with owner(exe, env) as port:
            # Only the setup call uses the owner's key. The MCP process has its own reader slot.
            config = dict(system_env(), LMX_TREE_MODE='admin', LMX_TREE_PORT=str(port),
                          LMX_TREE_CHANNEL=str(keys['root']))
            made = subprocess.run([client_exe(exe)], env=config, input=(
                b'{"id":"setup","op":"create","profile":"lmx","text":"a :int 1","pageBytes":32}\n'),
                stdout=subprocess.PIPE, timeout=60, check=True)
            assert json.loads(made.stdout)['path'] == '0'
            async with connect(exe, port, LMX_TREE_AGENT_CHANNEL=str(keys['alice'])) as client:
                assert (await call(client, 'version', path='0', revision=0))['text'] == 'a :int 1'
                await call(client, 'propose', path='0', baseRevision=0, beginByte=7, endByte=8,
                           text='2', requestId='limited', denied=True)
                print('PASS MCP with an independent pinned channel and a read-only slot')


if __name__ == '__main__':
    exe = tree()
    asyncio.run(check(exe))
    asyncio.run(search(exe))
    asyncio.run(full(exe))
    asyncio.run(channel(exe))
