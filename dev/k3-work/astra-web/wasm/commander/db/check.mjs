import {WASI} from 'node:wasi';
import {readFileSync} from 'node:fs';
import {databaseImports} from './index.mjs';

const [guest,abi,...args] = process.argv.slice(2);
const wasi = new WASI({version:'preview1', args:[guest,...args],returnOnExit:true});
let instance;
const db = databaseImports(()=>instance.exports.memory,abi);
try {
  const module = new WebAssembly.Module(readFileSync(guest));
  instance = new WebAssembly.Instance(module,{...wasi.getImportObject(),lmx_db:db});
  process.exitCode = wasi.start(instance);
} finally { db.close(); }
