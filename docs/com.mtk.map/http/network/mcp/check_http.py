"""Two protocols on the Mix client. Usage: check_http.py TREE MCP_BUILD."""
import ast
from contextlib import closing, contextmanager
from http.client import HTTPConnection
import json
from pathlib import Path
from secrets import token_hex
from subprocess import DEVNULL, PIPE, Popen
import sys
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import agent
from check_collaboration import KEYS, session
from test_keys import client_exe, line


@contextmanager
def listener(build, env):
    with Popen([build / 'product/lmx'], cwd=build, env=env, stdin=DEVNULL, stdout=PIPE) as process:
        try:
            url = urlsplit(line(process).decode().strip())
            assert url.hostname == '127.0.0.1' and url.path == '/mcp', url
            yield url.port
            assert process.poll() is None
        finally:
            process.kill()
            process.wait(timeout=10)


def post(port, key, message):
    text = isinstance(message, str)
    headers = {'Content-Type': 'application/lmx' if text else 'application/json',
               'Authorization': 'Bearer ' + key}
    data = message if text else json.dumps(dict(jsonrpc='2.0', id=47, **message))
    with closing(HTTPConnection('127.0.0.1', port, timeout=20)) as link:
        link.request('POST', '/mcp', data.encode(), headers)
        response = link.getresponse()
        body = response.read().decode()
        assert response.status == 200, (response.status, body)
    if text:
        assert 'correlation: "sample"' in body and 'result:' in body, body
        return json.loads(ast.literal_eval(body.split('json: ', 1)[1]))
    reply = json.loads(body)
    assert reply['id'] == 47 and 'error' not in reply, reply
    return reply['result']


def check(tree, build):
    read, write = token_hex(20), token_hex(20)
    with session(tree, LMX_WWM_ROLES='alice=edit,bob=edit,agent=edit') as doc:
        doc.create('a :int 1')
        env = dict(LMX_TREE_PORT=str(doc.port), LMX_WWM_LOCAL='1', LMX_TREE_AGENT_TOKEN=KEYS['agent'],
                   LMX_MCP_TOKEN=read, LMX_MCP_WRITE_TOKEN=write)
        with listener(build, env) as port:
            visible = post(port, write, dict(method='tools/list'))['tools']
            assert [tool for tool in visible if tool['name'] != 'catalogue'] == agent.TOOLS
            limited = post(port, read, dict(method='tools/list'))['tools']
            assert {t['name'] for t in limited if t['name'] != 'catalogue'} == {
                name for name, schema in agent.BY_NAME.items() if 'requestId' not in schema['required']}

            def call(key, name, params, *, error=False):
                result = post(port, key, dict(method='tools/call', params=dict(name=name, arguments=params)))
                answer = result['structuredContent']
                assert answer == json.loads(result['content'][0]['text']) and result['isError'] == error, result
                return answer

            table = call(read, 'catalogue', {'query': 'TreeClient.command.run'})['actions']
            assert {r['name'] for r in table} == {t['name'] for t in limited} - {'catalogue'}
            assert all(r['compiled'] for r in table), table
            fragment = dict(path=doc.path, beginByte=7, endByte=8)
            assert call(read, 'fragment', fragment)['text'] == '1'
            call(read, 'fragment', dict(fragment, around='alice'), error=True)
            call(write, 'fragment', dict(fragment, op='setRole'), error=True)
            change = dict(fragment, requestId='Wagent_000000000001', text='5', baseRevision=0)
            call(read, 'patch', change, error=True)
            doc.verify('a :int 1', 0)
            updated = call(write, 'patch', change)
            assert updated['revision'] == 1
            assert call(write, 'patch', dict(reversed(list(change.items())))) == updated
            with closing(agent.Client(client_exe(tree), agent.environment(env))) as stdio:
                assert stdio.call('patch', change) == updated
            doc.verify('a :int 5', 1)
            text = f'''message:
    id: "sample"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "fragment"
                arguments:
                    path: "{doc.path}"
                    beginByte: 7
                    endByte: 8
'''
            assert post(port, read, text)['text'] == '5'
            doc.request('root', 'setRole', path=doc.path, subject='agent', role='none')
            denied = call(write, 'fragment', fragment, error=True)
            assert denied['error'] == 'denied' and 'text' not in denied
            print('PASS Mix shared actions, local key, exact HTTP and stdio retry, LMX read and live revocation')


if __name__ == '__main__':
    if len(sys.argv) != 3 or not __debug__:
        raise SystemExit(__doc__)
    check(*[Path(arg).resolve() for arg in sys.argv[1:]])
