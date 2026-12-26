"""Temporary WWM test identities, never a user's key store.

Pass the tree executable to each test. Full builds keep the panel and agent in the sibling client directory.
Owner-only POSIX tests may also use the original combined executable. When testing a release
kit (no test tools), set LMX_TEST_NETWORK_KEYS to the absolute path of the
fixture from the matching test build.
"""
import os
from pathlib import Path
import select
from subprocess import run
from threading import Timer

WINDOWS = os.name == 'nt'
USERS = ('root', 'alice', 'bob', 'reader', 'rogue')
BRANCHES = ('desk', 'orders', 'stock')


def system_env():
    return {'SystemRoot': os.environ['SystemRoot']} if WINDOWS else {}


def client_exe(exe):
    exe = Path(exe).resolve()
    folder = exe.parent
    if folder.name.lower() == 'product':
        folder = folder.parent
    if folder.name.lower() == 'tree':
        client = folder.parent / 'client' / ('lmx.exe' if WINDOWS else 'lmx')
        if WINDOWS or client.is_file():
            return client
    return exe


def commander_client(exe):
    client = client_exe(exe)
    return '/' + client.as_posix() if WINDOWS else str(client)


def line(proc, timeout=60):
    if not WINDOWS:
        assert select.select([proc.stdout], [], [], timeout)[0], ('timeout', proc.args)
        data = proc.stdout.readline()
    else:
        # Windows select accepts sockets only. Bound an anonymous pipe read.
        timer = Timer(timeout, proc.kill)
        timer.start()
        try:
            data = proc.stdout.readline()
        finally:
            timer.cancel()
    assert data, ('process stopped or no reply', proc.args, proc.poll())
    return data


def make_keys(exe, base, *, machine=False):
    """Create a new, empty fixture folder even if the test already has files.

    Slots 1 and 2 at root belong to the owner and Alice. A machine test only
    needs these two identities. The Windows helper creates the complete set
    using the product's ACL and slot-specific DPAPI routines.
    """
    directory = Path(base).resolve() / 'identities'
    directory.mkdir(mode=0o700)
    users, branches = (USERS[:2], ()) if machine else (USERS, BRANCHES)
    keys = {name: directory / name for name in (*users, *branches)}
    if WINDOWS:
        helper = Path(os.environ.get('LMX_TEST_NETWORK_KEYS',
                                     client_exe(exe).with_name('test_network_keys.exe')))
        if not helper.is_absolute() or not helper.is_file():
            raise FileNotFoundError(f'Need client/test_network_keys.exe or absolute '
                                    f'LMX_TEST_NETWORK_KEYS, got {helper}')
        run([helper], cwd=directory, env=system_env(), check=True, timeout=45)
    else:
        for folder in keys.values():
            folder.mkdir(mode=0o700)
            run([exe], env=dict(LMX_MIX_MODE='keygen', LMX_MIX_KEYS=str(folder)),
                check=True, timeout=45)

        def pin(who, slot, other):
            target = keys[who] / f'{slot}.pub'
            with target.open('xb') as out:
                out.write((keys[other] / 'public').read_bytes())
            target.chmod(0o600)

        for who in users:
            pin(who, 1, 'root')
            for name in branches:
                pin(who, 'to-' + name, name)
        for slot, who in enumerate(users[1:], 2):
            pin('root', slot, who)
        for name in branches:
            for slot, who in enumerate((name, *users[:-1]), 1):
                pin(name, slot, who)

    for folder in keys.values():
        for name in ('public', 'secret', '1.pub'):
            path = folder / name
            assert path.is_file(), path
            if WINDOWS:
                assert 32 < path.stat().st_size <= 4096, path
            else:
                assert path.stat().st_mode & 0o777 == 0o600, path
    return keys
