import {spawn} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {availableParallelism} from 'node:os';
import {isAbsolute} from 'node:path';
import {Worker} from 'node:worker_threads';

let cached;
const page = 65536;

// Host API for kernels following batch.c's run(count, rank, workers) contract.
// A fresh shared memory keeps unrelated calls independent.
export async function runBatch(module, values) {
  const imports = WebAssembly.Module.imports(module);
  if (imports.length !== 1 || imports[0].module !== 'env' ||
      imports[0].name !== 'memory' || imports[0].kind !== 'memory')
    throw TypeError('The batch kernel may import only env.memory');
  if (!Array.isArray(values) || values.length > 65536)
    throw TypeError('Expected an array of up to 65536 numbers');
  const count = values.length;
  if (!count) return [];
  const memory = new WebAssembly.Memory({initial: 10, maximum: 10, shared: true});
  const state = new Int32Array(memory.buffer, page, 3);
  const data = new Float64Array(memory.buffer, page + 64, count);
  for (let i = 0; i < count; i++) {
    if (!Number.isFinite(values[i])) throw TypeError('Expected finite numbers');
    data[i] = values[i];
  }
  const workers = Math.min(count, 4, Math.max(2, availableParallelism()));
  Atomics.store(state, 0, workers); // Initial items are assigned by lane number.
  const group = [];
  let ready = 0, timer;
  try {
    const jobs = Array.from({length: workers}, (_, rank) => {
      const worker = new Worker(new URL('./worker.mjs', import.meta.url), {
        workerData: {module, memory, count, rank, workers},
        execArgv: []
      });
      group.push(worker);
      return new Promise((resolve, reject) => {
        let done;
        worker.on('message', message => {
          if (message === 'ready') {
            if (++ready === workers) for (const lane of group) lane.postMessage('start');
          } else done = message;
        });
        worker.once('error', reject);
        worker.once('exit', status => {
          if (status || !Number.isInteger(done) || done < 1 || done > count)
            reject(new Error('Batch worker ' + rank + ' failed'));
          else resolve(done);
        });
      });
    });
    const timeout = new Promise((_, reject) => {
      timer = setTimeout(() => reject(new Error('Batch timeout')), 30000);
    });
    const totals = await Promise.race([Promise.all(jobs), timeout]);
    if (totals.reduce((a, b) => a + b, 0) !== count || Atomics.load(state, 1) !== count ||
        Atomics.load(state, 2) !== (1 << workers) - 1) throw Error('Incomplete batch');
    if (!data.every(Number.isFinite)) throw RangeError('Non-finite batch result');
    return Array.from(data);
  } finally {
    clearTimeout(timer);
    await Promise.allSettled(group.map(worker => worker.terminate()));
  }
}

export async function parallel(values) {
  cached ??= readFile(new URL('./batch.wasm', import.meta.url)).then(bytes => WebAssembly.compile(bytes));
  return runBatch(await cached, values);
}

// The registry belongs to the embedding application. Only a registered name,
// a UTF-8 input stream and a bounded timeout come from the caller of the service.
export async function runProcess(registry, request) {
  if (!(registry instanceof Map) || !request || typeof request !== 'object' ||
      Array.isArray(request) || !Object.hasOwn(request, 'name') ||
      Object.keys(request).some(k => !['name', 'stdin', 'timeoutMs'].includes(k)))
    throw TypeError('Expected a process name, optional stdin and timeoutMs');
  const {name, stdin = '', timeoutMs = 5000} = request;
  if (typeof name !== 'string' || !registry.has(name)) throw Error('Process not registered');
  if (typeof stdin !== 'string' || Buffer.byteLength(stdin) > 65536)
    throw TypeError('Expected UTF-8 input up to 64 KiB');
  if (!Number.isInteger(timeoutMs) || timeoutMs < 1 || timeoutMs > 30000)
    throw RangeError('Process timeout must be 1 to 30000 ms');
  const {file, args = []} = registry.get(name);
  if (typeof file !== 'string' || !isAbsolute(file) || !Array.isArray(args) ||
      !args.every(arg => typeof arg === 'string')) throw TypeError('Invalid host process entry');

  return new Promise((resolve, reject) => {
    const group = process.platform !== 'win32';
    const child = spawn(file, args, {
      shell: false, stdio: 'pipe', windowsHide: true, detached: group, env: {}
    });
    const stdout = [], stderr = [];
    let size = 0, failure;
    const timer = setTimeout(() => stop(new Error('Process timeout')), timeoutMs);
    function stop(err) {
      if (failure) return;
      failure = err;
      clearTimeout(timer);
      if (child.pid) {
        try {
          if (group) process.kill(-child.pid, 'SIGKILL');
          else child.kill('SIGKILL');
        } catch { child.kill('SIGKILL'); }
      }
      // Closing the streams also handles an exited child whose descendants
      // inherited a pipe and have kept it open.
      for (const pipe of child.stdio) pipe?.destroy();
    }
    child.once('error', stop);
    child.stdin.on('error', err => {
      if (err.code !== 'EPIPE') stop(err);
    });
    for (const [stream, chunks] of [[child.stdout, stdout], [child.stderr, stderr]]) {
      stream.on('error', stop);
      stream.on('data', bytes => {
        if (failure) return;
        size += bytes.length;
        if (size > 262144) stop(new Error('Process output exceeds 256 KiB'));
        else chunks.push(bytes);
      });
    }
    child.once('close', (code, signal) => {
      clearTimeout(timer);
      if (failure) reject(failure);
      else resolve({code, signal, stdout: Buffer.concat(stdout).toString('utf8'),
        stderr: Buffer.concat(stderr).toString('utf8')});
    });
    child.stdin.end(stdin);
  });
}
