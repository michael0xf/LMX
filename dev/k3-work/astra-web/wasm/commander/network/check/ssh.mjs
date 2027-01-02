import { strict as assert } from 'node:assert';
import { once } from 'node:events';
import { readFileSync } from 'node:fs';
import { createServer } from 'node:net';
import { isMainThread, Worker, workerData } from 'node:worker_threads';
import { WASI } from 'node:wasi';
import { createNetwork } from '../network.mjs';

if (isMainThread) {
  let identified = false;
  const server = createServer(socket => {
    let line = '';
    socket.on('data', bytes => {
      line += bytes.toString('ascii');
      if (!line.endsWith('\n?')) return;
      assert.match(line, /^SSH-2\.0-/);
      identified = true;
      socket.write('!');
    });
  });
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  try {
    const worker = new Worker(new URL(import.meta.url), {
      workerData: { module: new WebAssembly.Module(readFileSync(process.argv[2])), port: server.address().port }
    });
    const [code] = await once(worker, 'exit');
    assert.equal(code, 0);
    assert(identified);
  } finally {
    server.close();
  }
} else {
  const wasi = new WASI({ version: 'preview1', returnOnExit: true,
    args: ['ssh-test', 'http://127.0.0.1:' + workerData.port + '/'] });
  const net = createNetwork(() => instance.exports.memory);
  const instance = new WebAssembly.Instance(workerData.module, {
    ...wasi.getImportObject(), lmx_net: net.lmx_net, lmx_transfer: net.lmx_transfer
  });
  try { process.exitCode = wasi.start(instance); }
  finally { await net.close(); }
}
