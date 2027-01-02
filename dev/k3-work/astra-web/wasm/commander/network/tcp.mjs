// One worker per Commander instance. Requests are serialized by its guest.
// No polling interval: socket events and the select deadline wake the actor.
import { workerData } from 'node:worker_threads';
import { createServer, Socket, isIP } from 'node:net';
import { lookup } from 'node:dns/promises';
import { once } from 'node:events';

const { port, ready, first, limit } = workerData;
const errno = {
  EACCES: 2, EADDRINUSE: 3, EADDRNOTAVAIL: 4, EAFNOSUPPORT: 5, EAGAIN: 6,
  EALREADY: 7, EBADF: 8, ECONNABORTED: 13, ECONNREFUSED: 14, ECONNRESET: 15,
  EHOSTUNREACH: 23, ENOTFOUND: 23, EAI_AGAIN: 6, EINPROGRESS: 26, EINVAL: 28,
  EIO: 29, EISCONN: 30, EMFILE: 33, ENETDOWN: 38, ENETUNREACH: 40,
  ENOBUFS: 42, ENOTCONN: 53, EPIPE: 64, ETIMEDOUT: 73
};
const failure = err => errno[err.code] ?? errno.EIO;
const table = new Map();
let wake;

function allocate(entry) {
  for (let fd = first; fd < first + limit; ++fd) {
    if (!table.has(fd)) {
      table.set(fd, entry);
      return fd;
    }
  }
  return -errno.EMFILE;
}

function watch(entry, socket, connected) {
  entry.socket = socket;
  entry.connected = connected;
  socket.on('connect', () => {
    entry.connected = true;
    if (entry.noDelay !== undefined) socket.setNoDelay(entry.noDelay);
    if (entry.keepAlive !== undefined) socket.setKeepAlive(entry.keepAlive);
    wake?.();
  });
  socket.on('error', err => { entry.error = failure(err); wake?.(); });
  socket.on('readable', () => wake?.());
  socket.on('drain', () => wake?.());
  socket.on('end', () => wake?.());
  socket.on('close', () => wake?.());
}

function state(entry) {
  if (entry.error) return 7;
  if (entry.server) return entry.queue.length ? 1 : 0;
  const s = entry.socket;
  if (!s || !entry.connected) return 0;
  const read = s.readableLength || s.readableEnded || s.destroyed;
  return (read ? 1 : 0) | (!s.writableNeedDrain ? 2 : 0);
}

function wait(mask, ms) {
  return new Promise(resolve => {
    let timer;
    wake = () => {
      const events = new Uint8Array(mask.length);
      let count = 0;
      for (let i = 0; i < mask.length; i++) {
        if (!mask[i]) continue;
        const entry = table.get(first + i);
        if (!entry) return done(-errno.EBADF);
        events[i] = mask[i] & state(entry);
        if (events[i]) count++;
      }
      if (count || !ms) done(events);
    };
    function done(result) {
      clearTimeout(timer);
      wake = undefined;
      resolve(result);
    }
    if (ms) timer = setTimeout(() => done(new Uint8Array(mask.length)), ms);
    wake();
  });
}

async function dispatch(method, fd, value, n) {
  if (method === 'wait') return wait(fd, value);
  if (method === 'lookup') return (await lookup(fd)).address;
  if (method === 'socket') return allocate({ family: fd });
  const entry = table.get(fd);
  if (!entry) return -errno.EBADF;
  const { socket, server, queue } = entry;
  switch (method) {
    case 'bind':
    case 'connect': {
      if (socket || server) return -errno.EISCONN;
      if (isIP(value) !== (entry.family === 1 ? 4 : 6)) return -errno.EAFNOSUPPORT;
      if (method === 'bind') {
        if (entry.bound) return -errno.EINVAL;
        // Node acquires the local address atomically with listen/connect.
        entry.bound = { host: value, port: n };
        return 0;
      }
      const client = new Socket({ allowHalfOpen: true });
      watch(entry, client, false);
      try {
        client.connect({ host: value, port: n, localAddress: entry.bound?.host, localPort: entry.bound?.port });
      } catch (err) {
        entry.error = failure(err);
        client.destroy();
        return -entry.error;
      }
      return -errno.EINPROGRESS;
    }
    case 'listen': {
      if (!entry.bound || socket || server) return -errno.EINVAL;
      entry.queue = [];
      const backlog = Math.max(1, Math.min(value, limit));
      const listener = createServer({ allowHalfOpen: true, pauseOnConnect: true }, peer => {
        if (entry.queue.length >= backlog) return peer.destroy();
        const pending = { family: entry.family };
        watch(pending, peer, true);
        entry.queue.push(pending);
        wake?.();
      });
      entry.server = listener;
      listener.on('error', err => { entry.error = failure(err); wake?.(); });
      listener.listen({ ...entry.bound, backlog, exclusive: true });
      await once(listener, 'listening');
      return 0;
    }
    case 'accept': {
      if (!server) return -errno.EINVAL;
      if (!queue.length) return -(entry.error || errno.EAGAIN);
      const child = allocate(queue[0]);
      if (child >= 0) queue.shift();
      return child;
    }
    case 'error': return entry.error ?? 0;
    case 'name': {
      if (value) {
        if (!socket?.remoteAddress) return -errno.ENOTCONN;
        return { address: socket.remoteAddress, port: socket.remotePort };
      }
      const local = (socket || server)?.address();
      return local?.address ? local : -errno.ENOTCONN;
    }
    case 'close':
      table.delete(fd);
      if (server) {
        server.close();
        for (const pending of queue) pending.socket.destroy();
      }
      if (socket) {
        if (entry.connected && !socket.destroyed) socket.destroySoon();
        else socket.destroy();
      }
      return 0;
    case 'noDelay':
    case 'keepAlive':
      if (server) return -errno.EINVAL;
      entry[method] = !!value;
      if (entry.connected) {
        if (method === 'noDelay') socket.setNoDelay(!!value);
        else socket.setKeepAlive(!!value);
      }
      return 0;
    case 'recv':
      if (!socket) return -errno.ENOTCONN;
      if (!value) return 0;
      if (socket.readableLength) {
        const data = socket.read(Math.min(value, socket.readableLength));
        if (data) {
          if (n) socket.unshift(data); // MSG_PEEK
          return Uint8Array.from(data);
        }
      }
      if (entry.error) return -entry.error;
      if (socket.readableEnded || socket.destroyed) return 0;
      socket.read(0);
      return -errno.EAGAIN;
    case 'send':
      if (entry.error) return -entry.error;
      if (!entry.connected) return -errno.ENOTCONN;
      if (!socket.writable) return -errno.EPIPE;
      if (socket.writableNeedDrain) return -errno.EAGAIN;
      socket.write(value);
      return value.length;
    default: return -errno.EINVAL;
  }
}

port.on('message', async ({ method, args }) => {
  try { port.postMessage(await dispatch(method, ...args)); }
  catch (err) { port.postMessage(-failure(err)); }
  Atomics.store(ready, 0, 1);
  Atomics.notify(ready, 0);
});
