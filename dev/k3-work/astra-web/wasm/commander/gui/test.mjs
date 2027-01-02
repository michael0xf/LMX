import {readFileSync} from 'node:fs';
import {WASI} from 'node:wasi';
import {strict as assert} from 'node:assert';
import {createGUI} from './index.mjs';

const events = [[1, 0x3b, 47, 0x6d6], [2, 0x3b, 47, 0x6d6], [1, 0xffc0, 69, 0xffc0],
                [4, 31, 42, 1], [5, 31, 42, 1], [6, 31, 42, -1], [7, 800, 600], [12]];
let instance, frames = 0, closed = false;
const gui = createGUI(() => instance.exports.memory, () => ({
    call(method, ...args) {
        switch (method) {
        case 'screen': return {width: 1200, height: 900, scale: 1};
        case 'open': assert.deepEqual(args, ['LMX Commander', 720, 480]); break;
        case 'present':
            assert.deepEqual(args.slice(1), [720, 480]);
            assert.equal(args[0].length, 720 * 480 * 4);
            assert.deepEqual(Array.from(args[0].slice(0, 3)), [30, 20, 10]);
            ++frames;
            break;
        case 'copy': assert.equal(Buffer.from(args[1]).toString(), 'Копия'); break;
        case 'paste': return 'Вставка';
        case 'cursor': case 'capture': break;
        default: throw Error(method);
        }
        return true;
    },
    poll() { return events.shift(); },
    close() { closed = true; }
}));
const wasi = new WASI({version:'preview1', returnOnExit: true});
instance = new WebAssembly.Instance(new WebAssembly.Module(readFileSync(process.argv[2])),
    {...wasi.getImportObject(), commander_gui: gui});
assert.equal(wasi.start(instance), 0);
assert.ok(closed && frames > 0 && !events.length);
console.log('WASI SDL window, pixels, UTF-8, clipboard, F3, pointer, wheel, resize and close passed');
