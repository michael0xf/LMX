"""Black-box exercise of the Linux Mix network. No database or journal access."""
import json
from contextlib import suppress
from pathlib import Path
import secrets
import select
import socket
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

from business.check import call
from test_keys import client_exe
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'shared/secure/tests'))
from network import Cluster as Secure

IP = '127.0.0.1'


def key():
    return secrets.token_hex(16)


def line(p):
    assert select.select([p.stdout], [], [], 60)[0], 'timeout'
    text = p.stdout.readline()
    assert text, ('process stopped', p.poll())
    return text


def ask(p, op, **params):
    msg = dict(id=key(), op=op)
    msg.update(params)
    try:
        p.stdin.write(json.dumps(msg, ensure_ascii=False).encode() + b'\n')
        p.stdin.flush()
    except BrokenPipeError as exc:
        raise AssertionError(('agent input closed', p.service, op, 'owner status', p.poll())) from exc
    return json.loads(line(p))


def free_ports(names):
    # Keep reservations distinct until all port numbers have been chosen.
    sockets = []
    try:
        ports = {}
        for name in names:
            sock = socket.socket()
            sockets.append(sock)
            sock.bind((IP, 0))
            ports[name] = sock.getsockname()[1]
        return ports
    finally:
        for sock in sockets:
            sock.close()


class Cluster:
    def __init__(self, build, tmp):
        self.build = build
        self.tree = build / 'tree/product/lmx'
        self.front = client_exe(self.tree)
        self.tmp = tmp
        self.ports = free_ports(('orders', 'stock', 'secure', 'commander', 'desk', 'root'))
        self.service = {name: key() for name in self.ports}
        self.edges = {name: key() for name in self.ports}
        self.editor = key()
        self.agent = key()
        self.children = {}
        self.secure = Secure(self.tree, tmp)

    def start(self, name):
        folder = self.tmp / name
        folder.mkdir(exist_ok=True)
        env = dict(PATH='', LMX_WWM_LOCAL='1', LMX_TREE_PORT=str(self.ports['root']), LMX_TREE_IP=IP,
                   LMX_TREE_TOKEN=self.agent, LMX_TREE_AGENT=str(self.front),
                   LMX_MIX_IP=IP, LMX_MIX_PORT=str(self.ports['secure']))
        if name in ('stock', 'desk'):
            env['LMX_TREE_AGENT_KEYS'] = str(self.secure.keys[2])
        exe = self.tree
        if name == 'secure':
            env.update(self.secure.env(1, 'owner', self.ports[name]))
        else:
            peers = ('commander' if name == 'desk' else 'root') + '=' + self.edges[name]
            links = []
            if name == 'root':
                peers = 'editor=' + self.editor + ',agent=' + self.agent
                links = ['orders', 'stock', 'secure', 'commander']
                env['LMX_WWM_SEALED'] = 'secure'
            elif name == 'commander':
                links = ['desk']
            if name in ('orders', 'stock'):
                exe = self.build / 'business' / name / 'product/lmx'
            else:
                env.update(LMX_TREE_MODE='node', LMX_WWM_TREE='1')
            env.update(LMX_WWM_SERVICE=name, LMX_WWM_TOKEN=self.service[name],
                       LMX_WWM_PORT=str(self.ports[name]), LMX_WWM_PEERS=peers,
                       LMX_WWM_LINKS=','.join(f'{n}={IP}:{self.ports[n]}/{self.edges[n]}' for n in links))
        p = sp.Popen([exe], cwd=folder, env=env, stdin=sp.PIPE, stdout=sp.PIPE)
        p.service = name
        self.children[name] = p
        assert int(line(p)) == self.ports[name]

    def stop_stock(self):
        Secure.stop(self.children.pop('stock'))

    def start_stock(self):
        self.start('stock')

    def owner(self, name, op, **fields):
        value = call(self.ports[name], self.service[name], key(), op, **fields)
        assert value['ok'], (name, op, value.get('error'))
        return value

    def detach(self):
        self.owner('root', 'detach', path='3')

    def attach(self):
        self.owner('root', 'attach', target='commander', slot=3)

    def secure_call(self, op, **fields):
        return self.secure.ok(1, dict(id=key(), op=op, **fields))

    def revoke(self):
        self.secure_call('revoke', subject=2)

    def client(self, actor):
        config = dict(LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=str(self.front), LMX_TREE_TOKEN=self.editor,
                      LMX_TREE_IP=IP, LMX_TREE_PORT=str(self.ports['root']),
                      LMX_MIX_IP=IP, LMX_MIX_PORT=str(self.ports['secure']))
        if actor:
            config['LMX_MIX_KEYS'] = str(self.secure.keys[actor])
        return config

    def setup(self):
        for name in self.ports:
            self.start(name)
        self.secure.clients[1] = self.secure.client(1, self.ports['secure'])
        self.secure_call('grant', subject=2, mask=3)
        cursor = self.secure_call('open', bias='left')['cursor']
        for rev, value in enumerate(['Private one', 'Private two']):
            self.secure_call('edit', cursor=cursor, baseRevision=rev, remove=rev, cells=[value])
        self.secure_call('close', cursor=cursor)
        c = self.owner('desk', 'open')['cursor']
        self.owner('desk', 'edit', cursor=c, remove=0, baseRevision=0, cells=['Task zero'])
        self.owner('desk', 'close', cursor=c)
        self.owner('commander', 'attach', target='desk')
        self.layout = (self.build / 'commander/layout.lmx').read_text()
        sp.run([self.front], env=dict(PATH='', LMX_WWM_LOCAL='1', LMX_TREE_MODE='layout',
                                    LMX_TREE_TOKEN=self.service['commander'],
                                    LMX_TREE_PORT=str(self.ports['commander'])),
               input=self.layout.encode(), check=True, timeout=60)
        for name in ['orders', 'stock', 'secure', 'commander']:
            self.owner('root', 'attach', target=name)
        print('PASS six owners on distinct loopback ports', flush=True)

    def agents(self):
        for name, proc in self.children.items():
            root = ask(proc, 'snapshot')
            assert 'mask' not in root
            assert [cell['owner'] for cell in root['cells']] == ['orders', 'stock', 'secure', 'commander']
            assert ask(proc, 'snapshot', path='3.0')['cells'] == ['Task zero']
            assert ask(proc, 'snapshot', path='3.1')['cells'] == self.layout.splitlines()
            assert ask(proc, 'createOrder', number='P4', sku='B4', qty=3, path='0')['proposal']
            assert ask(proc, 'snapshot', path='0')['cells'] == []
            assert ask(proc, 'detach', path='0')['error'] == 'denied'
            assert ask(proc, 'snapshot', path='2', _via='root')['error'] == 'denied'
            data = ask(proc, 'snapshot', path='2')
            if name in ('desk', 'stock'):
                assert data['cells'] == ['Private two'] and data['mask'] == 3
                past = ask(proc, 'history', path='2', revision=1)
                assert past['author'] == 1 and past['cells'] == ['Private one']
            else:
                assert data['error'] == 'denied' and 'cells' not in data
                # Only desk and stock need their agents after revocation.
                # EOF releases the other four clients before opening two PTYs.
                proc.stdin.close()
        print('PASS agent on each service, rights and proposal only', flush=True)

    def replay(self):
        # Abandon the response after its first byte. Retry the identical
        # cursor request via the root. There must be only one insertion.
        port = self.ports['root']
        desk = self.owner('root', 'open', path='3.0')['cursor']
        edit = self.owner('root', 'open', path='3')
        msg = dict(op='edit', cursor=edit['cursor'], baseRevision=edit['revision'],
                   remove=0, cells=['once'])
        ident = key()
        params = json.dumps(json.dumps(msg, separators=(',', ':'))).replace('{', r'\173')
        body = (f'message:\n    id: "{ident}"\n    expression:\n'
                f'        wwm:\n            paramsJson: {params}\n').encode()
        with socket.create_connection((IP, port), timeout=15) as channel:
            headers = (f'POST /wwm HTTP/1.1\r\nHost: {IP}:{port}\r\n'
                       f'Authorization: Bearer {self.service["root"]}\r\n'
                       f'Content-Type: application/lmx\r\nContent-Length: {len(body)}\r\n\r\n')
            channel.sendall(headers.encode() + body)
            assert channel.recv(1) == b'H'
        got = call(port, self.service['root'], ident, **msg)
        assert got['ok'] and got['cells'][0] == 'once', got
        current = self.owner('root', 'snapshot', cursor=edit['cursor'])
        assert current['cells'].count('once') == 1 and current['revision'] == edit['revision'] + 1
        shifted = self.owner('root', 'snapshot', cursor=desk)
        assert shifted['path'] == '3.1' and shifted['cells'] == ['Task zero'], shifted
        self.owner('root', 'move', cursor=edit['cursor'], position=0)
        self.owner('root', 'edit', cursor=edit['cursor'], baseRevision=current['revision'], remove=1, cells=[])
        self.owner('root', 'close', cursor=edit['cursor'])
        assert self.owner('root', 'snapshot', cursor=desk)['path'] == '3.0'
        self.owner('root', 'close', cursor=desk)
        print('PASS path change, lost response and exactly one insertion', flush=True)

    def close(self):
        self.secure.close()
        for proc in self.children.values():
            # Closing a buffered writer may repeat a failed flush. Preserve
            # the original error and still stop every remaining owner.
            with suppress(BrokenPipeError):
                proc.stdin.close()
            Secure.stop(proc)


def main():
    import panels  # PTYs are needed only for the local Commander scenario.
    if not __debug__:
        raise SystemExit('Assertions required')
    build = Path(sys.argv[1]).resolve()
    with TemporaryDirectory() as folder:
        c = Cluster(build, Path(folder))
        try:
            c.setup()
            c.agents()
            c.replay()
            panels.check(build / 'commander/lmx_commander', c.client(1), c.client(2), c.client(0), c)
            for name in ('desk', 'stock'):
                denied = ask(c.children[name], 'snapshot', path='2')
                assert denied['error'] == 'denied' and 'cells' not in denied
            assert c.owner('root', 'snapshot', path='0.0')['cells'] == ['id=PT72 sku=FOO qty=2']
            assert c.owner('root', 'snapshot', path='1.0')['cells'] == ['lot=C723 depot=BA units=4 aisle=2']
            print('PASS post-revocation and indexed business rows')
        finally:
            c.close()


if __name__ == '__main__':
    main()
