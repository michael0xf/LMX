import {keys} from './screen.mjs';
import {Worker} from 'node:worker_threads';
import {createInterface, emitKeypressEvents} from 'node:readline';
import {spawn} from 'node:child_process';
import {fileURLToPath} from 'node:url';

const args = process.argv.slice(2);
const gui = args[0] === '--gui';
if (gui) args.shift();
const [left = '.', right = left] = args;
if (args.length > 2 || (!gui && (!process.stdin.isTTY || !process.stdout.isTTY))) {
    console.error('Usage: node commander.mjs [--gui] [left [right]] (terminal mode requires a TTY)');
    process.exit(2);
}
const count = new Int32Array(new SharedArrayBuffer(4));
const useX11 = gui && process.platform === 'linux' && process.env.DISPLAY && process.env.LMX_WASI_WINDOW !== 'tk';
const native = useX11 && await (await import('./x11.mjs')).open(send);
const worker = new Worker(new URL('device.mjs', import.meta.url), {workerData: {roots: [left, right], count, mode: gui ? 'gui' : 'tty'}});
function send(command) {
    worker.postMessage(command);
    Atomics.add(count, 0, 1);
    Atomics.notify(count, 0);
}

function terminal() {
    const input = process.stdin, output = process.stdout;
    const resize = () => send({key: 0, width: output.columns, height: output.rows});
    const oldRaw = input.isRaw;
    input.setRawMode(true);
    emitKeypressEvents(input);
    input.on('keypress', (_, key) => {
        const code = key.ctrl && key.name === 'c' ? 18 : keys[key.name];
        if (code !== undefined) send({key: code});
    });
    input.resume();
    output.on('resize', resize);
    output.write('\x1b[?1049h\x1b[?25l\x1b[?7l');
    resize();
    worker.on('message', ({ansi}) => output.write(ansi));
    return () => {
        input.pause();
        input.setRawMode(oldRaw);
        output.off('resize', resize);
        output.write('\x1b[0m\x1b[?7h\x1b[?25h\x1b[?1049l');
    };
}

function window() {
    if (native) {
        worker.on('message', native.draw);
        native.start();
        return native.close;
    }
    const file = fileURLToPath(new URL('window.py', import.meta.url));
    const child = spawn(process.env.PYTHON || 'python3', ['-u', file], {stdio: ['pipe', 'pipe', 'inherit']});
    child.on('error', error => { console.error(error.message); process.exitCode = 1; });
    child.on('close', code => {
        if (code !== 0) process.exitCode = 1;
        send({key: 18});
    });
    child.stdin.on('error', error => { if (error.code !== 'EPIPE') throw error; });
    createInterface({input: child.stdout}).on('line', line => {
        const event = JSON.parse(line);
        if (event.name === undefined) return send(event);
        const key = keys[{prior: 'pageup', next: 'pagedown'}[event.name] || event.name];
        if (key !== undefined) send({key});
    });
    worker.on('message', frame => {
        if (child.stdin.writable) {
            frame.pixels = Buffer.from(frame.pixels.buffer).toString('base64');
            child.stdin.write(JSON.stringify(frame) + '\n');
        }
    });
    return () => child.stdin.end();
}

const close = gui ? window() : terminal();
worker.once('error', error => { process.exitCode = 1; console.error(error.message); });
worker.once('exit', code => {
    close();
    if (code) process.exitCode = code;
});
for (const signal of ['SIGINT', 'SIGHUP', 'SIGTERM']) process.on(signal, () => send({key: 18}));
