import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {parallel, runBatch, runProcess} from './index.mjs';

export async function checkWorkers() {
  const kernel = await WebAssembly.compile(await readFile(new URL('./batch.wasm', import.meta.url)));
  assert.deepEqual(WebAssembly.Module.imports(kernel),
    [{module: 'env', name: 'memory', kind: 'memory'}]);
  const data = Array.from({length: 65536}, (_, i) => (i - 12345) / 4);
  const [large, short] = await Promise.all([runBatch(kernel, data), parallel([-1.5, 3, 0])]);
  assert.deepEqual(large, data.map(x => x * x));
  assert.deepEqual(short, [2.25, 9, 0]);
  assert.deepEqual(await parallel([]), []);
  assert.deepEqual(await parallel([5]), [25]);
  await assert.rejects(parallel([NaN]), /finite numbers/);
  await assert.rejects(parallel(new Array(2)), /finite numbers/);
  await assert.rejects(parallel(new Array(65537)), /65536/);
  await assert.rejects(parallel([Number.MAX_VALUE]), /Non-finite batch result/);

  const app = mode => ({file: process.execPath, args: [fileURLToPath(import.meta.url), mode]});
  const registry = new Map([
    ['echo', app('--echo')], ['pause', app('--pause')], ['many', app('--many')],
    ['bad-path', {file: 'relative'}]
  ]);
  const stdin = 'LMX • Привет\n42\n';
  assert.deepEqual(await runProcess(registry, {name: 'echo', stdin}), {
    code: 7, signal: null, stdout: stdin, stderr: 'diagnostic'
  });
  await assert.rejects(runProcess(registry, {name: 'unknown'}), /not registered/);
  await assert.rejects(runProcess(registry, {name: 'echo', args: []}), /process name/);
  await assert.rejects(runProcess(registry, {name: 'bad-path'}), /host process entry/);
  await assert.rejects(runProcess(registry, {name: 'echo', stdin: 'я'.repeat(32769)}), /64 KiB/);
  await assert.rejects(runProcess(registry, {name: 'echo', timeoutMs: -1}), /timeout/);
  await assert.rejects(runProcess(registry, {name: 'pause', timeoutMs: 20}), /Process timeout/);
  await assert.rejects(runProcess(registry, {name: 'many'}), /256 KiB/);
  console.log('WASM: shared-memory workers, atomics, registered child processes and pipes passed');
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  switch (process.argv[2]) {
    case '--echo':
      process.stdin.pipe(process.stdout);
      process.stderr.write('diagnostic');
      process.exitCode = 7;
      break;
    case '--many':
      process.stdout.write(Buffer.alloc(262145));
      break;
    case '--pause':
      setTimeout(() => {}, 3000);
      break;
    default:
      await checkWorkers();
  }
}
