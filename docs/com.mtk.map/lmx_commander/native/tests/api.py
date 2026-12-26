"""Drive the compiled Commander through its PTY and its local LMX endpoint."""
import errno
import os
from pathlib import Path
import select
import socket
import stat
import sys
import tempfile
import time

sys.dont_write_bytecode = True
from terminal import Terminal


def exchange(term, path, data, split=False):
    """One request. Keep draining the real terminal while the API is active."""
    out = os.open(path / 'reply', os.O_RDONLY | os.O_NONBLOCK)
    writer = -1
    try:
        writer = os.open(path / 'request', os.O_WRONLY | os.O_NONBLOCK)
        if split:
            assert os.write(writer, data[:10]) == 10
            data = data[10:]
            time.sleep(.13)
            term.send('\t')
            term.wait('alpha.txt', timeout=1.5)
        end = time.monotonic() + 4
        buf = bytearray()
        while time.monotonic() < end:
            ready, writable, _ = select.select([out, term.master], [writer] if data else [], [], .1)
            if term.master in ready:
                term.raw = (term.raw + os.read(term.master, 65536))[-500000:]
            if writable:
                data = data[os.write(writer, data):]
                if not data:
                    os.close(writer)
                    writer = -1
            if out in ready:
                part = os.read(out, 65536)
                if not part and buf:
                    return buf.decode('utf8')
                buf.extend(part)
        raise AssertionError(('timeout', term.app.poll(), buf[:160], term.frame()))
    finally:
        if writer >= 0:
            os.close(writer)
        os.close(out)


def fields(op, **args):
    # These tests use generated ASCII paths without LMX escapes.
    body = 'message:\n    op: "' + op + '"\n'
    for key, val in args.items():
        text = str(val) if isinstance(val, int) else '"' + str(val) + '"'
        body += f'    {key}: {text}\n'
    return body.encode() + b'\n'


def check(reply, status='ok'):
    assert reply.startswith(f'reply:\n    status: "{status}"\n'), reply
    return reply


def exercise(term, api, root, raw_name):
    def request(op, result='ok', **args):
        return check(exchange(term, api, fields(op, **args)), result)

    def await_idle():
        for _ in range(20):
            if '    phase: 0\n' in request('status'):
                return
        raise AssertionError(term.frame())

    left, right = root / 'Left', root / 'Right'
    assert stat.S_IMODE(api.stat().st_mode) == 0o700
    for f in [api / 'request', api / 'reply']:
        assert stat.S_ISFIFO(f.stat().st_mode)
        assert stat.S_IMODE(f.stat().st_mode) == 0o600
        assert f.stat().st_uid == os.geteuid()
    discovery = check(exchange(term, api, b'\n\n'))
    assert 'LMX Commander' in discovery and 'copy source target' in discovery
    assert request('describe') == discovery
    # Reader sees a fragmented message while the user is switching panels.
    status = check(exchange(term, api, fields('status'), split=True))
    for expected in ('side: "right"', f'left: "{left}"', f'right: "{right}"',
                     'phase: 0', 'sessions: 0', 'visible: 1'):
        assert expected + '\n' in status, status
    request('focus', side='left')
    assert 'side: "left"' in request('status')
    request('cursor', side='left', offset=1)
    page = request('list', side='left', offset=1, limit=1)
    assert page.count('    item:\n') == 1 and '    cursor: 1\n' in page, page
    assert f'    path: "{left}"\n' in page and '        index: 1\n' in page
    page = request('list', side='left')
    assert 'alpha.txt' in page and 'Бета' in page and 'count: ' in page, page
    assert r'a\"b\173c}' in page, page
    page = request('list', side='right')
    if os.environ.get('LMX_TEST_100K'):
        page = request('list', side='right', offset=100001)
    assert 'other.txt' in page, page
    if raw_name:
        assert r'x\377name' in page, page
    assert 'name: "link"\n        directory: 1\n' in page
    request('delete', 'invalid', source=str(right) + r'/x\377name')
    if os.environ.get('LMX_TEST_100K'):
        for offset in (128, 1000, 34502, 99901):
            page = request('list', side='right', offset=offset, limit=128)
            names = [line[15:-1] for line in page.splitlines() if line.startswith('        name: "')]
            # Parent occupies index 0. The three remaining entries follow the numbers.
            count = min(128, 100001 - offset)
            assert names[:count] == [f'{i - 1:05d}' for i in range(offset, offset + count)]

    request('list', 'invalid', side='right', limit=129)
    request('list', 'invalid', side='right', offset=-1)
    request('cursor', 'invalid', side='left', offset=10000)
    request('focus', 'invalid', side='bottom')
    request('confirm', 'invalid')
    request('shell', 'invalid')
    request('keys', 'invalid', key='Y')
    request('delete', 'invalid', source='alpha.txt')
    request('delete', 'invalid', source='/')
    request('mkdir', 'invalid', target=str(right / 'missing') + r'\012' + 'name')
    request('copy', 'invalid', source=left / 'absent', target=right / 'new')
    request('copy', 'invalid', source=left / 'absent' / 'alpha.txt', target=right / 'new')
    request('delete', 'invalid', source=left / 'alpha.txt', confirm=1)
    for bad in [b'not a message\n', b'message:\n    op: "status"\n    op: "status"\n\n',
                b'message:\n    op: "status\0"\n\n', fields('status') + fields('status')]:
        check(exchange(term, api, bad), 'invalid')
    check(exchange(term, api, b'x' * 16384), 'tooLarge')
    check(exchange(term, api, fields('status').replace(b'\n', b'\r\n')))
    check(exchange(term, api, fields('status').rstrip(b'\n')))  # EOF instead of blank line
    # Local keyboard is the only way to confirm. The first proposal is cancelled.
    source, copy, moved = left / 'alpha.txt', right / 'copy.txt', right / 'moved.txt'
    folder = right / 'New'
    request('copy', 'pending', source=source, target=copy)
    assert 'phase: 1\n' in request('status')
    request('mkdir', 'busy', target=folder)
    request('confirm', 'invalid')
    assert not copy.exists() and not folder.exists()
    current = term.raw.rsplit(b'\033[2J', 1)[-1]
    assert b'Agent  COPY' in current and b'Y Confirm' in current, term.frame()
    # A physical key cannot approve a path which the user cannot see in full.
    term.resize(24, 12)
    term.wait('Agent')
    term.send('Y')
    assert 'phase: 1\n' in request('status') and not copy.exists()
    term.resize(180, 26)
    term.wait('Agent')
    term.send('\x1b')
    await_idle()
    assert not copy.exists()

    for op, args, dest in [('mkdir', dict(target=folder), folder),
                           ('copy', dict(source=source, target=copy), copy),
                           ('move', dict(source=copy, target=moved), moved),
                           ('delete', dict(source=moved), moved)]:
        request(op, 'pending', **args)
        assert 'phase: 1\n' in request('status')
        assert dest.exists() == (op == 'delete')
        term.send('Y')
        await_idle()
        assert dest.exists() == (op != 'delete'), (op, term.frame())
        if op in ('copy', 'move'):
            assert dest.read_bytes() == source.read_bytes()
    assert folder.is_dir() and not copy.exists()

    # A fresh offer starts at the beginning of both paths. Scrolling a
    # short name to its end must not approve the longer name on the other row.
    start = left / ('source-' + '0123456789' * 5 + '-from.txt')
    middle = right / ('destination-' + 'abcdefghijklmnopqrstuvwxyz' * 4 + '-into.txt')
    finish = left / ('result-' + '9876543210' * 5 + '-back.txt')
    start.write_bytes(b'visible source and destination\n')
    term.resize(24, 12)
    term.wait()
    for src, dst, remaining in [(start, middle, 'Target: Right'),
                                (middle, finish, 'Source: Right')]:
        request('copy', 'pending', source=src, target=dst)
        assert 'phase: 1\n' in request('status')
        page = term.frame()
        assert 'Both: Right' in page and 'Y Confirm' not in page, page
        # Terminal.frame normalizes a complete temporary directory to /demo.
        prefix = str(root)[:term.w - 2].replace(str(root), '/demo')
        rows = page.split('Agent  COPY', 1)[1].splitlines()
        assert all(row.strip().startswith(prefix) for row in rows[1:3]), page
        if src == start:
            # End skips a middle segment. The physical Y must still be refused.
            term.send('\033[F')
            page = term.wait('Agent  COPY')
            assert 'Both: Right' in page and 'Y Confirm' not in page, page
            term.send('Y')
            assert 'phase: 1\n' in request('status') and not dst.exists()
            term.send('\033[H')
            term.wait('Both: Right')

        seen_shorter = False
        for _ in range(max(len(str(src)), len(str(dst)))):
            term.send('\033[C')
            page = term.wait('Agent  COPY')
            if 'Y Confirm' in page:
                break
            assert 'Both: Right' in page or remaining in page, page
            seen_shorter |= remaining in page
        assert seen_shorter and 'Y Confirm' in page and not dst.exists(), page
        assert src.name[-9:] in page and dst.name[-9:] in page, page
        term.send('Y')
        await_idle()
        assert dst.read_bytes() == start.read_bytes()
    term.resize(180, 26)
    print('PASS agent copy after inspecting both paths, End gap and fresh proposal')


def run(exe):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory).resolve()
        for name in ('Left', 'Right'):
            (root / name).mkdir()
        (root / 'Left' / 'alpha.txt').write_bytes(b'from Commander\n')
        (root / 'Left' / 'Бета').mkdir()
        (root / 'Left' / 'a"b{c}').touch()
        (root / 'Right' / 'other.txt').touch()
        raw_name = True
        try:
            (root / 'Right' / os.fsdecode(b'x\xffname')).touch()
        except OSError as exc:
            if sys.platform != 'darwin' or exc.errno not in (errno.EILSEQ, errno.EINVAL):
                raise
            print('SKIP non-UTF-8 filename rejected by filesystem')
            raw_name = False
        (root / 'Right' / 'link').symlink_to('../Left')
        if os.environ.get('LMX_TEST_100K'):
            for i in range(100000):
                (root / 'Right' / f'{99999 - i:05d}').touch()
        api = root / 'local'
        term = Terminal(exe, root, LMX_COMMANDER_PIPE=str(api))
        try:
            term.resize(180, 26)
            term.wait('alpha.txt')
            exercise(term, api, root, raw_name)
        finally:
            term.close()
        assert not api.exists()
        # An unrelated replacement at the same name must survive shutdown.
        term = Terminal(exe, root, LMX_COMMANDER_PIPE=str(api))
        try:
            term.wait('alpha.txt')
            (api / 'reply').unlink()
            (api / 'reply').write_text('keep')
        finally:
            term.close()
        assert not (api / 'request').exists() and (api / 'reply').read_text() == 'keep'
        blocked = root / 'occupied'
        blocked.write_text('keep')
        for env in [dict(LMX_COMMANDER_PIPE=str(blocked)),
                    dict(LMX_COMMANDER_PIPE=str(root / 'unused'), LMX_COMMANDER_SOCKET=str(blocked))]:
            term = Terminal(exe, root, **env)
            try:
                term.wait('Cannot open local API')
            finally:
                term.close()
            assert blocked.read_text() == 'keep' and not (root / 'unused').exists()
        print('PASS LMX API via FIFO and PTY')
        try:
            with socket.socket(socket.AF_UNIX):
                pass
        except PermissionError:
            print('SKIP AF_UNIX unavailable on this host')
            return
        sock = root / 'commander.sock'
        term = Terminal(exe, root, LMX_COMMANDER_SOCKET=str(sock))
        try:
            term.wait('alpha.txt')
            assert stat.S_IMODE(sock.stat().st_mode) == 0o600
            for payload, status in [(b'\n\n', 'ok'), (fields('status'), 'ok'),
                                    (fields('list', side='right'), 'ok'),
                                    (fields('confirm'), 'invalid')]:
                with socket.socket(socket.AF_UNIX) as stream:
                    stream.settimeout(3)
                    stream.connect(str(sock))
                    stream.sendall(payload)
                    stream.shutdown(socket.SHUT_WR)
                    with stream.makefile('rb') as response:
                        check(response.read().decode('utf8'), status)
        finally:
            term.close()
        assert not sock.exists()
        print('PASS LMX API via AF_UNIX')


if __name__ == '__main__':
    run(Path(sys.argv[1]).resolve())
