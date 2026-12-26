"""Only generated keys, private folders and a real two-process WWM channel."""
from contextlib import contextmanager
import json
from pathlib import Path
from subprocess import run, Popen, PIPE
import sys
from tempfile import TemporaryDirectory
from check_restart import owner


def policy(path, words):
    tmp = path.with_suffix('.next')
    tmp.write_text('message:\n    id: "exports"\n    expression:\n        share:\n'
                   f'            slot2: "{words}"\n', encoding='utf-8')
    tmp.replace(path)


def provision(exe, base, program=None):
    keys, peer, files = [base / k for k in ('keys', 'peer', 'share')]
    doc = base / 'rights.lmx'
    for folder in (keys, peer, files):
        folder.mkdir(mode=0o700)
    for folder in (keys, peer):
        run([exe], env=dict(LMX_MIX_MODE='keygen', LMX_MIX_KEYS=str(folder)), check=True, timeout=30)
    for folder, name, other in [(keys, '1.pub', keys), (keys, '2.pub', peer), (peer, '1.pub', keys)]:
        pin = folder / name
        pin.write_bytes((other / 'public').read_bytes())
        pin.chmod(0o600)
    env = dict(LMX_TREE_MODE='node', LMX_WWM_TREE='1', LMX_WWM_SERVICE='desk',
               LMX_TREE_ROLES='os---', LMX_TREE_CHANNEL=str(keys),
               LMX_SHARE_ROOT=str(files), LMX_SHARE_POLICY=str(doc))
    if program:
        env['LMX_SHARE_PROGRAM'] = program
    return files, doc, env, dict(LMX_TREE_CLIENT=str(exe), LMX_TREE_CHANNEL=str(peer))


@contextmanager
def network(exe, base, program=None):
    files, doc, env, client = provision(exe, base, program)
    with owner(exe, env) as port:
        yield files, doc, dict(client, LMX_TREE_PORT=str(port))


@contextmanager
def panel(exe, config):
    with Popen([exe], env=dict(config, LMX_TREE_MODE='panel'), stdin=PIPE, stdout=PIPE) as proc:
        counter = 0

        def ask(op, **kw):
            nonlocal counter
            counter += 1
            row = dict(id=f'q{counter}', machine='', op=op, **kw)
            proc.stdin.write(json.dumps(row, separators=(',', ':')).encode() + b'\n')
            proc.stdin.flush()
            return json.loads(proc.stdout.readline())

        try:
            yield ask
        finally:
            proc.stdin.close()
            proc.wait(timeout=15)


def test(exe, path):
    with network(exe, path) as (files, doc, config), panel(exe, config) as ask:
        assert ask('fsPlaces')['mask'] == 0
        assert not ask('open')['ok']
        for op, label in [('fsList','listing'), ('fsRead','Reading'), ('fsWrite','Writing'),
                          ('fsRename','Writing'), ('fsDelete','Writing'), ('termOpen','Starting')]:
            r = ask(op, path='test', actor=1, mask=15)
            assert not r['ok'] and label in r['error'], r
        assert not list(files.iterdir())
        for words, mask in [('see', 1), ('read', 2), ('write', 4), ('launch', 8),
                            ('see read write launch', 15), ('read typo', 0), ('', 0)]:
            policy(doc, words)
            r = ask('fsPlaces')
            assert r['mask'] == mask and r['owner'] == 'desk', (words, r)
        doc.unlink()
        assert ask('fsPlaces')['mask'] == 0
        assert not ask('open')['ok']
        print('PASS default deny, authenticated slot, independent rights, malformed policy and revocation')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    with TemporaryDirectory() as tmp:
        test(Path(sys.argv[1]).resolve(), Path(tmp))
