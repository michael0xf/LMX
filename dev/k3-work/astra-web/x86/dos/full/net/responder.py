#!/usr/bin/env python3
"""QEMU guestfwd. Serve a fixed local resource on the inherited descriptors."""
import os
from pathlib import Path
import ssl
import time

response = b'HTTP/1.1 200 OK\r\nContent-Length: 11\r\nConnection: close\r\n\r\nLMX FreeDOS'
first = os.read(0, 4096)
if first.startswith(b'G'):
    while b'\r\n' not in first and len(first) < 4096:
        data = os.read(0, 4096)
        if not data:
            break
        first += data
    if first.startswith(b'GET /lmx HTTP/'):
        os.write(1, response)
        time.sleep(1)
    raise SystemExit

base = Path(__file__).resolve().parent
server = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
server.load_cert_chain(base / 'TEST.PEM', base / 'TEST.key')
incoming, outgoing = ssl.MemoryBIO(), ssl.MemoryBIO()
pipe = server.wrap_bio(incoming, outgoing, server_side=True)
incoming.write(first)
request = b''
while len(request) < 8192:
    try:
        block = pipe.read(4096)
        if not block:
            break
        request += block
        if b'\r\n\r\n' in request:
            if request.startswith(b'GET /lmx HTTP/'):
                pipe.write(response)
                os.write(1, outgoing.read())
                time.sleep(1)
            break
    except ssl.SSLWantReadError:
        if outgoing.pending:
            os.write(1, outgoing.read())
        data = os.read(0, 4096)
        if not data:
            break
        incoming.write(data)
    except ssl.SSLError:
        # The guest deliberately rejects the first TLS certificate.
        break
