// Optional integration test with disposable local servers. Prefer a private PostgreSQL socket.
// Use loopback + SCRAM on hosts without private Unix socket support.
import assert from 'node:assert/strict';
import {execFileSync, spawn} from 'node:child_process';
import {randomBytes} from 'node:crypto';
import {mkdtempSync, rmSync, writeFileSync} from 'node:fs';
import {createServer} from 'node:net';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {setTimeout as delay} from 'node:timers/promises';
import {pathToFileURL} from 'node:url';

const loopback = '127.0.0.1';
async function ephemeralPort() {
    const socket = createServer();
    await new Promise((resolve, reject) => socket.once('error', reject).listen(0, loopback, resolve));
    const {port} = socket.address();
    await new Promise(resolve => socket.close(resolve));
    return port;
}

async function useTcp(directory) {
    if (process.platform === 'win32' || process.env.LMX_TEST_PG_TCP === '1') return true;
    if (process.env.LMX_TEST_PG_TCP === '0') return false;
    const probe = createServer();
    try {
        await new Promise((resolve, reject) =>
            probe.once('error', reject).listen(join(directory, '.s.PGSQL.5432'), resolve));
        return false;
    } catch (error) {
        if (!['EACCES','EPERM','EAFNOSUPPORT','ENOSYS','ENAMETOOLONG'].includes(error.code)) throw error;
        return true;
    } finally {
        if (probe.listening) await new Promise(resolve => probe.close(resolve));
    }
}

// Wait for the child itself to announce successful startup. A port collision
// must fail the test before any clients start.
async function withServer(file, args, options, ready, check) {
    const child = spawn(file, args, {...options, stdio: ['ignore', 'pipe', 'pipe']});
    let output = '', failure;
    child.stdout.on('data', data => { output += data; });
    child.stderr.on('data', data => { output += data; });
    child.on('error', e => { failure = e; });
    const closed = new Promise(resolve => child.once('close', resolve));
    const deadline = Date.now() + 20000;
    try {
        while (!ready.test(output)) {
            if (failure) throw failure;
            if (child.exitCode !== null || child.signalCode || Date.now() > deadline)
                throw Error(file + ' startup failed\n' + output);
            await delay(30);
        }
        await check();
    } finally {
        if (child.pid && child.exitCode === null && !child.signalCode) {
            child.kill('SIGTERM');
            const timer = setTimeout(() => child.kill('SIGKILL'), 5000);
            try { await closed; } finally { clearTimeout(timer); }
        }
    }
}

export async function checkDatabases(api) {
    assert(process.getuid?.() !== 0, 'Run the database checks without root privileges');
    const pg = process.env.LMX_PG_BINDIR ||
        execFileSync('pg_config', ['--bindir'], {encoding: 'utf8'}).trim();
    const root = mkdtempSync(join(tmpdir(), 'lmx-db-'));
    const data = join(root, 'pg');
    const options = {cwd: root, env: {PATH: process.env.PATH, HOME: root, LC_ALL: 'C'}};
    const run = (name, ...args) => execFileSync(join(pg, name), args, {...options, timeout: 30000});
    try {
        const tcp = await useTcp(root);
        const pgPort = tcp ? String(await ephemeralPort()) : '5432';
        const pgHost = tcp ? loopback : root;
        const password = randomBytes(24).toString('hex');
        const pwFile = join(root, 'init-password');
        writeFileSync(pwFile, password + '\n', {mode: 0o600});
        run('initdb', '-D', data, '--no-sync', '-E', 'UTF8', '-U', 'lmx',
            '--locale=C', '--auth-local=trust', '--pwfile=' + pwFile,
            tcp ? '--auth-host=scram-sha-256' : '--auth-host=reject');
        await withServer(join(pg, 'postgres'), ['-D', data, '-h', tcp ? loopback : '', '-k', tcp ? '' : root, '-p', pgPort,
            '-c', 'unix_socket_permissions=0700'], options, /database system is ready to accept connections/, async () => {
            if (tcp) options.env.PGPASSWORD = password;
            run('createdb', '-h', pgHost, '-p', pgPort, '-U', 'lmx', '-w', 'lmx_test');
            delete options.env.PGPASSWORD;
            const uri = "host='" + pgHost.replace(/[\\']/g, "\\$&") + "' port=" + pgPort + ' password=' + password +
                ' user=lmx dbname=lmx_test sslmode=disable connect_timeout=3';
            const query = (sql, limit) => api.database('postgresql', {uri}, sql, limit);
            assert.deepEqual(await query("SELECT 6*7 AS answer, 'Привет' AS message, NULL AS absent"), {
                columns: ['answer', 'message', 'absent'], rows: [['42', 'Привет', null]]
            });
            assert.deepEqual((await query('SELECT generate_series(1, 5) AS n', 2)).rows, [['1'], ['2']]);
            console.log('PostgreSQL integration passed');
        });
        const port = await ephemeralPort();
        await withServer(process.env.LMX_REDIS_SERVER || 'redis-server', [
            '--dir', root, '--bind', loopback, '--port', String(port), '--daemonize', 'no',
            '--save', '', '--appendonly', 'no', '--protected-mode', 'yes', '--loglevel', 'notice'
        ], options, /ready to accept connections/i, async () => {
            const redis = (...args) => api.redis(args, loopback, port);
            assert.equal(await redis('PING'), 'PONG');
            assert.equal(await redis('SET', 'msg', 'Привет мир'), 'OK');
            assert.equal(await redis('INCRBY', 'counter', '42'), '42');
            assert.deepEqual(await redis('MGET', 'msg', 'counter', 'missing'), ['Привет мир', '42', null]);
            assert.equal(await redis('DEL', 'counter', 'msg'), '2');
            console.log('Redis integration passed');
        });
    } finally {
        rmSync(root, {recursive: true, force: true});
    }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    const mode = process.argv[2] ?? '--portable';
    if (!['--portable','--native','--both'].includes(mode)) throw Error('Expected --portable, --native or --both');
    if (mode !== '--native') {
        console.log('Testing portable database clients');
        await checkDatabases(await import('../clients/index.mjs'));
    }
    if (mode !== '--portable') {
        console.log('Testing native database clients');
        const {openHost} = await import('./index.mjs');
        const host = openHost();
        if (typeof host.bind !== 'function') throw Error('Build the optional native provider before testing it');
        await checkDatabases(host.network);
    }
}
