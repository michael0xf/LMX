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
const worker = new Worker(new URL('device.mjs', import.meta.url), {workerData: {roots: [left, right], count}});
function send(command) {
    worker.postMessage(command);
    Atomics.add(count, 0, 1);
    Atomics.notify(count, 0);
}

function terminal() {
    const input = process.stdin, output = process.stdout;
    const keys = {up: 1, down: 2, pageup: 3, pagedown: 4, home: 5, end: 6, tab: 9,
        return: 10, enter: 10, backspace: 11, r: 12, left: 13, right: 14, f2: 17,
        q: 18, f10: 18, escape: 'esc', f3: 19, f5: 20, y: 'yes'};
    const blue = '\x1b[0;37;44m', title = '\x1b[0;30;47m', focus = '\x1b[0;30;46m';
    const fit = (text, size) => Array.from(text).slice(0, size).join('').padEnd(size);
    const resize = () => send({key: 0, height: Math.max(1, output.rows - 3)});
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
    worker.on('message', ({active, panels, rows, note, view}) => {
        const col = Math.max(1, Math.floor(output.columns / 4)), width = col * 4;
        const lines = [];
        if (view) {
            lines.push(title + fit(view.title, width));
            for (let n = 0; n < rows; n++) lines.push(blue + fit(view.lines[n] || '', width));
            lines.push(title + fit('Line ' + (view.top + 1), width), focus + fit('Esc Close', width));
        } else {
            lines.push(panels.map((p, side) =>
                (active === side ? focus : title) + fit(' ' + p.dir, col * 2)).join(''));
            for (let n = 0; n < rows; n++) {
                let line = '';
                for (const [side, p] of panels.entries()) {
                    for (const i of [n, n + rows]) {
                        const selected = active === side && p.focus === p.top + i;
                        line += (selected ? focus : blue) + fit((i === n ? '│' : '┊') + (p.visible[i] || ''), col);
                    }
                }
                lines.push(line);
            }
            lines.push(title + fit(note || panels.map(p =>
                ' ' + (p.focus + 1) + '/' + p.count + ' ' + (p.visible[p.focus - p.top] || '')).join('    '), width));
            lines.push(focus + fit(' Tab Panel  Enter Open  F2 Root  F3 View  F5 Copy  R Refresh  Esc Quit', width));
        }
        output.write('\x1b[H' + lines.slice(0, output.rows).map(line => line + '\x1b[0m\x1b[K').join('\r\n'));
    });
    return () => {
        input.pause();
        input.setRawMode(oldRaw);
        output.off('resize', resize);
        output.write('\x1b[0m\x1b[?7h\x1b[?25h\x1b[?1049l');
    };
}

function window() {
    const file = fileURLToPath(new URL('window.py', import.meta.url));
    const child = spawn(process.env.PYTHON || 'python3', ['-u', file], {stdio: ['pipe', 'pipe', 'inherit']});
    child.on('error', error => { console.error(error.message); process.exitCode = 1; });
    child.on('close', code => {
        if (code !== 0) process.exitCode = 1;
        send({key: 18});
    });
    child.stdin.on('error', error => { if (error.code !== 'EPIPE') throw error; });
    createInterface({input: child.stdout}).on('line', line => send(JSON.parse(line)));
    worker.on('message', frame => {
        if (child.stdin.writable) child.stdin.write(JSON.stringify(frame) + '\n');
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
