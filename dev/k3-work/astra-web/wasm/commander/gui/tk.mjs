// Optional native Tk display for hosts without an X11 connection. Python
// owns the Tcl main loop, while the guest remains the only renderer.
import {spawn} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {createInterface} from 'node:readline';

export async function connect(send) {
    const command = process.env.LMX_PYTHON || (process.platform === 'win32' ? 'python' : 'python3');
    const child = spawn(command, ['-u', fileURLToPath(new URL('./window.py', import.meta.url))],
        {stdio: ['pipe', 'pipe', 'inherit'], env: {...process.env, PYTHONIOENCODING: 'utf-8'}});
    const replies = [];
    let closed = false, ended = false;
    const stop = e => {
        if (ended) return;
        ended = true;
        for (const request of replies.splice(0)) request.reject(e);
        if (!closed) send([12]);
    };
    child.on('error', stop);
    child.stdin.on('error', stop);
    child.on('exit', () => stop(Error('Tk window process exited. Check Python, Tk and the display.')));
    createInterface({input: child.stdout}).on('line', line => {
        const message = JSON.parse(line);
        if (message.event) { send(message.event); return; }
        const request = replies.shift();
        if (message.error) request.reject(Error(message.error));
        else request.resolve(message.result);
    });
    function call(method, ...args) {
        return new Promise((resolve, reject) => {
            if (ended) { reject(Error('No Tk display')); return; }
            replies.push({resolve, reject});
            child.stdin.write(JSON.stringify({method, args}) + '\n');
        });
    }
    return {
        screen: () => call('screen'),
        open: (...args) => call('open', ...args),
        resize: (...args) => call('resize', ...args),
        cursor: id => call('cursor', id),
        capture: on => call('capture', on),
        present: (pixels, w, h) => call('present', Buffer.from(pixels).toString('base64'), w, h),
        copy: (image, bytes) => call('copy', image, Buffer.from(bytes).toString('base64')),
        paste: () => call('paste'),
        async close() {
            closed = true;
            try { if (!ended) await call('close'); }
            finally { child.stdin.end(); }
        }
    };
}
