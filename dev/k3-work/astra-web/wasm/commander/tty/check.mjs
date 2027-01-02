import {readFileSync} from 'node:fs';
import {WASI} from 'node:wasi';
import {isMainThread, Worker, workerData} from 'node:worker_threads';
import {openTerminal, terminalImports} from './tty.mjs';

if (isMainThread) {
    const tty = openTerminal();
    const worker = new Worker(new URL(import.meta.url), {
        workerData: {state: tty.state, args: process.argv.slice(2)}
    });
    worker.once('error', e => {
        tty.close();
        console.error(e);
        process.exitCode = 1;
    });
    worker.once('exit', code => {
        tty.close();
        process.exitCode ||= code;
    });
} else {
    const {state, args} = workerData;
    const wasi = new WASI({version: 'preview1', args});
    const imports = terminalImports(state, () => instance.exports.memory, wasi.wasiImport);
    const {instance} = await WebAssembly.instantiate(readFileSync(args[0]), imports);
    process.exitCode = wasi.start(instance);
}
