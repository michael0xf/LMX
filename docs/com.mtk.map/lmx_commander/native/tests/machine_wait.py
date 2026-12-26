"""Hold a real owner's fsPlaces response during navigation and F5."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import select
import socket
import sys
from tempfile import TemporaryDirectory
from threading import Event
import time

sys.dont_write_bytecode = True
from machine import ALT_F2, ENTER, ESC, F5, FIRST, OWNER, TAB, Terminal, network, policy

IP = '127.0.0.1'


def navigate(term, client):
    # Two sibling folders. Down twice selects Beta, Up must return to Alpha.
    term.send(TAB + FIRST + '\033[B\033[A' + ENTER)
    page = term.wait('left-live.txt', timeout=2)
    assert 'wrong.txt' not in page and 'right-stays.txt' in page, page
    assert not select.select([client], [], [], 0)[0], 'request ended before Esc'
    print('PASS Tab, Down, Up and Enter on the left before the owner reply')

    term.send(ESC)
    page = term.wait('Cancelled', timeout=2)
    assert 'left-live.txt' in page and 'right-stays.txt' in page and 'Places' not in page, page
    print('PASS Esc cancelled the pending request and preserved both directories')


def exchange(term, listener, owner, hold=False, before_reply=None):
    # Each Mix round uses one HTTP connection. Forward opaque bytes, never
    # inspect keys or recreate protocol replies. Drain the PTY while the
    # connector starts, since a complete redraw can fill a small PTY.
    until = time.monotonic() + 30
    while not select.select([listener], [], [], 0)[0]:
        assert time.monotonic() < until, term.frame()
        term.read_output(.03)
    with listener.accept()[0] as client, socket.create_connection((IP, owner), timeout=4) as server:
        client.settimeout(4)
        while True:
            ready = select.select([client, server], [], [], 4)[0]
            assert ready, 'owner did not respond'
            if server in ready:
                break
            request = client.recv(65536)
            assert request, 'client closed before the request'
            server.sendall(request)
        block = server.recv(65536)
        assert block, 'empty owner response'
        if hold:
            # The UI must react without a short socket timeout masquerading
            # as cancellation. No response byte reaches it during this test.
            navigate(term, client)
            return
        if before_reply and before_reply(client):
            return
        while block:
            client.sendall(block)
            block = server.recv(65536)


def check(commander, tree, base):
    for name, marker in (('Alpha', 'left-live.txt'), ('Beta', 'wrong.txt')):
        folder = base / 'Left' / name
        folder.mkdir(parents=True)
        (folder / marker).touch()
    (base / 'Right').mkdir()
    (base / 'Right' / 'right-stays.txt').touch()
    with network(tree, base) as (_, doc, config), socket.socket() as listener:
        policy(doc, 'see read')
        listener.bind((IP, 0))
        listener.listen()
        port = int(config['LMX_TREE_PORT'])
        config.update(LMX_TREE_IP=IP, LMX_TREE_PORT=str(listener.getsockname()[1]))
        term = Terminal(commander, base, **config)
        try:
            term.fit_path('Left/Alpha', 160, 30)
            page = term.wait('right-stays.txt')
            assert 'Alpha' in page and 'Beta' in page and 'left-live.txt' not in page, page
            term.send(ALT_F2)
            exchange(term, listener, port)             # H / A
            exchange(term, listener, port, hold=True)  # Q / R
            term.send(ALT_F2)
            exchange(term, listener, port)
            exchange(term, listener, port)
            page = term.wait('desk', timeout=10)
            assert 'Places' in page and 'left-live.txt' in page, page
            print('PASS fresh Alt+F2 reaches the same owner after cancellation')
        finally:
            term.close()


def copy_to_original(commander, tree, base):
    left = base / 'Left'
    nested = left / 'Subfolder'
    nested.mkdir(parents=True)
    (nested / 'inside.txt').touch()
    (base / 'Right').mkdir()
    with network(tree, base) as (files, doc, config), socket.socket() as listener:
        policy(doc, 'see read')
        source = files / 'payload.bin'
        data = bytes(range(256)) * 137
        source.write_bytes(data)
        original, redirected = left / source.name, nested / source.name
        listener.bind((IP, 0))
        listener.listen()
        port = int(config['LMX_TREE_PORT'])
        config.update(LMX_TREE_IP=IP, LMX_TREE_PORT=str(listener.getsockname()[1]))
        term = Terminal(commander, base, **config)
        armed, held, release, stop, cancel = (Event() for _ in range(5))

        def pause(client):
            # First hold the access check, then in a second transfer the
            # first file block. Each request has a preceding handshake.
            nonlocal rounds
            if armed.is_set():
                rounds += 1
                if rounds == 2:
                    held.set()
                    assert release.wait(6), 'navigation stalled while waiting for the owner'
                    if cancel.is_set():
                        return True
                    assert not select.select([client], [], [], 0)[0], 'F5 request abandoned'

        def relay():
            # Only the UI thread reads the terminal. The listener is ready
            # before exchange is entered, with no competing acceptor.
            while not stop.is_set():
                if select.select([listener], [], [], .05)[0]:
                    exchange(None, listener, port, before_reply=pause)

        rounds = 0
        try:
            term.fit_path('Left/Subfolder/payload.bin', 160, 30)
            with ThreadPoolExecutor(max_workers=1) as pool:
                worker = pool.submit(relay)
                try:
                    term.wait('Subfolder')
                    term.send(ALT_F2)
                    term.wait('desk', timeout=30)
                    term.send(OWNER + ENTER)
                    term.wait(source.name, timeout=30)
                    armed.set()
                    term.send(FIRST + F5)
                    until = time.monotonic() + 10
                    while not held.is_set():
                        assert time.monotonic() < until, term.frame()
                        term.read_output(.03)
                    term.send(TAB + FIRST + ENTER)
                    page = term.wait('inside.txt', timeout=2)
                    assert source.name in page and 'Y Confirm' not in page, page
                    release.set()
                    page = term.wait('Y Confirm', timeout=10)
                    assert '/Left/payload.bin' in page and '/Subfolder/payload.bin' not in page, page
                    assert not original.exists() and not redirected.exists()
                    term.send('y')
                    page = term.wait('Done', timeout=30)
                    assert 'inside.txt' in page, page
                    assert source.read_bytes() == data == original.read_bytes()
                    assert not redirected.exists()
                    print('PASS F5 kept the original destination during Tab and Enter before consent')

                    # Start a second copy with the subfolder as destination.
                    # Esc while the first block is in flight must discard its
                    # temporary file, preserving the earlier completed copy.
                    armed.clear()
                    term.send(TAB + FIRST + F5)
                    page = term.wait('Y Confirm', timeout=20)
                    assert '/Subfolder/payload.bin' in page, page
                    rounds = 0
                    cancel.set()
                    held.clear()
                    release.clear()
                    armed.set()
                    term.send('y')
                    until = time.monotonic() + 12
                    while not held.is_set():
                        assert time.monotonic() < until, term.frame()
                        term.read_output(.03)
                    assert list(nested.glob('.lmx-part-*')) and not redirected.exists()
                    term.send(TAB + '\033[H' + ENTER)
                    page = term.wait('Subfolder', timeout=2)
                    assert 'inside.txt' not in page and 'Esc Cancel' in page, page
                    term.send(ESC)
                    term.wait('Cancelled', timeout=2)
                    assert list(nested.iterdir()) == [nested / 'inside.txt']
                    assert source.read_bytes() == original.read_bytes() == data
                    print('PASS Esc during fsRead cleaned up only the cancelled transfer')
                finally:
                    release.set()
                    stop.set()
                    worker.result(timeout=10)
        finally:
            term.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: machine_wait.py COMMANDER TREE_OWNER')
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve())
    with TemporaryDirectory() as tmp:
        copy_to_original(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve())
