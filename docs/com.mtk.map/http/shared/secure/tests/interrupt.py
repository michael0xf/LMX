"""Loopback-only tests of the real client and owner. No keys or codecs here."""
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection, parse_headers
import socket
from time import monotonic

IP = '127.0.0.1'


def _post(port, packet):
    conn = HTTPConnection(IP, port, timeout=5)
    try:
        conn.request('POST', '/wwm', packet, {'Content-Type': 'application/lmx',
                                               'Authorization': 'Bearer v1'})
        reply = conn.getresponse()
        return reply.status, reply.read()
    finally:
        conn.close()


def _damage(packet):
    # Change one character inside the authenticator, away from trailing bits.
    # Keep the length, base64url syntax, packet type and challenge intact.
    return packet[:-4] + (b'B' if packet[-4:-3] == b'A' else b'A') + packet[-3:]


def _relay(listener, port, fault):
    # Exactly one client operation, with two separate HTTP connections.
    # A drop closes the socket before forwarding H/Q or after receiving A/R.
    for request, response in (('H', 'A'), ('Q', 'R')):
        client, _ = listener.accept()
        with client, client.makefile('rb') as src:
            client.settimeout(5)
            assert src.readline() == b'POST /wwm HTTP/1.1\r\n'
            headers = parse_headers(src)
            size = int(headers['Content-Length'])
            assert 0 < size <= 131072
            packet = src.read(size)
            assert len(packet) == size and packet[:1] == request.encode()
            if fault == 'drop' + request:
                return
            damaged = fault == 'change' + request
            status, body = _post(port, _damage(packet) if damaged else packet)
            if damaged:
                assert (status, body) == (403, b'denied')
            else:
                assert status == 200 and body[:1] == response.encode()
            if fault == 'drop' + response:
                return packet
            if fault == 'change' + response:
                body = _damage(body)
            media = 'application/lmx' if status == 200 else 'text/plain'
            head = (f'HTTP/1.1 {status} \r\nConnection: close\r\n'
                    f'Content-Type: {media}\r\nContent-Length: {len(body)}\r\n\r\n')
            client.sendall(head.encode() + body)
            if damaged or fault == 'change' + response:
                return packet


def _via(cluster, message, fault):
    with socket.create_server((IP, 0)) as listener, ThreadPoolExecutor(1) as pool:
        listener.settimeout(60)
        client = cluster.client(1, listener.getsockname()[1])
        try:
            deadline = monotonic() + 90
            relay = pool.submit(_relay, listener, cluster.port, fault)
            answer = cluster.send(client, message, timeout=90)
            return answer, relay.result(timeout=max(0, deadline - monotonic()))
        finally:
            cluster.stop(client)


def check(cluster, cursor, revision):
    def probe(label):
        return dict(id='fault_' + label, op='snapshot', cursor=cursor)

    # Positive control: the same proxy delivers a complete authenticated reply.
    before, _ = _via(cluster, probe('start'), None)
    assert before['ok'] and before['revision'] == revision
    for mode in ('drop', 'change'):
        for kind in 'HAQR':
            fault = mode + kind
            cell = 'fault/' + fault
            edit = dict(id='fault_' + fault, op='edit', cursor=cursor,
                        baseRevision=revision, remove=0, cells=[cell])
            reply, packet = _via(cluster, edit, fault)
            assert reply == {'ok': False, 'error': 'unknown'}, fault

            expected = before['cells'].copy()
            expected.insert(before['position'], cell)
            if kind == 'R':
                # A committed request cannot pass the transport twice, even
                # when the client has not seen an authenticated reply.
                assert _post(cluster.port, packet) == (403, b'denied')
                if mode == 'drop':
                    cluster.restart()
                    assert _post(cluster.port, packet) == (403, b'denied')

            seen = cluster.call(1, probe(fault + '_seen'))
            assert seen['ok'] and seen['revision'] == revision + (kind == 'R'), fault
            assert seen['cells'] == (expected if kind == 'R' else before['cells']), fault

            # Retry identical application bytes under a fresh challenge. Lost R
            # must recover the durable receipt even with a stale baseRevision.
            result = cluster.call(1, edit)
            assert result['ok'] and result['revision'] == revision + 1, fault
            assert result['cells'] == expected, fault
            assert cluster.call(1, edit) == result, fault
            before = cluster.call(1, probe(fault + '_done'))
            revision += 1
            assert before['ok'] and before['revision'] == revision, fault
            assert before['cells'] == expected and expected.count(cell) == 1, fault
    return revision
