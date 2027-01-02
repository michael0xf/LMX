import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
import {openOpenSSL,sha256} from './index.mjs';

export function checkOpenSSL() {
  const instance = openOpenSSL(), e = instance.exports;
  assert.equal(sha256(Buffer.from('LMX'),instance).toString('hex'),
    'ae85cc0335d45b212522316ed6dceb238a2b27eb87a3c27e7379884661612507');
  assert.equal(e.OPENSSL_init_ssl(0n,0),1);
  assert.equal(e.lmx_openssl_handshake_test(),0);
  return ['libcrypto.a','libssl.a'];
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  console.log('WASI OpenSSL reactor checks passed',checkOpenSSL());
