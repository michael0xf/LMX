import assert from 'node:assert/strict';
import {system} from './index.mjs';
export function checkSystem(libs) {
  const api=system(libs);
  assert(Math.abs(Number(api.time())/1000-Date.now())<5000);
  assert.equal(api.base64('Ядро'),Buffer.from('Ядро').toString('base64'));
  assert(api.validName('данные.txt'));
  assert(!api.validName('data/file'));
  assert.equal(api.color('#24bB3c'),0x24bb3c);
  assert.equal(api.color('#24bBxx'),-1);
  assert.deepEqual(api.split('one,два,three'),['one','два','three']);
  assert(Math.abs(api.likelihood([1,0,0],0.25)-Math.log(0.25*0.75*0.75))<1e-5);
  assert.equal(api.surface(0x54acf0),0x54acf0);
  const wav=Buffer.alloc(44+2048);
  wav.write('RIFF'); wav.writeUInt32LE(wav.length-8,4); wav.write('WAVEfmt ',8); wav.writeUInt32LE(16,16);
  wav.writeUInt16LE(1,20); wav.writeUInt16LE(1,22); wav.writeUInt32LE(16000,24); wav.writeUInt32LE(32000,28);
  wav.writeUInt16LE(2,32); wav.writeUInt16LE(16,34); wav.write('data',36); wav.writeUInt32LE(2048,40);
  assert.deepEqual(api.wavInfo(wav),{rate:16000,channels:1,samples:1024});
  const scaled=api.scalePCM([0,2000,-2000],0.5);
  assert(Math.abs(scaled[1]-1000)<=1&&Math.abs(scaled[2]+1000)<=1);
  assert.equal(api.jit(['*',-2147483648,-2147483648]),'4611686018427387904');
  assert.equal(api.jit(['+',-2,44]),'42');
  assert.equal(api.jit(['-',19,32]),'-13');
  return ['libapr-1.a','libaprutil-1.a','liblmx_extras_tinyfiledialogs.a','liblmx_klib.a',
          'liblmx_klib_posix.a','libSDL3.a','liblmx_cute_sound.a','liblmx_sljit.a'];
}
