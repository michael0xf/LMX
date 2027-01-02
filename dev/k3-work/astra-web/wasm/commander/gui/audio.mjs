// One Node worker per active PCM stream. Feed complete float32 little-endian
// frames into a real host player. Commands and their argument lists are fixed,
// and the player sees only PCM on stdin, never a filename or a shell string.
import {spawn} from 'node:child_process';
import {setTimeout as delay} from 'node:timers/promises';
import {performance} from 'node:perf_hooks';

export function connect() {
    let child, exit, rate, frameBytes, capacity, until = 0;
    function pending() {
        if (!child || !child.stdin.writable || child.exitCode !== null || child.signalCode) return -1;
        // The OS pipe only reports bytes awaiting a write. Account for the
        // nominal playback time too, so a fast pipe cannot eat the whole file.
        return Math.max(0, Math.ceil((until - performance.now()) * rate / 1000));
    }
    async function start(hz, channels, limit) {
        rate = hz;
        frameBytes = channels * 4;
        capacity = limit;
        const options = {
            paplay: ['--raw', '--format=float32le', '--rate=' + rate, '--channels=' + channels, '--latency-msec=30'],
            aplay: ['-q', '-t', 'raw', '-f', 'FLOAT_LE', '-c', String(channels), '-r', String(rate)],
            ffplay: ['-nostats', '-hide_banner', '-loglevel', 'error', '-nodisp', '-autoexit',
                '-probesize', '32', '-analyzeduration', '1', '-f', 'f32le', '-ar', String(rate), '-ch_layout', channels === 1 ? 'mono' : 'stereo', '-i', 'pipe:0']
        };
        const selected = process.env.LMX_WASI_AUDIO;
        const names = selected ? [selected] : Object.keys(options);
        for (const name of names) {
            if (!Object.hasOwn(options, name)) throw Error('Choose LMX_WASI_AUDIO=paplay, aplay or ffplay');
            const player = spawn(name, options[name], {stdio: ['pipe', 'ignore', 'pipe'], windowsHide: true});
            let failed = false;
            const report = () => { failed = true; };
            player.stdin.on('error', report);
            player.stderr.on('data', data => {
                // Some ffplay versions exit with status 0 even when the device is missing.
                if (/failed to open|audio open failed|no such audio device/i.test(data.toString())) report();
            });
            exit = new Promise(resolve => {
                player.once('error', () => { report(); resolve(); });
                player.once('exit', () => { report(); resolve(); });
            });
            // ffplay waits for its first PCM packet before opening a device.
            // Prime the pipeline with silent frames and reject failed opens.
            if (name === 'ffplay') player.stdin.write(Buffer.alloc(4096 * frameBytes));
            await Promise.race([delay(name === 'ffplay' ? 350 : 100), exit]);
            if (!failed) {
                child = player;
                exit.then(() => { if (child === player) child = null; });
                return true;
            }
            player.kill();
        }
        return false;
    }
    function play(bytes) {
        const frames = bytes.length / frameBytes;
        const queued = pending();
        if (queued < 0 || !Number.isInteger(frames) || queued + frames > capacity) return false;
        const player = child;
        return new Promise(resolve => {
            player.stdin.write(bytes, error => {
                if (error || player !== child) { resolve(false); return; }
                until = Math.max(until, performance.now()) + 1000 * frames / rate;
                resolve(true);
            });
        });
    }
    async function close() {
        if (!child) return;
        const player = child;
        if (pending() === 0) {
            player.stdin.end();
            await Promise.race([exit, delay(1500)]);
        }
        if (child === player) player.kill();
        child = null;
    }
    return {start, pending, play, close};
}
