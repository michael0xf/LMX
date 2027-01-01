// Compile a Tool product with Zig's WASI libc. No changes to generated C.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {execFileSync} from 'node:child_process';

const here = path.dirname(fileURLToPath(import.meta.url));

export function compile(product, output = path.join(product, 'lmx.wasm')) {
    const settings = fs.readFileSync(path.join(here, 'lmx.build'), 'utf8');
    const flags = settings.match(/^default\.switches=(.+)$/m)[1].trim().split(/\s+/)
        .filter(flag => flag !== '-pthread');
    const threads = ['pthread_getattr_np', 'pthread_create', 'pthread_cond_timedwait'];
    execFileSync(process.env.ZIG || 'zig', [
        'cc', '-target', 'wasm32-wasi', '-O1', '-I', here,
        '-D_WASI_EMULATED_MMAN', '-lwasi-emulated-mman', ...flags,
        ...threads.map(name => '-D' + name + '=lmx_' + name),
        '-Wno-everything', '-Werror=implicit-function-declaration',
        '-mexception-handling', '-mllvm', '-wasm-enable-sjlj', '-mllvm', '-wasm-use-legacy-eh=true',
        path.resolve(product, 'lmx.c'), path.join(here, 'system.c'), path.join(here, 'tag.s'),
        '-o', path.resolve(output), '-Wl,--stack,8388608', '-Wl,--export-table',
        '-Wl,--export=__stack_pointer', '-Wl,-s'
    ], {stdio: 'inherit'});
}

if (pathToFileURL(process.argv[1]).href === import.meta.url) {
    if (process.argv.length !== 3 && process.argv.length !== 4)
        throw new Error('node LMX-Tool/compile.mjs PRODUCT [OUTPUT.wasm]');
    compile(...process.argv.slice(2));
}
