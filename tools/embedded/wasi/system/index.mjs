import {readFileSync} from 'node:fs';
import {WASI} from 'node:wasi';
import {square,squares,batchCost} from '../threads/index.mjs';

function reactor(file) {
  const wasi=new WASI({version:'preview1',args:[],env:{},preopens:{},returnOnExit:true});
  const mod=new WebAssembly.Module(readFileSync(new URL(file,import.meta.url)));
  const instance=new WebAssembly.Instance(mod,wasi.getImportObject());
  wasi.initialize(instance);
  return instance.exports;
}

function temporary(e,size,run) {
  const ptr=e.malloc(size)>>>0;
  if(!ptr) throw Error('WASM allocation failed');
  try {return run(ptr);}
  finally {e.free(ptr);}
}
const bytes=(e,p,n)=>new Uint8Array(e.memory.buffer,p,n);
function withText(e,s,run) {
  if(typeof s!=='string'||s.includes('\0')||Buffer.byteLength(s)>1048576)throw TypeError('Invalid text');
  const b=Buffer.from(s+'\0');
  return temporary(e,b.length,p=>{bytes(e,p,b.length).set(b);return run(p,b.length-1);});
}
function readString(e,p) {
  if(!p)throw Error('Invalid text result');
  const b=Buffer.from(e.memory.buffer),end=b.indexOf(0,p);
  if(end<0)throw Error('Unterminated string');
  return b.toString('utf8',p,end);
}
function int(x) {
  if(!Number.isInteger(x)||x!==(x|0)) throw RangeError('Expected int32');
  return x;
}

// Translate the one arithmetic instruction emitted by the SLJIT RV32
// backend to its exact widening equivalent for the original int32 inputs.
// No guest-provided machine code or native executable pages are involved.
function arithmetic(compiler) {
  const cache=new Map();
  return ([symbol,x,y])=>{
    const op=['+','-','*'].indexOf(symbol);
    if(op<0) throw Error('Expected +, - or *');
    if(!cache.has(op)){
      const instruction=temporary(compiler,128,p=>{
        const n=compiler.emit(op,p);
        if(n<4||n>128)throw Error('SLJIT code generation failed');
        return new DataView(compiler.memory.buffer).getUint32(p,true);
      });
      const wasm=new Map([[0x00b50533,0x7c],[0x40b50533,0x7d],[0x02b50533,0x7e]]).get(instruction);
      if(!wasm)throw Error('Unexpected RV32 operation');
      // (func (export "f") (param i64 i64) (result i64) local.get 0 local.get 1 op)
      const code=Uint8Array.of(0,97,115,109,1,0,0,0,1,7,1,96,2,126,126,1,126,
        3,2,1,0,7,5,1,1,102,0,0,10,9,1,7,0,32,0,32,1,wasm,11);
      cache.set(op,new WebAssembly.Instance(new WebAssembly.Module(code)).exports.f);
    }
    return cache.get(op)(BigInt(int(x)),BigInt(int(y))).toString();
  };
}

export function openMedia() {
  return reactor('./media.wasm');
}

export function system(libs) {
  const text=reactor('./text.wasm'),media=openMedia(),e=libs.exports;
  return {
    time:()=>text.apr_time_now(),
    basename:s=>withText(e,s,p=>readString(e,e.gb_path_base_name(p))),
    nextChar:s=>withText(e,s,p=>e.ic_next_char(p,0)),
    encodeURL:s=>withText(e,s,p=>{
      const q=e.curl_easy_escape(0,p,0);
      try {return readString(e,q);} finally {e.curl_free(q);}
    }),
    bsonJSON:s=>withText(e,s,p=>{
      const doc=e.bson_new_from_json(p,-1,0);
      if(!doc)throw Error('Invalid BSON input');
      try {
        const q=e.bson_as_relaxed_extended_json(doc,0);
        try {return readString(e,q);} finally {e.bson_free(q);}
      } finally {e.bson_destroy(doc);}
    }),
    atomicAdd:([a,b])=>{
      const v=new Int32Array(new SharedArrayBuffer(4));
      Atomics.store(v,0,int(a)); Atomics.add(v,0,int(b));
      return Atomics.load(v,0);
    },
    base64:s=>withText(text,s,(p,n)=>{
      const cap=text.apr_base64_encode_len(n);
      return temporary(text,cap,q=>{
        const len=text.apr_base64_encode_binary(q,p,n);
        return Buffer.from(bytes(text,q,len-1)).toString('ascii');
      });
    }),
    validName:s=>withText(text,s,p=>!!text.valid_name(p)),
    color:s=>withText(text,s,p=>text.color(p)),
    likelihood:(bits,p)=> {
      if(!Array.isArray(bits)||bits.length<1||bits.length>65536||Array.from(bits).some(x=>x!==0&&x!==1)
         ||!(p>0&&p<1))throw RangeError('Invalid HMM data');
      return temporary(text,bits.length,q=>{
        bytes(text,q,bits.length).set(bits);
        return text.likelihood(q,bits.length,p);
      });
    },
    split:s=>withText(e,s,p=>temporary(e,8,q=>{
      bytes(e,q,8).fill(0);
      const n=e.ksplit_core(p,44,q,q+4);
      const arr=new DataView(e.memory.buffer).getUint32(q+4,true);
      if(!arr)return [];
      try {
        const data=new Uint8Array(e.memory.buffer);
        return Array.from(new Uint32Array(e.memory.buffer,arr,n),offset=>{
          const start=p+offset;
          return Buffer.from(data.subarray(start,data.indexOf(0,start))).toString('utf8');
        });
      } finally {e.free(arr);}
    })),
    surface:color=>{
      if(int(color)<0||color>0xffffff)throw RangeError('Invalid RGB');
      const n=media.surface(color);
      if(n<0)throw Error('SDL surface failed');
      return n;
    },
    wavInfo:input=>{
      if(!(input instanceof Uint8Array)||input.length<44||input.length>16777216)throw RangeError('Invalid WAV size');
      return temporary(media,input.length,p=>{
        bytes(media,p,input.length).set(input);
        const sound=media.cs_read_mem_wav(p,input.length,0);
        if(!sound)throw Error('Cannot decode WAV');
        try {
          return {rate:media.cs_get_sample_rate(sound),channels:media.cs_get_channel_count(sound),
                  samples:media.cs_get_sample_count(sound)};
        } finally {media.cs_free_audio_source(sound);}
      });
    },
    scalePCM:(samples,gain)=>{
      if(!Array.isArray(samples)||samples.length>65536||!Number.isFinite(gain)||gain<0||gain>1||
         Array.from(samples).some(x=>x!==(x<<16>>16)))throw RangeError('Expected int16 samples and gain from 0 to 1');
      if(!samples.length)return [];
      return temporary(e,2*samples.length,p=>{
        new Int16Array(e.memory.buffer,p,samples.length).set(samples);
        e.ma_apply_volume_factor_pcm_frames_s16(p,BigInt(samples.length),1,gain);
        return Array.from(new Int16Array(e.memory.buffer,p,samples.length));
      });
    },
    jit:arithmetic(reactor('./jit.wasm')),
    square,squares,batchCost
  };
}
