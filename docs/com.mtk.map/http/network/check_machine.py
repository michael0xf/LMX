"""Fixture for the remaining Python clients. The rights scenario is in checks/rights.jsonl."""
from contextlib import contextmanager
import json
from subprocess import Popen, PIPE
from check_restart import owner
from test_keys import client_exe, commander_client, line, make_keys, system_env


def policy(path, words):
    tmp = path.with_suffix('.next')
    tmp.write_text('message:\n    id: "exports"\n    expression:\n        share:\n'
                   f'            slot2: "{words}"\n', encoding='utf-8')
    tmp.replace(path)


def provision(exe, base, program=None):
    base = base.resolve()
    folders = make_keys(exe, base, machine=True)
    files, doc = base / 'share', base / 'rights.lmx'
    files.mkdir(mode=0o700)
    env = dict(system_env(), LMX_TREE_MODE='node', LMX_WWM_TREE='1', LMX_WWM_SERVICE='desk',
               LMX_TREE_ROLES='os---', LMX_TREE_CHANNEL=str(folders['root']),
               LMX_SHARE_ROOT=str(files), LMX_SHARE_POLICY=str(doc))
    if program:
        env['LMX_SHARE_PROGRAM'] = program
    client = dict(system_env(), LMX_TREE_CLIENT=commander_client(exe),
                  LMX_TREE_CHANNEL=str(folders['alice']))
    return files, doc, env, client


@contextmanager
def network(exe, base, program=None):
    files, doc, env, client = provision(exe, base, program)
    with owner(exe, env) as port:
        yield files, doc, dict(client, LMX_TREE_PORT=str(port))


@contextmanager
def panel(exe, config):
    with Popen([client_exe(exe)], env=dict(config, LMX_TREE_MODE='panel'), stdin=PIPE, stdout=PIPE) as proc:
        counter = 0

        def ask(op, **kw):
            nonlocal counter
            counter += 1
            row = dict(id=f'q{counter}', machine='', op=op, **kw)
            proc.stdin.write(json.dumps(row, separators=(',', ':')).encode() + b'\n')
            proc.stdin.flush()
            return json.loads(line(proc))

        try:
            yield ask
        finally:
            proc.stdin.close()
            proc.wait(timeout=15)
