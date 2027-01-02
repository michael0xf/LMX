import {workerData} from 'node:worker_threads';
const {port, signal} = workerData;
function post(item) {
    port.postMessage(item);
    Atomics.add(signal, 0, 1);
    Atomics.notify(signal, 0);
}
const fail = e => post({error: String(e.message || e)});
process.on('uncaughtException', fail);
process.on('unhandledRejection', fail);
let driver;
port.on('message', async ({method, args}) => {
    try {
        if (!driver && method !== 'close' && workerData.sound) {
            driver = (await import('./audio.mjs')).connect();
        } else if (!driver && method !== 'close') {
            const choice = process.env.LMX_WASI_WINDOW || (process.env.DISPLAY ? 'x11' : 'tk');
            if (!['x11', 'tk'].includes(choice)) throw Error('Choose LMX_WASI_WINDOW=x11 or tk');
            const module = await import(choice === 'x11' ? './x11.mjs' : './tk.mjs');
            driver = await module.connect(event => post({event}));
        }
        const result = await driver?.[method](...args);
        post({result});
    } catch (error) { fail(error); }
});
