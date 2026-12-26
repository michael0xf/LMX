"""Exercise group F5/F6 on both panels of a real Commander across loopback.

python3 -B tests/machine_group.py /path/to/lmx_commander /path/to/tree/product/lmx
"""
from pathlib import Path
import re
import sys
import time
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
from machine import Terminal, network, policy, ALT_F2, OWNER, ENTER, F5, F6, TAB
from check_machine import owner, provision

HOME, DOWN, INS, CLEAR = '\033[H', '\033[B', '\033[2~', '\025'


def snapshot(folder):
    return {p.relative_to(folder).as_posix(): None if p.is_dir() else p.read_bytes()
            for p in folder.rglob('*')}


def seed(base, tag, group=True):
    folder = base / tag
    (folder / 'inside' / 'empty').mkdir(parents=True)
    (folder / 'inside' / 'piece.bin').write_bytes(bytes(range(256)) * 70 + tag.encode())
    (folder / 'ignore.txt').write_bytes(b'keep this here')
    if group:
        (base / (tag + '.txt')).write_bytes(tag.encode())


def controls(terminal):
    def press(keys, label):
        terminal.send(keys)
        return terminal.wait(label, timeout=60)

    def entry(name, far, marked=False):
        # Use the displayed row numbers, never creation or collation order.
        split = terminal.w // 2
        page = terminal.frame()
        for row in page.splitlines():
            panel = row[split:] if far else row[:split]
            match = re.fullmatch(r'\s*\*?\s*(\d+)\s+[*/]?' + re.escape(name) + r'\s*', panel)
            if match:
                assert ('*' in panel) == marked, (name, panel)
                return HOME + DOWN * (int(match[1]) - 1)
        raise AssertionError((name, page))

    terminal.fit_path('Left/inside', 124, 24)
    terminal.wait('/demo/Left', timeout=40)
    press(ALT_F2, 'Places')
    press(OWNER + ENTER, 'desk:/')
    return press, entry


def check(commander, tree, base):
    left, right = base / 'Left', base / 'Right'
    left.mkdir()
    right.mkdir()
    with network(tree, base) as (remote, doc, config):
        policy(doc, 'see read write')
        for name in ('send', 'move'):
            seed(left, name)
        for name in ('fetch', 'take'):
            seed(remote, name)
        for source, tags in ((left, ('upload', 'put')), (remote, ('download', 'get'))):
            for name in tags:
                seed(source, name, group=False)
        terminal = Terminal(commander, base, TMPDIR=str(base), **config)

        def transfer(tag, far, key, switch='', group=True):
            source, dest = (remote, left) if far else (left, remote)
            before, previous = snapshot(source), snapshot(dest)
            loose, excluded = tag + '.txt', tag + '/ignore.txt'
            selected = {p: blob for p, blob in before.items() if (not group or p != excluded) and
                        (p == loose or p == tag or p.startswith(tag + '/'))}
            size = sum(len(blob) for blob in selected.values() if blob is not None)
            if group:
                press(switch + entry(loose, far) + INS, '1 selected')
                if tag == 'fetch':
                    press(CLEAR, 'Ins Mark')
                    press(entry(loose, far) + INS, '1 selected')
                press(entry(tag, far) + INS, '2 selected')
                press(ENTER, 'ignore.txt')
                entry('inside', far, marked=True)
                press(entry('ignore.txt', far, marked=True) + INS, '2 selected')
                entry('ignore.txt', far)
                press(HOME + ENTER, loose)
                entry(tag, far, marked=True)
                entry(loose, far, marked=True)
                action = key
            else:
                action = switch + entry(tag, far) + key
            dialog = press(action, 'Y Confirm')
            assert f'2 files  {size} bytes' in dialog, dialog
            assert snapshot(source) == before and snapshot(dest) == previous
            page = press('y', 'Done')
            assert ' selected ' not in page, page
            assert snapshot(dest) == {**previous, **selected}
            if key == F6:
                # Only the ancestor of the excluded file remains. The moved
                # subtree keeps its relative path and its empty directory.
                for name in selected:
                    if not group or name != tag:
                        del before[name]
            assert snapshot(source) == before
            assert not list(right.iterdir())
            print('PASS', 'remote' if far else 'local', 'F5' if key == F5 else 'F6',
                  'group with excluded child' if group else 'unmarked directory',
                  'with relative path and empty directory',
                  flush=True)

        try:
            press, entry = controls(terminal)
            transfer('fetch', True, F5)
            transfer('take', True, F6)
            transfer('send', False, F5, TAB)
            transfer('move', False, F6)
            transfer('upload', False, F5, group=False)
            transfer('put', False, F6, group=False)
            transfer('download', True, F5, TAB, group=False)
            transfer('get', True, F6, group=False)
        finally:
            terminal.close()


def retry(commander, tree, base):
    """Stop the owner between two acknowledgements of the middle file."""
    left = base / 'Left'
    left.mkdir()
    (base / 'Right').mkdir()
    items = {'one.txt': b'complete\n', 'two.bin': bytes(range(256)) * 1600,
             'three.txt': b'next\n'}
    total = sum(map(len, items.values()))
    for name, data in items.items():
        (left / name).write_bytes(data)
    remote, doc, settings, client = provision(tree, base)
    policy(doc, 'see read write')
    terminal = None
    try:
        with owner(tree, settings) as port:
            terminal = Terminal(commander, base, TMPDIR=str(base), LMX_TREE_PORT=str(port), **client)
            press, entry = controls(terminal)
            for i, name in enumerate(items, 1):
                press((TAB if i == 1 else '') + entry(name, False) + INS, f'{i} selected')
            dialog = press(F5, 'Y Confirm')
            assert f'3 files  {total} bytes' in dialog and not list(remote.iterdir()), dialog
            terminal.raw = b''
            terminal.send('y')
            # The reader may have missed the first progress frame on Windows.
            progress = re.compile(rb'1/3 files +(\d+)/%d bytes +Esc Cancel' % total)
            end = time.monotonic() + 60
            while True:
                assert time.monotonic() < end, terminal.frame()
                terminal.read_output(.01)
                match = progress.findall(terminal.raw)
                if match and int(match[-1]) >= len(items['one.txt']) + 16384:
                    break

        terminal.wait('R Retry', timeout=60)
        first = remote / 'one.txt'
        assert first.read_bytes() == items[first.name]
        original = first.stat()
        assert not (remote / 'two.bin').exists() and not (remote / 'three.txt').exists()
        part, = remote.glob('.lmx-part-*')
        partial = part.stat()
        assert 16384 <= partial.st_size < len(items['two.bin'])
        assert items['two.bin'].startswith(part.read_bytes())
        with owner(tree, dict(settings, LMX_WWM_PORT=str(port))) as again:
            assert again == port
            page = press('r', 'Done')
            assert ' selected ' not in page, page
            assert snapshot(remote) == snapshot(left) == items
            # No replacement of the published first file, no fresh temporary
            # for the second. The third follows without another confirmation.
            assert first.stat().st_ino == original.st_ino
            assert first.stat().st_mtime_ns == original.st_mtime_ns
            assert (remote / 'two.bin').stat().st_ino == partial.st_ino
            print('PASS F5 owner restart in file 2/3, R resumed the partial file at',
                  partial.st_size, 'bytes and completed the group', flush=True)
    finally:
        if terminal:
            terminal.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit(__doc__)
    for scenario in (check, retry):
        with TemporaryDirectory() as tmp:
            scenario(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(tmp).resolve())
