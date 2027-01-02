// HTTP and TLS are granted by the embedding application, never by the guest.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {isIP} from 'node:net';
import http from 'node:http';
import https from 'node:https';

export const sha256=value=>createHash('sha256').update(value).digest('hex');
export function parseIP(value) {
  if(!isIP(value)) throw TypeError('Invalid IP address');
  return value;
}
export function endpoint(value) {
  const match=/^(?:\[([^\]]+)\]|([^:]+)):(\d+)$/.exec(value);
  if(!match||+match[3]>65535) throw TypeError('Invalid endpoint');
  return {ip:parseIP(match[1]||match[2]), port:+match[3]};
}

export async function get(url, caFile) {
  const target=new URL(url);
  const client=target.protocol==='https:'?https:target.protocol==='http:'?http:null;
  if(!client||target.username||target.password)throw TypeError('Expected HTTP(S) URL without credentials');
  const ca=caFile?readFileSync(caFile):undefined;
  return new Promise((resolve,reject)=>{
    const request=client.get(target,{ca,rejectUnauthorized:true,signal:AbortSignal.timeout(10000)},res=>{
      const chunks=[];
      let size=0;
      res.on('error',reject);
      if(res.statusCode<200||res.statusCode>=300) {
        res.destroy(Error('HTTP status '+res.statusCode));
        return;
      }
      res.on('data',chunk=>{
        if((size+=chunk.length)>1048576) res.destroy(Error('Response exceeds 1 MiB'));
        else chunks.push(chunk);
      });
      res.on('end',()=>resolve(Buffer.concat(chunks)));
    });
    request.on('error',reject);
  });
}
