import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {once} from 'node:events';
import {mkdtempSync,readFileSync,rmSync} from 'node:fs';
import http from 'node:http';
import https from 'node:https';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';
import {get,transferModule} from './index.mjs';

async function test(fetchBytes,options) {
  const body=Buffer.concat([Buffer.from('LMX Ядро\0'),Buffer.alloc(87041,123)]);
  const handler=(req,res)=>{
    if(req.url==='/incomplete')res.writeHead(200,{'Content-Length':body.length+1,Connection:'close'});
    else if(req.url!=='/sample?x=1')res.writeHead(404);
    res.end(body);
  };
  const server=options?https.createServer(options,handler):http.createServer(handler);
  server.listen(0,'127.0.0.1');
  await once(server,'listening');
  try {
    const url=(options?'https':'http')+'://127.0.0.1:'+server.address().port+'/sample?x=1';
    for (const klib of [false,true]) {
      const request={klib,ca:options?.cert};
      assert.deepEqual(await fetchBytes(url,request),body);
      if(options)await assert.rejects(fetchBytes(url,{klib}),/request failed/);
      else {
        await assert.rejects(fetchBytes(url,{...request,maxBytes:3}),/too large|request failed/);
        await assert.rejects(fetchBytes(new URL('/incomplete',url),request),/request failed/);
      }
    }
  } finally {
    server.closeAllConnections();
    server.close();
  }
}

export async function checkTransfer(fetchBytes=get){
  await assert.rejects(fetchBytes('file:///sample'),/HTTP/);
  await test(fetchBytes);
  if(process.env.LMX_WASI_TEST_TLS==='1'){
    const temp=mkdtempSync(join(tmpdir(),'lmx-wasi-curl-'));
    try{
      const key=join(temp,'key.pem'),cert=join(temp,'cert.pem');
      execFileSync('openssl',['req','-x509','-newkey','ec','-pkeyopt','ec_paramgen_curve:P-256',
        '-nodes','-days','1','-keyout',key,'-out',cert,'-subj','/CN=127.0.0.1',
        '-addext','subjectAltName=IP:127.0.0.1','-addext','extendedKeyUsage=serverAuth'],{stdio:'pipe'});
      await test(fetchBytes,{key:readFileSync(key),cert:readFileSync(cert)});
      console.log('WASI curl and kurl HTTPS: accepted explicit CA and rejected untrusted certificate');
    } finally { rmSync(temp,{recursive:true,force:true}); }
  }
  return ['libcurl.a','liblmx_klib.a'];
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
  const module=process.argv[2]?new WebAssembly.Module(readFileSync(process.argv[2])):transferModule();
  console.log('WASI HTTP checks passed',await checkTransfer((url,opts)=>get(url,{...opts,module})));
}
