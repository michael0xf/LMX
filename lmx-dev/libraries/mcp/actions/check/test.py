"""A real listener, one owner and two clients, with no third-party dependencies."""
from http.client import HTTPConnection
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
from urllib.parse import urlsplit

read, write = (secrets.token_hex(24) for _ in range(2))


def request(body, key=read, status=200, media='application/json', **headers):
    if not isinstance(body, str):
        body = json.dumps(body)
    conn = HTTPConnection(url.hostname, url.port, timeout=12)
    try:
        headers['Content-Type'] = media
        if key:
            headers['Authorization'] = 'Bearer ' + key
        conn.request('POST', '/mcp', body.encode(), headers)
        reply = conn.getresponse()
        data = reply.read().decode()
        assert reply.status == status, (reply.status, data)
        return data
    finally:
        conn.close()


def rpc(method, params, key=read):
    response = json.loads(request(dict(jsonrpc='2.0', id='one', method=method, params=params), key))
    assert response['id'] == 'one' and response['jsonrpc'] == '2.0', response
    return response['result']


def tools(key):
    return {t['name']: t for t in rpc('tools/list', {}, key)['tools']}


def call(name, key=read, fail=False, **args):
    result = rpc('tools/call', dict(name=name, arguments=args), key)
    assert result['isError'] is fail, result
    assert json.loads(result['content'][0]['text']) == result['structuredContent']
    return result['structuredContent']


def text(name, key=read, fail=False, fields=''):
    body = ('message:\n    id: "one"\n    expression:\n        invoke:\n'
            '            method: "tools/call"\n            params:\n'
            f'                name: "{name}"\n' + fields)
    data = request(body, key, media='application/lmx')
    assert 'correlation: "one"' in data and ('failure:' in data) == fail, data
    return data


def test():
    request({}, None, 403)
    request({}, 'bad', 403)
    request({}, read, 403, Origin='https://example.org')
    request('invalid', read, 400, 'application/lmx')
    request('{"method":"ping","method":"ping"}', read, 400)
    request('x' * 65537, read, 413)
    hello = rpc('initialize', {'protocolVersion': '2025-11-25'})
    assert 'tools' in hello['capabilities']
    assert rpc('ping', {}) == {}
    assert 'get' in tools(read) and 'set' not in tools(read)
    assert tools(write)['set']['inputSchema']['required'] == ['value']
    call('set', fail=True, value=17)
    call('set', write, True, value=True)
    call('set', write, True, value=3.1)
    call('set', write, True, value=2147483648)
    call('set', write, True, value=7, extra=42)
    call('set', write, True)
    call('unknown', write, True)
    request(dict(jsonrpc='2.0', method='tools/call',
                 params=dict(name='set', arguments={'value': 22})), write, 202)
    assert call('get')['value'] == 0
    assert call('set', write, value=41)['value'] == 41
    assert '41' in text('get')
    fields = '                arguments:\n                    value: 42\n'
    text('set', read, True, fields)
    assert call('get')['value'] == 41
    assert '42' in text('set', write, False, fields)
    assert call('get')['value'] == 42
    public = call('catalogue')
    assert {r['name'] for r in public['actions']} == {'catalogue', 'get'}, public
    assert not call('catalogue', query='set')['count']
    rows = call('catalogue', write, query='Set the counter')['actions']
    assert len(rows) == 1 and rows[0]['name'] == 'set' and rows[0]['compiled'], rows
    assert rows[0]['path'] == 'AppActions.action.run' and rows[0]['signature'], rows
    assert call('catalogue', write, query="' OR 1=1")['count'] == 0
    assert 'AppActions.action.run' in text('catalogue')
    print('PASS SQLite catalogue filtered by key, name, description and exact method')
    print('PASS MCP and LMX, shared owner, read/write keys, refusals and notifications')


if __name__ == '__main__':
    directory = Path(sys.argv[1]).resolve()
    with subprocess.Popen([directory/'product/lmx'], cwd=directory, stdout=subprocess.PIPE,
                          env=dict(os.environ, LMX_MCP_TOKEN=read, LMX_MCP_WRITE_TOKEN=write,
                                   LMX_MCP_CATALOGUE=str(directory/'build.sqlite'))) as app:
        try:
            url = urlsplit(app.stdout.readline().decode().strip())
            assert url.hostname == '127.0.0.1' and url.path == '/mcp' and url.port, url
            test()
        finally:
            app.terminate()
