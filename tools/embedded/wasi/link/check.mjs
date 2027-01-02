import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {System} from '../../../../wasi.mjs';
import {openFull} from '../../full.mjs';

const dir=fileURLToPath(new URL('.',import.meta.url));
const read=name=>readFileSync(new URL(name,import.meta.url));
const names=['LZ4_versionNumber','ZSTD_versionNumber','mz_zip_validate_file_archive','sqlite3_libversion_number'];
export async function checkL2() {
  for (const mode of ['static','dynamic']){
    const code=await WebAssembly.compile(read(mode+'.wasm'));
    const system=new System({args:['/lmx'],files:{'/lmx.lmx':read('lmx.lmx'),
       '/sample.zip':read('sample.zip'),'/invalid.zip':read('invalid.zip')},
       out:bytes=>process.stderr.write(bytes)});
    const imports={...system.imports};
    const expected=mode==='dynamic'?names:[];
    const actual=WebAssembly.Module.imports(code).filter(x=>x.module!=='wasi_snapshot_preview1');
    assert.deepEqual(actual.map(x=>x.name).sort(),expected);
    const seen=new Set();
    if(mode==='dynamic'){
      const full=await openFull({preopens:{'/fixtures':dir}});
      imports.lmx_full={};
      for(const [i,name] of names.entries()) {
        const archive=['liblmx_sys_lz4.a','liblmx_arc_zstd.a','liblmx_sys_miniz.a','liblmx_sqlite3.a'][i];
        const {exports:e}=await full.resolve(archive,name);
        assert.equal(typeof e[name],'function');
        imports.lmx_full[name]=(...args)=>{
          seen.add(name);
          if(name!=='mz_zip_validate_file_archive')return e[name](...args);
          const [ptr,flags,error]=args;
          const bytes=Buffer.from(instance.exports.memory.buffer);
          const path=bytes.toString('utf8',ptr,bytes.indexOf(0,ptr));
          assert(['sample.zip','invalid.zip'].includes(path));
          const value=Buffer.from('/fixtures/'+path+'\0');
          const p=e.malloc(value.length), q=error?e.malloc(4):0;
          try {
            Buffer.from(e.memory.buffer).set(value,p);
            const ok=e[name](p,flags,q);
            if(q)bytes.writeInt32LE(Buffer.from(e.memory.buffer).readInt32LE(q),error);
            return ok;
          }finally{e.free(p);if(q)e.free(q);}
        };
      }
    }
    const instance=await WebAssembly.instantiate(code,imports);
    assert.equal(system.start(instance),0,mode+' L2 client');
    assert.deepEqual([...seen].sort(),expected);
    console.log('PASS: '+mode+' L2 client, SQLite, LZ4, Zstd, miniz valid/invalid, cglm');
  }
}
