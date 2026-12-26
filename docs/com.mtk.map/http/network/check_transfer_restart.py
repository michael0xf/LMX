"""Separate authenticated clients and owners with hard stops between blocks."""
from contextlib import contextmanager
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from check_machine import owner, panel, policy, provision
from test_keys import WINDOWS


def verify(exe, base, document_journal):
    files, doc, env, guest = provision(exe, base)
    private = Path(env['LMX_TREE_CHANNEL'])
    if document_journal:
        private = base/'vault'
        data = base/'history'
        # journal-init creates the protected Windows directories itself.
        if not WINDOWS:
            for directory in (private, data):
                directory.mkdir(mode=0o700)
        env.update(LMX_TREE_JOURNAL_KEYS=str(private), LMX_TREE_JOURNAL_DATA=str(data))
        run([exe], env=dict(env, LMX_TREE_MODE='journal-init'), check=True, timeout=30)

    @contextmanager
    def online():
        with owner(exe, env) as port:  # owner.kill() on exit
            with panel(exe, dict(guest, LMX_TREE_PORT=str(port))) as ask:
                yield ask

    policy(doc, 'see read write')
    work = files/'box'
    work.mkdir()
    dest = work/'data.bin'
    payload = bytes(range(256))*169
    chunks = [dict(path='box/data.bin', transfer='test01', hex=payload[i:i+16384].hex(),
                   offset=i, final=i+16384>=len(payload)) for i in range(0,len(payload),16384)]
    with online() as ask:
        first = ask('fsWrite', **chunks[0])
        assert first.get('next') == 16384 and not dest.exists(), first
        assert list((private/'uploads').glob('*.save'))
        other = run([exe], env=env, capture_output=True, timeout=30)
        assert other.returncode and not other.stdout, other
    part, = work.glob('.lmx-part-*')
    assert part.read_bytes() == payload[:16384]
    with part.open('ab') as f:
        f.write(b'unconfirmed tail')
    stranger = work/('.lmx-part-'+'e'*32)
    stranger.write_bytes(b'not ours')
    with online() as ask:
        assert part.stat().st_size == 16384 and not dest.exists()
        assert ask('fsWrite', **chunks[0]) == first
        assert not ask('fsWrite', **dict(chunks[0], hex='aa'))['ok']
        assert ask('fsWrite', **chunks[1])['next'] == 32768
    policy(doc, 'see read')
    with online() as ask:
        assert not ask('fsWrite', **chunks[-1])['ok']
        assert not dest.exists()
        policy(doc, 'see read write')
        saved = ask('fsWrite', **chunks[-1])
        assert saved.get('done') and dest.read_bytes() == payload, saved
    with online() as ask:
        assert ask('fsWrite', **chunks[-1]) == saved
        assert dest.read_bytes() == payload and not part.exists()
        assert ask('fsWrite', **dict(chunks[0], version=saved['version'], transfer='edit'))['ok']
    stale, = [p for p in work.glob('.lmx-part-*') if p!=stranger]
    dest.write_bytes(b'other edit')
    with online() as ask:
        assert not stale.exists() and dest.read_bytes() == b'other edit'
        assert ask('fsWrite', **dict(chunks[0], path='box/still', transfer='fresh'))['ok']
    displaced, = [p for p in work.glob('.lmx-part-*') if p!=stranger]
    displaced.rename(base/'aside')
    displaced.write_bytes(payload[:16384])  # same name and length, a different object
    with online() as ask:
        assert not ask('fsWrite', **dict(chunks[1], path='box/still', transfer='fresh'))['ok']
        assert displaced.read_bytes() == payload[:16384] and stranger.read_bytes() == b'not ours'
    print('PASS owner restart, tail, exclusive writer, final ACK, stale edit and unrelated stages',
          'with document journal' if document_journal else 'with standalone transfer section')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit('usage: check_transfer_restart.py TREE')
    for journal in (False,True):
        with TemporaryDirectory() as tmp:
            verify(Path(sys.argv[1]).resolve(), Path(tmp).resolve(), journal)
