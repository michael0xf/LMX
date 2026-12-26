"""Local two-way pinning. The operator uses a terminal, never a pipeline."""
import hashlib
import os
from pathlib import Path
import pty
import select
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

EXE = Path(sys.argv[1]).resolve()


def env(keys, mode, slot='1'):
    return dict(LMX_MIX_KEYS=str(keys), LMX_MIX_MODE=mode, LMX_MIX_SLOT=slot)


def pin(keys, expected, answer=None, slot='1', replace=None):
    master, slave = pty.openpty()
    try:
        with sp.Popen([EXE], env=env(keys, 'pin', slot), stdin=slave,
                      stdout=slave, stderr=slave) as child:
            try:
                output = b''
                while expected not in output:
                    assert select.select([master], [], [], 10)[0], output
                    output += os.read(master, 1024)
                if answer is not None:
                    if replace:
                        (keys/'candidate').write_bytes(replace)
                    os.write(master, answer + b'\n')
                return child.wait(timeout=10)
            finally:
                if child.poll() is None:
                    child.kill()
    finally:
        os.close(master)
        os.close(slave)


def check(root):
    a, b = root/'a', root/'b'
    for keys in a, b:
        keys.mkdir(mode=0o700)
        sp.run([EXE], env=env(keys, 'keygen'), check=True, timeout=10)
    for local, remote, slot in [(a, b, '2'), (b, a, '1')]:
        public = (remote/'public').read_bytes()
        fp = sp.check_output([EXE], env=env(remote, 'fingerprint'), timeout=10).strip()
        assert fp == hashlib.blake2b(public, digest_size=16).hexdigest().encode()
        path = local/'candidate'
        path.write_bytes(public)
        path.chmod(0o600)
        saved = local/(slot+'.pub')
        assert sp.run([EXE], env=env(local, 'pin', slot), input=b'YES\n',
                      capture_output=True, timeout=10).returncode
        assert pin(local, fp, b'NO', slot)
        assert not saved.exists()
        other = (local/'public').read_bytes()
        assert pin(local, fp, b'YES', slot, other) == 0
        assert saved.read_bytes() == public and saved.stat().st_mode & 0o777 == 0o600
        assert pin(local, b'key changed', slot=slot)
        assert saved.read_bytes() == public
        path.write_bytes(public)
        assert pin(local, b'Already pinned', slot=slot) == 0
        path.chmod(0o644)
        assert pin(local, b'unavailable', slot='3')
        path.unlink()
        path.symlink_to(remote/'public')
        assert pin(local, b'unavailable', slot='3')
        assert not (local/'3.pub').exists()
    print('PASS two-way pin, fingerprint, keyboard, cancellation, replacement, modes and symlink')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    with TemporaryDirectory() as directory:
        check(Path(directory))
