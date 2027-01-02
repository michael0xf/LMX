import {WASI} from 'node:wasi';
import {readFileSync} from 'node:fs';
import {dirname} from 'node:path';

const guest = process.argv[2];
const wasi = new WASI({version:'preview1',args:[guest],preopens:{'/':dirname(guest)},returnOnExit:true});
const module = new WebAssembly.Module(readFileSync(guest));
const instance = new WebAssembly.Instance(module,wasi.getImportObject());
process.exitCode = wasi.start(instance);
