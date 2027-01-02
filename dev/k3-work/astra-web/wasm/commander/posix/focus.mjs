// EWMH activation of an existing window. As in the native XCB backend,
// verify the process start time again before sending _NET_ACTIVE_WINDOW.
import {readFileSync} from 'node:fs';
import x11 from '../../host/x11/lib/index.js';

const [pid,start]=process.argv.slice(2);
if (!/^[1-9][0-9]*$/.test(pid) || !/^\d+$/.test(start)) process.exit(1);
const display=await new Promise((resolve,reject)=>
    x11.createClient((error,d)=>error?reject(error):resolve(d)));
const client=display.client;
const request=(op,...args)=>new Promise((resolve,reject)=>
    client[op](...args,(error,r)=>error?reject(error):resolve(r)));
process.exitCode=1;
try {
    const [list,owner,activate]=await Promise.all(
        ['_NET_CLIENT_LIST','_NET_WM_PID','_NET_ACTIVE_WINDOW'].map(k=>request('InternAtom',false,k)));
    const root=display.screen[0].root;
    const windows=await request('GetProperty',false,root,list,33,0,65536);
    for(let i=0;i+4<=windows.data.length;i+=4) {
        const id=windows.data.readUInt32LE(i);
        const value=await request('GetProperty',false,id,owner,6,0,1).catch(()=>null);
        if(value?.data.length!==4 || value.data.readUInt32LE(0)!==Number(pid)) continue;
        const proc=readFileSync('/proc/'+pid+'/stat','utf8');
        if(proc.slice(proc.lastIndexOf(')')+2).split(' ')[19]!==start) {
            process.exitCode=2;
            break;
        }
        const event=Buffer.alloc(32);
        event[0]=33;event[1]=32;
        event.writeUInt32LE(id,4);
        event.writeUInt32LE(activate,8);
        event.writeUInt32LE(2,12);
        client.SendEvent(root,false,(1<<19)|(1<<20),event);
        await request('GetInputFocus');
        process.exitCode=0;
        break;
    }
} finally {client.terminate();}
