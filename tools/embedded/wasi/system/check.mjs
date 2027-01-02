import assert from 'node:assert/strict';
import {system,openMedia} from './index.mjs';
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
  checkPlayback(wav);
  const scaled=api.scalePCM([0,2000,-2000],0.5);
  assert(Math.abs(scaled[1]-1000)<=1&&Math.abs(scaled[2]+1000)<=1);
  assert.equal(api.jit(['*',-2147483648,-2147483648]),'4611686018427387904');
  assert.equal(api.jit(['+',-2,44]),'42');
  assert.equal(api.jit(['-',19,32]),'-13');
  return ['libapr-1.a','libaprutil-1.a','liblmx_extras_tinyfiledialogs.a',
          'liblmx_klib_posix.a','libSDL3.a','liblmx_cute_sound.a','liblmx_sljit.a'];
}

function checkPlayback(wav) {
  const e=openMedia();
  assert.equal(e.SDL_Init(0),1);
  assert.equal(e.SDL_Init(0x10),1); // SDL_INIT_AUDIO
  assert.equal(e.cs_init(48000,0),0);
  const pcm=e.malloc(2048), source=e.malloc(wav.length);
  assert(pcm && source);
  wav.writeUInt32LE(48000,24);
  wav.writeUInt32LE(96000,28);
  for(let i=0;i<1024;i++) wav.writeInt16LE(i%2?-1234:4321,44+2*i);
  new Uint8Array(e.memory.buffer,source,wav.length).set(wav);
  const sound=e.cs_read_mem_wav(source,wav.length,0);
  assert(sound);
  e.cs_music_play(sound,0);
  assert.equal(e.lmx_sdl_render_pcm(pcm,1),-1);
  assert.equal(e.lmx_sdl_render_pcm(pcm,2048),2048);
  // Default centered mono playback mixes into both stereo channels.
  const frames=new Int16Array(e.memory.buffer,pcm,1024);
  for(let i=0;i<512;i++){
    assert.equal(frames[2*i],frames[2*i+1]);
    assert(Math.abs(frames[2*i]-(i%2?-308:1080))<=1);
  }
  e.cs_music_stop(0);
  e.cs_free_audio_source(sound);
  e.cs_shutdown();
  e.SDL_Quit();
  assert.equal(e.lmx_sdl_render_pcm(pcm,2048),-1);
  e.free(source);
  e.free(pcm);
}
