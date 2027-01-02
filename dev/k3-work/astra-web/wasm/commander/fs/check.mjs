// Use real WASI preopens and inject failures between the two filesystem calls.
import assert from 'node:assert/strict';
import {mkdtempSync, mkdirSync, readFileSync, writeFileSync, readdirSync,
    lstatSync, statSync, renameSync, symlinkSync, rmSync, existsSync} from 'node:fs';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {WASI} from 'node:wasi';

const module = await WebAssembly.compile(readFileSync(process.argv[2]));
const mask = process.umask(0o077);
try {
    for (const scenario of ['basic', 'interrupt', 'unlink', 'replace-source', 'replace-target', 'random', 'collision']) {
        const base = mkdtempSync(join(tmpdir(), 'lmx-wasi-fs-'));
        try {
            const left = join(base, 'left'), right = join(base, 'right');
            const source = join(left, 'source'), target = join(right, 'moved');
            const outside = join(base, 'outside');
            for (const dir of [left, right, outside, join(left, 'folder')]) mkdirSync(dir);
            writeFileSync(source, 'original');
            writeFileSync(join(right, 'occupied'), 'unrelated');
            writeFileSync(join(outside, 'protected'), 'protected');
            symlinkSync('source', join(left, 'link'));
            symlinkSync(outside, join(right, 'escape'));
            symlinkSync(join(outside, 'protected'), join(right, 'symlink'));
            const wasi = new WASI({version: 'preview1', args: ['test', scenario],
                preopens: {'/left': left, '/right': right}});
            const imports = {...wasi.wasiImport};
            let injected = false;
            const interrupt = new Error('interrupted after link');
            imports.path_link = (...args) => {
                const result = wasi.wasiImport.path_link(...args);
                if (result || scenario === 'basic') return result;
                if (scenario === 'interrupt') { injected = true; throw interrupt; }
                if (['replace-source', 'replace-target'].includes(scenario)) {
                    const changed = scenario === 'replace-source' ? source : target;
                    renameSync(changed, changed + '.saved');
                    writeFileSync(changed, 'unrelated');
                    injected = true;
                }
                return result;
            };
            if (scenario === 'unlink') imports.path_unlink_file = () => {
                injected = true;
                return 2; // WASI EACCES
            };
            if (scenario === 'random') imports.random_get = () => {
                injected = true;
                return 29; // WASI EIO
            };
            if (scenario === 'collision') {
                writeFileSync(join(left, 'stage.AAAAAA'), 'untouched');
                mkdirSync(join(left, 'session.CCCCCC'));
                let request = 0;
                imports.random_get = (p, n) => {
                    new Uint8Array(instance.exports.memory.buffer, p, n).fill(request++);
                    injected = true;
                    return 0;
                };
            }
            const instance = await WebAssembly.instantiate(module, {wasi_snapshot_preview1: imports});
            if (scenario === 'interrupt') assert.throws(() => wasi.start(instance), e => e === interrupt);
            else assert.equal(wasi.start(instance), 0, scenario);
            assert.equal(readFileSync(join(right, 'occupied'), 'utf8'), 'unrelated');
            assert.equal(readFileSync(join(outside, 'protected'), 'utf8'), 'protected');
            assert.deepEqual(readdirSync(outside), ['protected']);
            assert.deepEqual(readdirSync(base).sort(), ['left', 'outside', 'right']);
            assert(lstatSync(join(right, 'symlink')).isSymbolicLink());
            if (scenario === 'basic') {
                assert(!existsSync(source));
                const files = readdirSync(join(left, 'folder'));
                assert.equal(files.length, 1);
                const file = join(left, 'folder', files[0]);
                assert.equal(readFileSync(file, 'utf8'), 'vars');
                const dir = join(left, readdirSync(left).find(name => name.startsWith('ide-')));
                assert.match(files[0], /^vars\.[a-zA-Z0-9]{6}$/);
                assert.match(dir, /ide-[a-zA-Z0-9]{6}$/);
                assert(statSync(dir).isDirectory());
                assert.equal(statSync(file).mode & 0o077, 0);
                assert.equal(statSync(dir).mode & 0o077, 0);
            } else {
                assert(injected, scenario);
                assert.equal(readFileSync(source, 'utf8'), scenario === 'replace-source' ? 'unrelated' : 'original');
            }
            if (scenario === 'collision') {
                assert.equal(readFileSync(join(left, 'stage.AAAAAA'), 'utf8'), 'untouched');
                assert(statSync(join(left, 'stage.BBBBBB')).isFile());
                assert(statSync(join(left, 'session.CCCCCC')).isDirectory());
                assert(statSync(join(left, 'session.DDDDDD')).isDirectory());
            }
            if (scenario === 'random' || scenario === 'collision') assert(!existsSync(target));
            else {
                assert.equal(readFileSync(target, 'utf8'), scenario === 'replace-target' ? 'unrelated' : 'original');
            }
            console.log('WASI filesystem passed:', scenario);
        } finally {
            rmSync(base, {recursive: true, force: true});
        }
    }
} finally {
    process.umask(mask);
}
