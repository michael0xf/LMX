// The guest is synchronous. A separate event loop drives TCP while Dyad
// waits in select(). AF_UNIX shares the host's POSIX descriptor table.
import { MessageChannel, receiveMessageOnPort, Worker } from 'node:worker_threads';
import { isIP } from 'node:net';

const FIRST = 4096, LIMIT = 256, UNIX = 3;
const ACCES = 2, BADF = 8, FAULT = 21, INVAL = 28, IO = 29, NOTSUP = 58, TIMEDOUT = 73;
const tcp = fd => fd >= FIRST && fd < FIRST + LIMIT;
const local = ip => ip === '::1' || (isIP(ip) === 4 && ip.startsWith('127.'));

export function createNetwork(memory, { unix, allowRemote = false } = {}) {
  const ready = new Int32Array(new SharedArrayBuffer(4));
  let worker, port, closed = false;

  function close() {
    closed = true;
    port?.close();
    return worker?.terminate();
  }

  function call(method, ...args) {
    if (closed) return -BADF;
    if (!worker) {
      const { port1, port2 } = new MessageChannel();
      port = port1;
      worker = new Worker(new URL('./tcp.mjs', import.meta.url), {
        workerData: { port: port2, ready, first: FIRST, limit: LIMIT },
        transferList: [port2], execArgv: []
      });
      worker.on('error', close);
      worker.unref();
    }
    Atomics.store(ready, 0, 0);
    port.postMessage({ method, args });
    // An unresponsive host must not leave the calling actor asleep forever.
    const deadline = 15000 + (method === 'wait' ? args[1] : 0);
    if (Atomics.wait(ready, 0, 0, deadline) === 'timed-out') {
      close();
      return -TIMEDOUT;
    }
    return receiveMessageOnPort(port)?.message ?? -IO;
  }

  const bytes = (p, n) => Buffer.from(memory().buffer, p >>> 0, n >>> 0);
  const putIP = (p, ip) => {
    if (!isIP(ip) || ip.length >= 46) return -INVAL;
    bytes(p, ip.length + 1).write(ip + '\0', 'ascii');
    return 0;
  };
  function uds(method, ...args) {
    if (closed) return -BADF;
    if (!unix?.[method]) return -NOTSUP;
    return unix[method](...args);
  }
  const owner = (method, fd, ...args) =>
    tcp(fd) ? call(method, fd, ...args) : uds(method, fd, ...args);

  const imports = {
    socket(family, flags) {
      return family === UNIX ? uds('socket', flags) : call('socket', family);
    },
    address(fd, outgoing, family, p, n, port) {
      const raw = bytes(p, n);
      if (family === UNIX) return uds(outgoing ? 'connect' : 'bind', fd, raw);
      const address = raw.toString('ascii');
      if (!tcp(fd) || !isIP(address)) return -INVAL;
      if (!allowRemote && !local(address)) return -ACCES;
      return call(outgoing ? 'connect' : 'bind', fd, address, port);
    },
    listen: (fd, backlog) => owner('listen', fd, backlog),
    accept: (fd, flags) => owner('accept', fd, flags),
    error: fd => owner('error', fd),
    peercred(fd, p) {
      const ids = uds('peercred', fd);
      if (typeof ids === 'number' && ids < 0) return ids;
      const fields = [ids?.pid, ids?.uid, ids?.gid];
      if (!fields.every(Number.isInteger)) return -IO;
      const view = bytes(p, 12);
      fields.forEach((id, i) => view.writeUInt32LE(id >>> 0, 4 * i));
      return 0;
    },
    close: fd => call('close', fd),
    noDelay: (fd, on) => call('noDelay', fd, on),
    send(fd, p, n) {
      const data = bytes(p, Math.min(n >>> 0, 65536));
      return call('send', fd, Uint8Array.from(data));
    },
    recv(fd, p, n, peek = 0) {
      const out = bytes(p, Math.min(n >>> 0, 65536));
      const data = call('recv', fd, out.length, peek);
      if (typeof data === 'number') return data;
      out.set(data);
      return data.length;
    },
    name(fd, remote, p, port) {
      const result = call('name', fd, remote);
      if (typeof result === 'number') return result;
      bytes(port, 4).writeInt32LE(result.port);
      return putIP(p, result.address);
    },
    lookup(p, n, out) {
      if (n < 1 || n > 255) return -INVAL;
      let host = bytes(p, n).toString();
      if (host.toLowerCase() === 'localhost') host = '127.0.0.1';
      if (!allowRemote && !local(host)) return -ACCES;
      const address = isIP(host) ? host : call('lookup', host);
      return typeof address === 'number' ? address : putIP(out, address);
    },
    wait(p, count, ms) {
      if (count < 0 || count > LIMIT || ms < 0) return -INVAL;
      const events = bytes(p, count);
      const result = call('wait', Uint8Array.from(events), ms);
      if (typeof result === 'number') return result;
      events.set(result);
      return 0;
    }
  };
  // Validate each guest pointer against the current memory, including after
  // memory.grow. Guest errors become WASI errno, not uncaught Node exceptions.
  const lmx_net = {};
  for (const [name, fn] of Object.entries(imports)) {
    lmx_net[name] = (...args) => {
      try { return fn(...args); }
      catch (err) { return err instanceof RangeError ? -FAULT : -IO; }
    };
  }
  // Commander adds an explicit TCP descriptor to the transfer import.
  // Name lookup, connect and select already use the same Dyad host calls.
  const lmx_transfer = {
    io(op, p, n, arg, fd) {
      if (!tcp(fd)) return -BADF;
      switch (op) {
        case 2: return lmx_net.send(fd, p, n);
        case 3: return lmx_net.recv(fd, p, n, arg);
        case 5: return lmx_net.noDelay(fd, arg);
        case 6: return call('keepAlive', fd, arg);
        default: return -INVAL;
      }
    }
  };
  return { lmx_net, lmx_transfer, close };
}
