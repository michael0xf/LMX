// Trusted Node host only. No settings or file names are taken from the guest.
import {createHash} from 'node:crypto';
import {constants} from 'node:fs';
import {open} from 'node:fs/promises';
import {isIP} from 'node:net';
import {isAbsolute, posix} from 'node:path';
import Client from 'ssh2/lib/client.js';

async function privateKey(file) {
  const fd = await open(file, constants.O_RDONLY | (constants.O_NOFOLLOW ?? 0) | (constants.O_NONBLOCK ?? 0));
  try {
    const stat = await fd.stat();
    if (!stat.isFile() || !stat.size || stat.size > 1024 * 1024)
      throw TypeError('Expected a local private key file');
    if (process.getuid && (stat.uid !== process.getuid() || (stat.mode & 0o077)))
      throw Error('Expected a private identity owned by the current user');
    return await fd.readFile();
  } finally { await fd.close(); }
}

export async function read({host, port, fingerprint, identity, username, path, maxBytes = 1048576}) {
  if (!isIP(host) || !Number.isInteger(port) || port < 1 || port > 65535)
    throw TypeError('Expected an IP address and port');
  if (typeof fingerprint !== 'string' || !/^SHA256:[A-Za-z0-9+/]{43}$/.test(fingerprint))
    throw TypeError('Expected pinned OpenSSH host fingerprint');
  if (typeof username !== 'string' || !/^[a-zA-Z0-9_.-]{1,128}$/.test(username))
    throw TypeError('Invalid SFTP user');
  if (typeof identity !== 'string' || !isAbsolute(identity) || typeof path !== 'string' ||
      !posix.isAbsolute(path) || [identity,path].some(s => s.includes('\0') || Buffer.byteLength(s) > 4096))
    throw TypeError('Expected absolute paths without NUL');
  if (!Number.isInteger(maxBytes) || maxBytes < 1 || maxBytes > 16777216)
    throw RangeError('Bad SFTP limit');

  const key = await privateKey(identity);
  try {
    return await new Promise((resolve,reject) => {
      const client = new Client();
      let finished = false, mismatch = false;
      const timer = setTimeout(() => finish(Error('SFTP timeout')), 15000);
      function finish(error, data) {
        if (finished) return;
        finished = true;
        clearTimeout(timer);
        if (error) {
          client.destroy();
          reject(mismatch ? Error('SFTP host key mismatch') : error);
        } else {
          client.end();
          resolve(data);
        }
      }

      client.on('error', finish);
      client.once('close', () => finish(Error('SFTP connection closed')));
      client.once('ready', () => client.sftp((error, channel) => {
        if (error) return finish(error);
        channel.on('error', finish);
        const stream = channel.createReadStream(path, {start:0, end:maxBytes});
        const chunks = [];
        let length = 0;
        stream.on('error', finish);
        stream.on('data', chunk => {
          length += chunk.length;
          if (length > maxBytes) return finish(RangeError('SFTP download exceeds limit'));
          chunks.push(chunk);
        });
        stream.once('end', () => finish(null, Buffer.concat(chunks, length)));
      }));
      try {
        client.connect({
          host, port, username, privateKey:key, authHandler:['publickey'], readyTimeout:5000,
          hostVerifier(serverKey) {
            const digest = createHash('sha256').update(serverKey).digest('base64').replace(/=+$/, '');
            mismatch = 'SHA256:' + digest !== fingerprint;
            return !mismatch;
          }
        });
      } catch (error) { finish(error); }
    });
  } finally { key.fill(0); }
}

export const sftp = Object.freeze({read});
