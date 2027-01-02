import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {once} from 'node:events';
import {mkdtempSync, readFileSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import https from 'node:https';
import tls from 'node:tls';
import {Duplex} from 'node:stream';
import {get,sha256} from './network.mjs';

// Exercise Node's libssl without a socket, an external openssl binary or
// persistent key material. The CI transport test completes a real handshake.
async function hello() {
  const wire=new Duplex({read(){},write(chunk,encoding,next){this.emit('packet',chunk);next();}});
  const sent=once(wire,'packet',{signal:AbortSignal.timeout(5000)});
  const socket=tls.connect({socket:wire,servername:'lmx.invalid',minVersion:'TLSv1.2'});
  socket.on('error',error=>wire.destroy(error));
  try {
    const [bytes]=await sent;
    assert.equal(bytes[0],22); // TLS handshake
    assert.equal(bytes[5],1);  // ClientHello
    assert(bytes.includes('lmx.invalid'));
  } finally {socket.destroy();wire.destroy();}
}

async function httpsTest() {
  const dir=mkdtempSync(join(tmpdir(),'lmx-https-'));
  const key=join(dir,'key.pem'),cert=join(dir,'cert.pem');
  let server;
  try {
    execFileSync('openssl',['req','-x509','-newkey','ec','-pkeyopt','ec_paramgen_curve:P-256',
      '-nodes','-days','1','-keyout',key,'-out',cert,'-subj','/CN=127.0.0.1',
      '-addext','subjectAltName=IP:127.0.0.1','-addext','extendedKeyUsage=serverAuth'],{stdio:'pipe'});
    server=https.createServer({key:readFileSync(key),cert:readFileSync(cert)},(_,r)=>r.end('LMX'));
    server.listen(0,'127.0.0.1');
    await once(server,'listening');
    const url='https://127.0.0.1:'+server.address().port+'/data';
    await assert.rejects(get(url),e=>e.code==='DEPTH_ZERO_SELF_SIGNED_CERT');
    assert.deepEqual(await get(url,cert),Buffer.from('LMX'));
    console.log('HTTPS: rejected untrusted certificate and accepted explicit CA');
  } finally {
    server?.close();
    rmSync(dir,{recursive:true,force:true});
  }
}

export async function checkNode(){
  assert(process.versions.openssl);
  assert.equal(sha256('LMX'),'ae85cc0335d45b212522316ed6dceb238a2b27eb87a3c27e7379884661612507');
  await hello();
  if(process.env.LMX_WASI_TEST_TLS==='1')await httpsTest();
  return ['libcrypto.a','libssl.a'];
}
