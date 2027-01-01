// The translator and ordinary LMX products run as wasm32-wasi modules.
// Only explicit inputs enter the guest. No host directory is preopened.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {Worker, isMainThread, workerData} from 'node:worker_threads';
import {System} from '../wasi.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));

// Give V8 a separate stack for the translator, independent of the parent
// process's stack limit. This is a single-threaded WASI instance.
export function launch(options) {
    return new Promise((resolve, reject) => {
        const worker = new Worker(new URL(import.meta.url), {
            workerData: options, resourceLimits: {stackSizeMb: 64}
        });
        worker.on('error', reject);
        worker.on('exit', resolve);
    });
}

function load(system, name, file) {
    const stat = fs.lstatSync(file);
    if (stat.isDirectory()) {
        system.folder(name);
        for (const entry of fs.readdirSync(file).sort())
            load(system, name + '/' + entry, path.join(file, entry));
    } else if (stat.isFile()) {
        system.put(name, fs.readFileSync(file));
    } else {
        throw new Error('Expected a regular file or directory: ' + file);
    }
}

async function run({tool = here, args = [], translate, check}) {
    const files = {'/lmx.lmx': fs.readFileSync(path.join(tool, 'lmx.lmx'))};
    if (translate) {
        // Splice reads its item count and writer stamp from the C headline.
        // No full C translation or cached body is required in the archive.
        const c = path.join(tool, 'lmx.c');
        files['/lmx.c'] = fs.readFileSync(fs.existsSync(c) ? c : path.join(tool, 'lmx.header'));
        args = ['/recipe.lm2', '/src', '/program.lm2', '/out'];
    }
    const system = new System({args: ['/lmx', ...args], files,
        out: (bytes, fd) => fs.writeSync(fd, bytes)});
    if (translate) {
        const [recipe, sources, program, output] = translate;
        if (output && fs.existsSync(output) && fs.readdirSync(output).length)
            throw new Error('Use a new or empty output directory: ' + output);
        load(system, '/recipe.lm2', recipe);
        load(system, '/src', sources);
        load(system, '/program.lm2', program);
        system.folder('/out');
    }
    const wasm = fs.readFileSync(path.join(tool, 'lmx.wasm'));
    const {instance} = await WebAssembly.instantiate(wasm, system.imports);
    const code = system.start(instance);
    if (code !== 0 || !translate) return code;
    if (check) {
        for (const name of ['lmx.lmx', 'lmx.build']) {
            const original = fs.readFileSync(path.join(tool, name));
            if (!original.equals(system.get('/out/' + name)))
                throw new Error('Self-translation differs: ' + name);
        }
        if (!system.get('/out/lmx.c')?.length) throw new Error('Tool did not produce C');
        console.log('PASS: WASI Tool reproduced its graph and build settings from src.');
    }
    if (translate[3]) {
        fs.mkdirSync(translate[3], {recursive: true});
        for (const [name, node] of system.nodes) {
            if (!name.startsWith('/out/') || !node.bytes) continue;
            const leaf = name.slice(5);
            if (!leaf || leaf === '.' || leaf === '..' || /[/\\:]/.test(leaf))
                throw new Error('Invalid product name: ' + leaf);
            fs.writeFileSync(path.join(translate[3], leaf), system.get(name), {flag: 'wx'});
        }
    }
    return 0;
}

export function selfBuild(src, output, tool = here) {
    return launch({tool, check: true, translate: [
        path.join(src, 'tool/recipe.lm2'), path.join(src, 'kernel'),
        path.join(src, 'tool/tool-program.lm2'), output
    ]});
}

if (!isMainThread) {
    process.exitCode = await run(workerData);
} else if (pathToFileURL(process.argv[1]).href === import.meta.url) {
    const args = process.argv.slice(2);
    if (args[0] === '--check' && args.length <= 2)
        process.exitCode = await selfBuild(args[1] || path.join(here, '../core/src'));
    else if (args[0] === '--run' && args.length >= 2)
        process.exitCode = await launch({tool: args[1], args: args.slice(2)});
    else if (args[0] === '--tool' && args.length === 6)
        process.exitCode = await launch({tool: args[1], translate: args.slice(2)});
    else if (args.length === 4 && args[0] !== '--tool')
        process.exitCode = await launch({translate: args});
    else {
        console.error('node LMX-Tool/lmx.mjs [--tool REBUILT] RECIPE SOURCES PROGRAM OUTPUT | --check [SRC] | --run PRODUCT [ARGS...]');
        process.exitCode = 2;
    }
}
