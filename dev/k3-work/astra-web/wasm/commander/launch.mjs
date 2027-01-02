import {Worker, isMainThread, workerData} from 'node:worker_threads';
import {readFileSync} from 'node:fs';
import {join, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {WASI} from 'node:wasi';
import {openTerminal, terminalImports} from './tty/tty.mjs';
import {createNetwork} from './network/network.mjs';
import {databaseImports} from './db/index.mjs';
import {posix} from './posix/index.mjs';

const root=fileURLToPath(new URL('../',import.meta.url));
const launcher=join(root,'commander.mjs');
if(isMainThread) {
    const args=process.argv.slice(2);
    const gui=args[0]==='--gui';
    if(gui || args[0]==='--terminal')args.shift();
    const env={...process.env};
    if(args.length && !args[0].startsWith('-')) {
        if(args.length>2) throw Error('Expected [--gui | --terminal] [left [right]]');
        env.LMX_LEFT=resolve(args[0]);env.LMX_RIGHT=resolve(args[1]??args[0]);
        args.length=0;
    }
    const terminal=!gui && process.stdin.isTTY && process.stdout.isTTY ? openTerminal():null;
    try {
        const worker=new Worker(new URL(import.meta.url),{
            workerData:{args,gui,env,state:terminal?.state},
            resourceLimits:{stackSizeMb:16}
        });
        worker.once('error',err=>{terminal?.close();console.error(err);process.exitCode=1;});
        worker.once('exit',code=>{terminal?.close();process.exitCode ||= code;});
    } catch(e) {terminal?.close();throw e;}
} else {
    const {args,gui,env,state}=workerData;
    const role=gui?'window':'terminal';
    const file=join(root,role,'lmx.wasm');
    const wasi=new WASI({version:'preview1',args:[file,...args],env,preopens:{'/':'/'},returnOnExit:true});
    let instance;
    const memory=()=>instance.exports.memory;
    const host=posix(memory,wasi.wasiImport,null,launcher,file);
    const network=createNetwork(memory,{unix:host.unix,allowRemote:true});
    let device;
    const db=databaseImports(memory,join(root,'abi','full'),
        ()=>device?.lmx_tty?.pendingEscape?.()||window?.pendingEscape?.());
    const window=gui?(await import('./gui/index.mjs')).createGUI(memory):null;
    try {
        device=state ? terminalImports(state,memory,host.wasi_snapshot_preview1) : {
            wasi_snapshot_preview1:host.wasi_snapshot_preview1,
            lmx_tty:host.terminal
        };
        const imports={...device,lmx_posix:host.lmx_posix,lmx_net:network.lmx_net,
            lmx_transfer:network.lmx_transfer,lmx_db:db,commander_gui:window};
        const compiled=await WebAssembly.compile(readFileSync(file));
        instance=new WebAssembly.Instance(compiled,imports);
        process.exitCode=wasi.start(instance);
    } finally {
        window?.close(); db.close(); await network.close();host.close();
    }
}
