// Trusted host only. A single preselected local identity, no login prompts,
// no forwarding, no command channel and no guest-provided native pointers.
import {statSync} from 'node:fs';
import {isAbsolute} from 'node:path';
import {isIPv4} from 'node:net';

export function sftp(koffi, lib) {
    const libc = koffi.load(null);
    const functions = new Map();
    function invoke(decl, ...args) {
        if (!functions.has(decl)) functions.set(decl, lib.func(decl));
        return functions.get(decl)(...args);
    }
    function ok(code, operation) {
        if (code !== 0) throw Error('SFTP ' + operation + ' returned ' + code);
    }
    function use(handle, release, action) {
        if (!handle) throw Error('SFTP could not acquire ' + release.split('(')[0]);
        try { return action(handle); } finally { invoke(release, handle); }
    }
    let initialized = false;
    function read({host, port, fingerprint, identity, username, path, maxBytes = 1048576}) {
        if (!isIPv4(host) || !Number.isInteger(port) || port < 1 || port > 65535)
            throw Error('Expected an IPv4 address and port');
        if (typeof fingerprint !== 'string' || !/^SHA256:[A-Za-z0-9+/]{43}$/.test(fingerprint))
            throw Error('Expected pinned OpenSSH host fingerprint');
        if (typeof username !== 'string' || !/^[a-zA-Z0-9_.-]{1,128}$/.test(username)) throw Error('Invalid SFTP user');
        for (const file of [identity, path]) {
            if (!isAbsolute(file) || file.includes('\0') || Buffer.byteLength(file) > 4096)
                throw Error('Expected absolute paths without NUL');
        }
        const key = statSync(identity);
        if (!key.isFile() || key.uid !== process.getuid() || (key.mode & 0o077))
            throw Error('Expected a private identity owned by the current user');
        if (!Number.isInteger(maxBytes) || maxBytes < 1 || maxBytes > 16777216) throw RangeError('Bad SFTP limit');
        if (!initialized) {
            ok(invoke('int libssh2_init(int)', 0), 'startup');
            initialized = true;
        }
        const address = Buffer.alloc(16);
        address.writeUInt16LE(2);
        address.writeUInt16BE(port, 2);
        address.set(host.split('.').map(Number), 4);
        const fd = libc.func('int socket(int, int, int)')(2, 1 | 0x80000, 0);
        if (fd < 0) throw Error('SFTP socket failed');
        try {
            const set = libc.func('int setsockopt(int, int, int, void *, uint32_t)');
            const timeout = new BigInt64Array([5n, 0n]);
            for (const option of [20, 21]) ok(set(fd, 1, option, timeout, timeout.byteLength), 'timeout');
            ok(libc.func('int connect(int, void *, uint32_t)')(fd, address, address.length), 'connect');
            const handle = invoke('void *libssh2_session_init_ex(void *, void *, void *, void *)', null, null, null, null);
            return use(handle, 'int libssh2_session_free(void *)', session => {
                invoke('void libssh2_session_set_timeout(void *, long)', session, 5000);
                ok(invoke('int libssh2_session_handshake(void *, int)', session, fd), 'handshake');
                const hash = invoke('void *libssh2_hostkey_hash(void *, int)', session, 3);
                if (!hash || 'SHA256:' + Buffer.from(koffi.decode(hash, 'uint8_t', 32)).toString('base64').replace(/=+$/, '') !== fingerprint)
                    throw Error('SFTP host key mismatch');
                ok(invoke('int libssh2_userauth_publickey_fromfile_ex(void *, str, unsigned int, str, str, str)',
                    session, username, Buffer.byteLength(username), identity + '.pub', identity, null), 'public key login');
                try {
                    const channel = invoke('void *libssh2_sftp_init(void *)', session);
                    return use(channel, 'int libssh2_sftp_shutdown(void *)', s => {
                        const file = invoke('void *libssh2_sftp_open_ex(void *, str, unsigned int, unsigned long, long, int)',
                            s, path, Buffer.byteLength(path), 1, 0, 0); // LIBSSH2_FXF_READ
                        return use(file, 'int libssh2_sftp_close_handle(void *)', h => {
                            const result = Buffer.alloc(maxBytes + 1);
                            let used = 0;
                            while (used <= maxBytes) {
                                const n = invoke('long libssh2_sftp_read(void *, void *, size_t)',
                                    h, result.subarray(used), result.length - used);
                                if (n < 0) throw Error('SFTP read failed');
                                if (!n) return Buffer.from(result.subarray(0, used));
                                used += n;
                            }
                            throw Error('SFTP download exceeds limit');
                        });
                    });
                } finally {
                    invoke('int libssh2_session_disconnect_ex(void *, int, str, str)', session, 11, 'Done', '');
                }
            });
        } finally { libc.func('int close(int)')(fd); }
    }
    return Object.freeze({read});
}
