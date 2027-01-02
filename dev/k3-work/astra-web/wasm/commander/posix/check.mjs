import {WASI} from 'node:wasi';
import {readFileSync} from 'node:fs';
import {posix} from './index.mjs';

const wasi=new WASI({version:'preview1',args:['check',process.cwd()],env:process.env,preopens:{'/':'/'}});
const host=posix(()=>instance.exports.memory,wasi.wasiImport,null,process.argv[1]);
host.lmx_tty=host.terminal;
const {instance}=await WebAssembly.instantiate(readFileSync(process.argv[2]),host);
try {process.exitCode=wasi.start(instance);} finally {host.close();}
