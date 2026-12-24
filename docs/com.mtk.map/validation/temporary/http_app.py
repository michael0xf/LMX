# TEMPORARY — временный клиент. Сервер и обработчики целиком в L2.
"""Start the compiled sample and talk only to its ephemeral loopback port."""
import http.client
import socket
import subprocess
import sys
import time


def check(port):
    def expect(method, path, status, expected, body=None, headers=None):
        c = http.client.HTTPConnection('127.0.0.1', port, timeout=4)
        try:
            c.request(method, path, body, headers or {})
            reply = c.getresponse()
            data = reply.read()
            assert (reply.status, data) == (status, expected), (method, path, reply.status, data[:96])
            assert reply.getheader('Connection') == 'close'
            return reply.headers
        finally:
            c.close()

    headers = expect('GET', '/hello', 200, b'hello')
    assert headers['X-Service'] == 'LMX'
    assert headers['Content-Type'] == 'text/plain; charset=utf-8'
    assert expect('HEAD', '/hello', 200, b'')['Content-Length'] == '5'
    expect('GET', '/hello?a=42&name=%D0%9C%D0%B8%D0%BA%D1%81+%2B+LMX&b', 200, 'Микс + LMX'.encode())
    expect('GET', '/hello?name=', 200, b'')
    for bad in ('%', '%00', '%GG', 'x' * 96):
        expect('GET', '/hello?name=' + bad, 400, b'bad name')
    expect('GET', '/user/42?debug=1', 200, b'42')
    expect('GET', '/user/a%2Fb/details', 200, b'a%2Fb/details')
    assert expect('HEAD', '/user/42', 200, b'')['Content-Length'] == '2'
    assert expect('POST', '/user/42', 405, b'')['Allow'] == 'GET, HEAD'
    for path in ('/user', '/user/', '/users/42', '/user//42', '/user%2F42'):
        expect('GET', path, 404, b'')
    form = {'Content-Type': 'Application/X-WWW-Form-Urlencoded; charset=UTF-8'}
    expect('POST', '/form?name=query', 200, 'Микс + LMX'.encode(),
           b'a=1&name=%D0%9C%D0%B8%D0%BA%D1%81+%2B+LMX&b=2', form)
    expect('POST', '/form', 200, b'', b'name=', form)
    expect('POST', '/form', 200, b'first', b'name=first&name=second', form)
    expect('POST', '/form', 200, b'%2F', b'name=%252F', form)
    expect('POST', '/form', 200, b'x' * 95, b'name=' + b'x' * 95, form)
    for malformed in (b'', b'notname=a', b'name=a\x00b', b'name=ok&other=%00', b'name=%',
                      b'name=%2', b'name=%xy', b'name=' + b'x' * 96):
        expect('POST', '/form', 400, b'bad form', malformed, form)
    for headers in ({}, {'Content-Type': 'text/plain'},
                    {'Content-Type': 'application/x-www-form-urlencoded-no'}):
        expect('POST', '/form', 415, b'form expected', b'name=wrong', headers)
    expect('GET', '/sample', 200, b'ok', headers={'x-SAMPLE': 'ok'})
    expect('GET', '/sample', 400, b'missing X-Sample')
    assert expect('GET', '/raw/%2Fcell', 200, b'cell: 2\n')['Content-Type'] == 'application/lmx'
    expect('GET', '/raw//cell', 404, b'')
    assert expect('GET', '/entry', 405, b'')['Allow'] == 'PUT, PATCH, DELETE'
    for method in ('PATCH', 'PUT'):
        assert expect(method, '/entry', 200, b'{"ok":true}')['Content-Type'] == 'application/json'
    assert 'Content-Length' not in expect('DELETE', '/entry', 204, b'')
    expect('GET', '/check', 200, b'once')
    body = b'\x00\x01\xff' * 4096
    expect('POST', '/echo', 200, body, body=body)
    expect('POST', '/echo', 413, b'', body=b'x' * 65536)
    # Stop halfway through a body. A second connection must remain usable.
    with socket.create_connection(('127.0.0.1', port), timeout=4) as slow:
        slow.sendall(b'POST /echo HTTP/1.1\r\nHost: localhost\r\nContent-Length: 4\r\n\r\na')
        time.sleep(.03)
        expect('GET', '/hello?name=other', 200, b'other')
        slow.sendall(b'\x00bc')
        reply = http.client.HTTPResponse(slow)
        reply.begin()
        assert reply.status == 200 and reply.read() == b'a\x00bc'
    expect('POST', '/finish', 200, b'finished')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('run with assertions enabled')
    with subprocess.Popen([sys.argv[1]], stdout=subprocess.PIPE, text=True) as app:
        try:
            check(int(app.stdout.readline()))
            assert app.wait(timeout=5) == 0
        finally:
            if app.poll() is None:
                app.kill()
    print('http app OK: routes, segment boundary, query, forms, headers, statuses, binary body, two clients, shutdown')
