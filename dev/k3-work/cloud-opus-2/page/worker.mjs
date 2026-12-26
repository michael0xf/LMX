// The thread of the page in which a program runs: it makes the runner ready once, then runs each program it is given. The page ends it when a program does not end.
import { Ready } from '../wasm/ready.mjs';
import { Exit } from '../wasm/wasi.mjs';
const MOST = 200000; // characters of output of one program
let ready;
onmessage = async ({ data }) => {
    if (data.module) {
        try { ready = await Ready.made(data.module, data.text, ['LMX_STACK=' + data.stack]); postMessage({ ready: 1 }); } catch (e) { postMessage({ failed: String(e && e.message || e) }); }
        return;
    }
    const words = { 1: new TextDecoder(), 2: new TextDecoder() }, began = performance.now();
    let said = 0, much = false, stopped, exit;
    const out = (bytes, to) => {
        const text = words[to].decode(bytes, { stream: true });
        postMessage({ out: text.slice(0, MOST - said), to });
        said += text.length;
        if (said >= MOST) { much = true; throw new Exit(0); }
    };
    try { exit = ready.run({ '/p/program.lm2': data.program }, out, new TextEncoder().encode(data.input || '')); } catch (e) { stopped = e instanceof RangeError ? 'stack' : String(e && e.message || e); }
    postMessage({ done: 1, exit, refused: ready.refused, much, stopped, ms: performance.now() - began });
};
