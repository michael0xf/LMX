import assert from 'node:assert/strict';
import {once} from 'node:events';
import {mkdtemp, writeFile, rm} from 'node:fs/promises';
import {spawn, execFileSync} from 'node:child_process';
import {userInfo} from 'node:os';
import {join} from 'node:path';
import net from 'node:net';
import {pathToFileURL} from 'node:url';
import {sftp} from './index.mjs';

export async function checkSFTP(api = sftp) {
    const opts = {host:'127.0.0.1', port:22, username:'test', fingerprint:'SHA256:' + 'A'.repeat(43),
                  identity:join(userInfo().homedir, '.lmx-unused'), path:'/sample.bin'};
    await assert.rejects(api.read({...opts, fingerprint:''}), /fingerprint/);
    await assert.rejects(api.read({...opts, path:'relative'}), /absolute/);
    await assert.rejects(api.read({...opts, maxBytes:0}), /limit/);
    if (process.env.LMX_WASI_TEST_SSH !== '1') return;

    if (!process.getuid) throw Error('The local SSH fixture needs a POSIX account and OpenSSH');
    if (process.getuid() === 0) throw Error('Run the SFTP test as a non-root user');
    // OpenSSH checks every ancestor of AuthorizedKeysFile up to the
    // account's home. Shared /tmp is world-writable on standard Linux.
    const dir = await mkdtemp(join(userInfo().homedir, '.lmx-sftp-'));
    let daemon, text = '';
    try {
        const host = join(dir, 'host'), identity = join(dir, 'user'), conf = join(dir, 'sshd.conf');
        const username = userInfo().username;
        if (!/^[a-zA-Z0-9_-]+$/.test(username) || /["\r\n]/.test(dir)) throw Error('Invalid fixture settings');
        for (const key of [host, identity])
            execFileSync('ssh-keygen', ['-q', '-t', 'ecdsa', '-b', '256', '-m', 'PEM', '-N', '', '-f', key]);
        const fingerprint = execFileSync('ssh-keygen', ['-lf', host + '.pub'], {encoding: 'utf8'}).split(' ')[1];
        const path = join(dir, 'sample.bin'), data = Buffer.from([0, 255, 42, 13, 10, 128, 0, 1]);
        await writeFile(path, data);
        const socket = net.createServer();
        socket.listen(0, '127.0.0.1');
        await once(socket, 'listening');
        const port = socket.address().port;
        socket.close();
        await once(socket, 'close');
        await writeFile(conf, [
            'ListenAddress 127.0.0.1', 'Port ' + port, 'PidFile "' + join(dir, 'pid') + '"',
            'HostKey "' + host + '"', 'AllowUsers ' + username, 'AuthorizedKeysFile "' + identity + '.pub"',
            'AuthenticationMethods publickey', 'PermitRootLogin no', 'PasswordAuthentication no',
            'KbdInteractiveAuthentication no', 'PubkeyAuthentication yes', 'DisableForwarding yes',
            'PermitTTY no', 'PermitUserRC no', 'Subsystem sftp internal-sftp', 'ForceCommand internal-sftp -R'
        ].join('\n') + '\n');
        daemon = spawn('/usr/sbin/sshd', ['-D', '-e', '-f', conf], {stdio: ['ignore', 'ignore', 'pipe'],
            env: {...process.env, LC_ALL: 'C'}});
        await new Promise((resolve, reject) => {
            const timer = setTimeout(() => reject(Error('Local SFTP service timeout')), 5000);
            daemon.once('error', e => { clearTimeout(timer); reject(e); });
            daemon.once('exit', () => { clearTimeout(timer); reject(Error(text)); });
            daemon.stderr.on('data', bytes => {
                text += bytes;
                if (text.includes('Server listening')) { clearTimeout(timer); resolve(); }
            });
        });
        const options = {host:'127.0.0.1', port, username, fingerprint, identity, path, maxBytes:data.length};
        assert.deepEqual(await api.read(options), data);
        await assert.rejects(api.read({...options, maxBytes:data.length - 1}), /exceeds limit/);
        await assert.rejects(api.read({...options, fingerprint:opts.fingerprint}), /host key mismatch/);
    } catch (error) {
        if (text) console.error(text.slice(-2000));
        throw error;
    } finally {
        if (daemon?.pid && daemon.exitCode === null && daemon.signalCode === null) {
            const ended = once(daemon, 'exit');
            daemon.kill();
            await ended;
        }
        await rm(dir, {recursive: true, force: true});
    }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    await checkSFTP();
    console.log(process.env.LMX_WASI_TEST_SSH === '1' ?
        'Local SFTP read, limit and host key checks passed' : 'SFTP input checks passed (local sshd test disabled)');
}
