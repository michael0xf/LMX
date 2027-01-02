// All sockets bind to loopback. No remote endpoint, passwords or services required.
import assert from 'node:assert/strict';
import {once} from 'node:events';
import {mkdtemp, readFile, rm, writeFile} from 'node:fs/promises';
import {spawn, execFileSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash, generateKeyPairSync} from 'node:crypto';
import {Worker, parentPort, workerData} from 'node:worker_threads';
import http from 'node:http';
import https from 'node:https';
import net from 'node:net';

// Local protocol fixtures for a single SELECT or find. These exercise the
// actual C clients, including decoding a result, without an installed DBMS.
function fixtureServer(protocol) {
    return net.createServer(socket => {
        socket.on('error', () => socket.destroy());
        socket.setTimeout(6000, () => socket.destroy());
        let pending = Buffer.alloc(0);
        const receive = protocol(socket);
        socket.on('data', data => {
            pending = Buffer.concat([pending, data]);
            if (pending.length > 65536) return socket.destroy();
            while (pending.length >= 5) {
                const n = receive(pending);
                if (!n) break;
                pending = pending.subarray(n);
            }
        });
    });
}
function pgFixture(socket) {
    const frame = (tag, bytes) => {
        const msg = Buffer.alloc(5 + bytes.length);
        msg.write(tag);
        msg.writeInt32BE(4 + bytes.length, 1);
        Buffer.from(bytes).copy(msg, 5);
        socket.write(msg);
    };
    let start = true, query = false;
    return data => {
        const n = start ? data.readInt32BE() : 1 + data.readInt32BE(1);
        if (n < 5 || n > 65536) { socket.destroy(); return 0; }
        if (data.length < n) return 0;
        const packet = data.subarray(0, n);
        if (start) {
            frame('R', [0, 0, 0, 0]);
            frame('Z', 'I');
            start = false;
        } else if (packet[0] === 80) {
            query = packet.includes('SELECT 42 AS answer');
        } else if (packet[0] === 83 && query) {
            frame('1', []);
            frame('2', []);
            frame('T', [0, 1, ...Buffer.from('answer\0'), 0, 0, 0, 0, 0, 0, 0, 0, 0, 23, 0, 4,
                255, 255, 255, 255, 0, 0]);
            frame('D', [0, 1, 0, 0, 0, 2, 52, 50]);
            frame('C', 'SELECT 1\0');
            frame('Z', 'I');
        }
        return n;
    };
}
function mysqlFixture(socket) {
    const frame = (id, bytes) => socket.write(Buffer.from([bytes.length, 0, 0, id, ...bytes]));
    const eof = [254, 0, 0, 2, 0];
    frame(0, [10, ...Buffer.from('8.0.0\0'), 1, 0, 0, 0, ...Buffer.from('12345678\0'),
        1, 162, 45, 2, 0, 8, 0, 21, ...Buffer.alloc(10), ...Buffer.from('abcdefghijkl\0mysql_native_password\0')]);
    return data => {
        const n = 4 + data.readUIntLE(0, 3);
        if (data.length < n) return 0;
        if (data[3] === 1) {
            frame(2, [0, 0, 0, 2, 0, 0, 0]);
        } else if (data[4] === 3 && data.toString('utf8', 5, n) === 'SELECT 42 AS answer') {
            frame(1, [1]);
            frame(2, [3, 100, 101, 102, 0, 0, 0, 6, ...Buffer.from('answer'), 0, 12,
                45, 0, 2, 0, 0, 0, 3, 0, 0, 0, 0, 0]);
            frame(3, eof);
            frame(4, [2, 52, 50]);
            frame(5, eof);
        } else if (n === 5 && data[4] === 1) {
            socket.end();
        }
        return n;
    };
}
function mongoFixture(socket) {
    const int = n => { const b = Buffer.alloc(4); b.writeInt32LE(n); return b; };
    const name = s => Buffer.from(s + '\0');
    function document(...fields) {
        const body = Buffer.concat([...fields, Buffer.from([0])]);
        return Buffer.concat([int(body.length + 4), body]);
    }
    const field = (type, key, ...data) => Buffer.concat([Buffer.from([type]), name(key), ...data]);
    const hello = document(field(16, 'ok', int(1)), field(8, 'ismaster', Buffer.from([1])),
        field(8, 'isWritablePrimary', Buffer.from([1])), field(16, 'minWireVersion', int(0)),
        field(16, 'maxWireVersion', int(17)));
    const rows = document(field(16, 'ok', int(1)), field(3, 'cursor', document(
        field(18, 'id', Buffer.alloc(8)), field(2, 'ns', int(11), name('demo.items')),
        field(4, 'firstBatch', document(field(3, '0', document(field(16, 'answer', int(42)))))))));
    return data => {
        const n = data.readInt32LE();
        if (n < 16 || n > 65536) { socket.destroy(); return 0; }
        if (data.length < n) return 0;
        const packet = data.subarray(0, n);
        const old = packet.readInt32LE(12) === 2004;
        const payload = packet.includes(name('find')) && packet.includes(name('items')) ? rows : hello;
        const reply = Buffer.concat([int(1), packet.subarray(4, 8), int(old ? 1 : 2013), int(0),
            old ? Buffer.concat([Buffer.alloc(12), int(1)]) : Buffer.alloc(1), payload]);
        socket.write(Buffer.concat([int(reply.length + 4), reply]));
        return n;
    };
}

const line = 'Привет, LMX!';
if (workerData?.fixture === 'lmx-host-network') {
    const web = http.createServer((req, res) => {
        if (req.url !== '/data') res.writeHead(404);
        res.end(line);
    });
    // RESP2 fixture. The real hiredis client must send the exact command and
    // decode an array containing text, an integer and a null bulk string.
    const server = net.createServer(socket => {
        let bytes = '';
        socket.on('data', data => {
            bytes += data.toString('ascii');
            if (bytes.length > 256) return socket.destroy();
            if (bytes.endsWith('PING\r\n')) {
                socket.end(bytes === '*1\r\n$4\r\nPING\r\n'
                    ? '*3\r\n+PONG\r\n:42\r\n$-1\r\n' : '-ERR bad frame\r\n');
            }
        });
    });
    const endpoints = [web, server, ...[pgFixture, mysqlFixture, mongoFixture].map(fixtureServer)];
    for (const endpoint of endpoints) {
        endpoint.listen(0, '127.0.0.1');
        await once(endpoint, 'listening');
    }
    parentPort.postMessage(endpoints.map(e => e.address().port));
}

// CI-only HTTPS server with a one-day trust anchor in a private tempdir.
// The client must reject an untrusted certificate and accept the pinned CA.
if (workerData?.fixture === 'lmx-host-https') {
    const server = https.createServer({
        key: await readFile(workerData.key), cert: await readFile(workerData.cert)
    }, (_, res) => res.end(line));
    server.listen(0, '127.0.0.1');
    await once(server, 'listening');
    parentPort.postMessage(server.address().port);
}

export async function checkTLS(api) {
    const dir = await mkdtemp(join(tmpdir(), 'lmx-https-'));
    let worker;
    try {
        const key = join(dir, 'key.pem'), cert = join(dir, 'ca.pem');
        execFileSync('openssl', ['req', '-x509', '-newkey', 'ec', '-pkeyopt', 'ec_paramgen_curve:P-256',
            '-nodes', '-days', '1', '-keyout', key, '-out', cert, '-subj', '/CN=127.0.0.1',
            '-addext', 'subjectAltName=IP:127.0.0.1', '-addext', 'extendedKeyUsage=serverAuth'], {stdio: 'pipe'});
        worker = new Worker(new URL(import.meta.url), {
            execArgv: [], workerData: {fixture: 'lmx-host-https', key, cert}
        });
        const [port] = await once(worker, 'message');
        const url = 'https://127.0.0.1:' + port + '/data';
        assert.throws(() => api.curlGet(url), /HTTP request returned (60|77)/);
        assert.deepEqual(api.curlGet(url, cert), Buffer.from(line));
    } finally {
        if (worker) await worker.terminate();
        await rm(dir, {recursive: true, force: true});
    }
}

// CI-only throwaway SSH service. The client checks the pinned public host
// key and disconnects before authentication. This server permits no login.
export async function checkSSH(api) {
    const dir = await mkdtemp(join(tmpdir(), 'lmx-ssh-'));
    let daemon;
    try {
        const key = join(dir, 'host'), conf = join(dir, 'sshd.conf');
        execFileSync('ssh-keygen', ['-q', '-t', 'ecdsa', '-b', '256', '-N', '', '-f', key]);
        const fingerprint = execFileSync('ssh-keygen', ['-lf', key + '.pub'], {encoding: 'utf8'}).split(' ')[1];
        const socket = net.createServer();
        socket.listen(0, '127.0.0.1');
        await once(socket, 'listening');
        const port = socket.address().port;
        socket.close();
        await once(socket, 'close');
        await writeFile(conf, [
            'ListenAddress 127.0.0.1', 'Port ' + port, 'PidFile "' + join(dir, 'pid') + '"', 'HostKey "' + key + '"',
            'PasswordAuthentication no', 'KbdInteractiveAuthentication no', 'PubkeyAuthentication no', 'DenyUsers *'
        ].join('\n') + '\n');
        daemon = spawn('/usr/sbin/sshd', ['-D', '-e', '-f', conf], {stdio: ['ignore', 'ignore', 'pipe'], env: {...process.env, LC_ALL: 'C'}});
        await new Promise((resolve, reject) => {
            let text = '';
            const timer = setTimeout(() => reject(Error('Local sshd timeout')), 5000);
            daemon.once('error', e => { clearTimeout(timer); reject(e); });
            daemon.once('exit', () => { clearTimeout(timer); reject(Error(text)); });
            daemon.stderr.on('data', bytes => {
                text += bytes;
                if (text.includes('Server listening')) { clearTimeout(timer); resolve(); }
            });
        });
        const {hostKey, cipher} = api.sshHandshake('127.0.0.1', port, fingerprint);
        assert.equal(hostKey, 'ecdsa-sha2-nistp256');
        assert(cipher);
    } finally {
        if (daemon?.pid && daemon.exitCode === null && daemon.signalCode === null) {
            const ended = once(daemon, 'exit');
            daemon.kill();
            await ended;
        }
        await rm(dir, {recursive: true, force: true});
    }
}

export async function checkNetwork(api) {
    const done = [];
    assert.equal(api.parseIP('2001:db8::1'), '2001:db8::1');
    assert.throws(() => api.parseIP('256.0.0.0'));
    done.push('libcares.a');
    assert.equal(api.eventBackend(), 'epoll');
    done.push('libevent_core.a', 'libevent_pthreads.a');
    assert.deepEqual(api.parseURI('https://example.test:8443/docs?q=42'), {
        scheme: 'https', host: 'example.test', port: 8443, path: '/docs', query: 'q=42'
    });
    done.push('libevent_extra.a');
    assert.deepEqual(api.endpoint('127.0.0.1:8000'), {ip: '127.0.0.1', port: 8000});
    assert.deepEqual(api.endpoint('[::1]:8080'), {ip: '::1', port: 8080});
    assert.throws(() => api.endpoint('127.0.0.1:65536'));
    done.push('liblmx_cute_net.a');
    assert.equal(api.dyadLoopback(), '127.0.0.1');
    done.push('liblmx_sys_dyad.a');
    assert.equal(api.udpLoopback(line), line);
    done.push('liblmx_sys_enet.a');
    const here = fileURLToPath(import.meta.url);
    assert.deepEqual(api.kurlFile(here), await readFile(here));
    done.push('liblmx_klib.a');
    const fixture = new Worker(new URL(import.meta.url), {
        execArgv: [], workerData: {fixture: 'lmx-host-network'}
    });
    try {
        const [[webPort, redisPort, pg, my, mongo]] = await once(fixture, 'message');
        assert.equal(api.encodeURL('1 + Я'), '1%20%2B%20%D0%AF');
        assert.deepEqual(api.curlGet('http://127.0.0.1:' + webPort + '/data'), Buffer.from(line));
        assert.throws(() => api.curlGet('file:///dummy'));
        done.push('libcurl.a');
        assert.equal(api.redisCommand(['GET', 'Я']).toString(), '*2\r\n$3\r\nGET\r\n$2\r\nЯ\r\n');
        assert.deepEqual(api.redis(['PING'], '127.0.0.1', redisPort), ['PONG', '42', null]);
        done.push('liblmx_db_hiredis.a');
        const expected = {columns: ['answer'], rows: [['42']]};
        assert.deepEqual(api.database('postgresql', {
            uri: 'host=127.0.0.1 port=' + pg + ' user=fixture dbname=demo sslmode=disable connect_timeout=3'
        }, 'SELECT 42 AS answer'), expected);
        assert.deepEqual(api.database('mysql', {
            host: '127.0.0.1', port: my, user: 'fixture'
        }, 'SELECT 42 AS answer'), expected);
        const result = api.database('mongodb', {
            uri: 'mongodb://127.0.0.1:' + mongo + '/demo?directConnection=true&serverSelectionTimeoutMS=2000&socketTimeoutMS=3000',
            database: 'demo', collection: 'items'
        }, '{}');
        assert.equal(JSON.parse(result.rows[0][0]).answer.$numberInt, '42');
    } finally { await fixture.terminate(); }

    assert.equal(api.sha256(line), createHash('sha256').update(line).digest('hex'));
    done.push('libcrypto.a');
    assert.equal(api.hex(line), Buffer.from(line).toString('hex'));
    done.push('libsodium.a');
    assert.equal(api.base64(line), Buffer.from(line).toString('base64'));
    done.push('libmbedcrypto.a');
    const ciphers = api.tlsCiphers();
    assert(ciphers.openssl.some(x => x.includes('AES')));
    assert(ciphers.mbedtls.some(x => x.includes('AES')));
    done.push('libssl.a', 'libmbedtls.a');
    assert.deepEqual(api.x509UTC(1709164800), [2024, 2, 29, 0, 0, 0]);
    done.push('libmbedx509.a');
    const peer = generateKeyPairSync('x25519').publicKey.export({format: 'jwk'});
    const x = Buffer.from(peer.x, 'base64url');
    assert.deepEqual(api.x25519Peer(x), x);
    done.push('libeverest.a');
    const ec = generateKeyPairSync('ec', {namedCurve: 'prime256v1'}).publicKey.export({format: 'jwk'});
    assert(api.p256PublicKey(Buffer.concat([Buffer.from(ec.x, 'base64url'), Buffer.from(ec.y, 'base64url')])));
    done.push('libp256m.a');
    assert(api.sshAlgorithms().some(x => x.startsWith('ecdh-')));
    if (process.env.LMX_WASI_TEST_TLS === '1') await checkTLS(api);
    if (process.env.LMX_WASI_TEST_SSH === '1') await checkSSH(api);
    done.push('libssh2.a');
    const sample = JSON.stringify({line, n: 42, empty: null});
    assert.deepEqual(JSON.parse(api.bsonJSON(sample)), JSON.parse(sample));
    done.push('libbson2.a');
    assert.equal(api.mongoDatabase('mongodb://127.0.0.1/demo?appName=LMX'), 'demo');
    done.push('libmongoc2.a');
    assert.equal(api.postgresDatabase('postgresql://127.0.0.1/sample%20db'), 'sample db');
    done.push('liblmx_pq.a');
    const sql = 'SELECT 42', packet = api.mysqlPacket(sql);
    assert.deepEqual([...packet.subarray(0, 5)], [10, 0, 0, 0, 3]);
    assert.equal(packet.toString('utf8', 5), sql);
    done.push('liblmx_db_trilogy.a');
    return done.sort();
}
