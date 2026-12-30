"""Windows kit test. Use kit/check.sh TOOL KIT documents on Linux and macOS."""
from contextlib import contextmanager
from pathlib import Path
import json
import runpy
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

# Keep the two existing scripts named check.py independently runnable.
kit = runpy.run_path(str(Path(__file__).with_name('check.py')))
from test_keys import line, system_env

IP = kit['IP']
EXE = '.exe'


def mcp_adapter(folder):
    # As in check.sh, release kits carry a native self-check instead of Python.
    if (folder/'check'/('lmx' + EXE)).is_file():
        folder = Path(__file__).resolve().parents[1]
    adapter = folder/'mcp/agent.py'
    for path in (adapter, adapter.with_name('tools.jsonl')):
        if not path.is_file():
            raise FileNotFoundError(path)
    return adapter


@contextmanager
def client(folder, port, keys, adapter=None):
    program = folder / 'client' / ('lmx' + EXE)
    env = dict(system_env(), LMX_TREE_IP=IP, LMX_TREE_PORT=str(port))
    if adapter is not None:
        args = [sys.executable, '-I', '-B', adapter, program]
        env.update(LMX_TREE_AGENT_CHANNEL=str(keys))
    else:
        args = [program]
        env.update(LMX_TREE_CHANNEL=str(keys), LMX_TREE_MODE='panel')
    with sp.Popen(args, env=env, stdin=sp.PIPE, stdout=sp.PIPE) as proc:
        seq = 0

        def send(packet):
            proc.stdin.write(json.dumps(packet).encode()+b'\n')
            proc.stdin.flush()

        def rpc(method, params):
            nonlocal seq
            seq += 1
            send(dict(jsonrpc='2.0', id=seq, method=method, params=params))
            msg = json.loads(line(proc))
            assert msg['id'] == seq and 'result' in msg, msg
            return msg['result']

        def request(op, denied=False, **options):
            nonlocal seq
            if adapter is not None:
                result = rpc('tools/call', dict(name=op, arguments=options))
                assert result['isError'] is denied, result
                answer = result['structuredContent']
            else:
                seq += 1
                send(dict(op=op, id=f'd{port}_{seq}', **options))
                answer = json.loads(line(proc))
            assert answer['ok'] is not denied, (op, answer)
            if denied:
                assert answer['error'] == 'denied', (op, answer)
            return answer
        try:
            if adapter is not None:
                hello = rpc('initialize', dict(protocolVersion='2025-11-25',
                            capabilities={}, clientInfo=dict(name='kit-check', version='1')))
                assert 'tools' in hello['capabilities']
                send(dict(jsonrpc='2.0', method='notifications/initialized'))
            yield request
        finally:
            proc.stdin.close()
            try:
                proc.wait(timeout=10)
            except sp.TimeoutExpired:
                proc.kill()


def verify(folder, work):
    app = folder / ('lmx' + EXE)
    adapter = mcp_adapter(folder)
    owner, guest, agent = (work/name for name in ('first editor', 'second editor', 'agent'))
    settings = dict(system_env(), LMX_KIT_HOME=str(owner), LMX_WWM_ROLES='agent=edit',
                    LMX_TREE_ROLES='owwww', LMX_SHARE_ROOT=str(work))
    sp.run([app, 'init'], env=settings, cwd=work, check=True, timeout=45)
    with kit['serve'](app, work, None, settings) as port, client(folder, port, owner/'owner') as host:
        doc = host('create', profile='text', text='book', title='Заголовок')
        path = doc['path']
    print('PASS init and private document without a second machine')
    kit['pair_profiles'](app, owner, guest)
    kit['pair_profiles'](app, owner, agent, '-agent')
    kit['pair_profiles'](app, owner, agent, '-agent2')
    with kit['serve'](app, work, None, settings) as port, \
            client(folder, port, owner/'owner') as host, \
            client(folder, port, guest/'guest') as panel, \
            client(folder, port, agent/'agent', adapter=adapter) as bot, \
            client(folder, port, agent/'agent2', adapter=adapter) as other:
        panel('open', path=path, denied=True)
        panel('fsPlaces', machine='', denied=True)
        panel('create', title='Hidden', profile='text', text='x', denied=True)
        assert not bot('documents')['documents']
        bot('fragment', path=path, beginByte=0, endByte=4, denied=True)
        people = host('members', path=path)['people']
        peers = {p['contact']:p['name'] for p in people if 'contact' in p}
        assert set(peers) == {'guest', 'agent', 'agent2'} and len(set(peers.values())) == 3, people
        code = '01ab' * 6
        host('invite', path=path, role='edit', code=code)
        panel('redeem', path=path, code=code)
        doc = panel('open', path=path)
        assert doc['title'] == 'Заголовок' and doc['cells'] == ['book'], doc
        panel('edit', cursor=doc['cursor'], baseRevision=0, beginByte=4, endByte=4, text='s')
        print('PASS paired guest, single document, no file or tree access')
        host('setRole', path=path, subject=peers['agent'], role='suggest')
        row = bot('documents')['documents'][0]
        assert row['path'] == path and row['title'] == 'Заголовок', row
        assert bot('fragment', path=path, beginByte=1, endByte=5)['text'] == 'ooks'
        change = dict(path=path, baseRevision=1, beginByte=0, endByte=1, text='B')
        bot('patch', requestId='readOnly', denied=True, **change)
        proposal = bot('propose', requestId='suggest', **change)
        host('accept', cursor=host('open', path=path)['cursor'], proposalId=proposal['proposalId'], baseRevision=1)
        # Reuse the first agent's request id with a different key. The
        # receipt belongs to one identity and survives a byte-exact retry.
        other('watch', path=path, since=0, denied=True)
        host('setRole', path=path, subject=peers['agent2'], role='edit')
        patch = dict(path=path, baseRevision=2, beginByte=5, endByte=5, text='!', requestId='suggest')
        saved = other('patch', **patch)
        assert other('patch', **patch) == saved and saved['revision'] == 3
        for read in (host, panel, bot, other):
            snapshot = read('fragment', path=path, beginByte=0, endByte=6)
            assert snapshot['revision'] == 3 and snapshot['text'] == 'Books!', snapshot
        print('PASS two panel clients and two MCP agents, distinct grants and exact retry')
        for user in peers.values():
            host('setRole', path=path, subject=user, role='none')
        bot('fragment', path=path, beginByte=0, endByte=5, denied=True)
        panel('snapshot', cursor=doc['cursor'], denied=True)
        print('PASS MCP adapter, separate key, fragment, proposal, acceptance and live revoke')
    with kit['serve'](app, work, None, settings) as port, \
            client(folder, port, owner/'owner') as host, \
            client(folder, port, guest/'guest') as panel:
        assert host('snapshot', path=path)['cells'] == ['Books!']
        panel('open', path=path, denied=True)
    print('PASS accepted text and withdrawn access survive owner restart')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('usage: py -3 -B kit/check_documents.py FOLDER')
    with TemporaryDirectory() as scratch:
        verify(Path(sys.argv[1]).resolve(), Path(scratch).resolve())
