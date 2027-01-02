import {parentPort, workerData} from 'node:worker_threads';

// The parent launches the entire group before giving any lane its first job.
const {module, memory, count, rank, workers} = workerData;
const guest = await WebAssembly.instantiate(module, {env: {memory}});
parentPort.once('message', () => {
  parentPort.postMessage(guest.exports.run(count, rank, workers));
});
parentPort.postMessage('ready');
