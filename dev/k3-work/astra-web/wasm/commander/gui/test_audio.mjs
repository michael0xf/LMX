import {readFileSync} from 'node:fs';
import {WASI} from 'node:wasi';
import {strict as assert} from 'node:assert';
import {createGUI} from './index.mjs';
import {basename, dirname, resolve} from 'node:path';

const args = ['check'];
const preopens = {};
if (process.argv[3]) {
    const file = resolve(process.argv[3]);
    preopens['/data'] = dirname(file);
    args.push('/data/' + basename(file));
}
let instance, clips = 0, stopped = 0, decoded = 0;
const gui = createGUI(() => instance.exports.memory, undefined, () => {
    let queued = 0, channels, rate;
    return {
        call(method, ...args) {
            if (method === 'start') {
                [rate, channels] = args;
                assert.equal(channels, 2);
                assert.ok(rate === 16000 || rate === 48000);
                return true;
            }
            if (method === 'pending') return queued;
            assert.equal(method, 'play');
            const samples = new Float32Array(args[0].buffer);
            assert.ok(samples.length > 0 && samples.every(Number.isFinite));
            if (rate === 16000) {
                assert.deepEqual([...samples], [-1, 0.5, 0.25, 1]);
                ++clips;
            } else decoded += samples.length;
            queued += samples.length / channels;
            return true;
        },
        close() { ++stopped; }
    };
});
const wasi = new WASI({version:'preview1', args, preopens, returnOnExit:true});
instance = new WebAssembly.Instance(new WebAssembly.Module(readFileSync(process.argv[2])),
    {...wasi.getImportObject(), commander_gui:gui});
assert.equal(wasi.start(instance), 0);
assert.equal(clips, 1);
assert.equal(stopped, process.argv[3] ? 3 : 1);
if (process.argv[3]) assert.ok(decoded > 0);
console.log('WASI PCM clip, gain, queue and stop passed' + (decoded ? ', including MP3 decode, pause, seek and resume' : ''));
