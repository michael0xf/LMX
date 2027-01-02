// One resolver per application. Each reactor has its own address space.
import {WASI} from 'node:wasi';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';

const read=name=>readFile(new URL(name,import.meta.url));
async function verified(name,sha256) {
  const data=await read(name);
  if(createHash('sha256').update(data).digest('hex')!==sha256)
    throw Error('Full library checksum mismatch: '+name);
  return data;
}

export async function openFull({preopens={},imports={}}={}) {
  const links=JSON.parse(await read('link.json'));
  const providers=JSON.parse(await read('providers.json'));
  const names=Object.keys(links).sort();
  assert.deepEqual(names,providers.archives);
  const modules=new Map(), instances=new Map();
  function entry(name) {
    if(!Object.hasOwn(links,name))throw RangeError('Unknown archive: '+name);
    return links[name];
  }
  async function module(name) {
    const file=entry(name).module;
    if(!modules.has(file)) {
      modules.set(file,verified(file,providers.modules[file].sha256).then(bytes=>WebAssembly.compile(bytes)));
    }
    return modules.get(file);
  }
  async function load(name) {
    const mod=await module(name);
    const deps=WebAssembly.Module.imports(mod);
    if(deps.some(item=>item.module==='env'&&item.kind==='memory')) {
      const memory=new WebAssembly.Memory({initial:128,maximum:1024,shared:true});
      const wasi=new WASI({version:'preview1',env:{},preopens,returnOnExit:true});
      const instance=await WebAssembly.instantiate(mod,{...wasi.getImportObject(),env:{memory}});
      wasi.initialize(instance);
      return {exports:instance.exports,memory};
    }
    const wasi=new WASI({version:'preview1',env:{},preopens,returnOnExit:true});
    const bindings=wasi.getImportObject();
    for(const {module,name:fn} of deps) {
      if(module==='wasi_snapshot_preview1')continue;
      if(typeof imports[module]?.[fn]!=='function')
        throw Error('Provide '+module+'.'+fn+' or use the '+entry(name).module.split('/')[0]+' driver');
      bindings[module]=imports[module];
    }
    const instance=await WebAssembly.instantiate(mod,bindings);
    wasi.initialize(instance);
    return {exports:instance.exports,memory:instance.exports.memory};
  }
  function open(name) {
    const file=entry(name).module;
    if(!instances.has(file))instances.set(file,load(name));
    return instances.get(file);
  }
  async function resolve(name,symbol) {
    if(!entry(name).exports.includes(symbol))throw RangeError(name+' has no export '+symbol);
    const api=await open(name);
    const fn=api.exports[symbol];
    if(typeof fn!=='function')throw TypeError('Unresolved '+symbol);
    return {...api,fn};
  }
  // A C call that blocks on the network or a collective needs the host
  // driver in a different thread. Keep the same verified module cache.
  async function get(url,options={}) {
    const {get}=await import('./transfer/index.mjs');
    const code=await module(options.klib?'liblmx_klib.a':'libcurl.a');
    return get(url,{...options,module:code});
  }
  async function pnetcdf(values) {
    const {vector}=await import('./mpi/index.mjs');
    return vector('pnetcdf',values,await module('libpnetcdf.a'));
  }
  return Object.freeze({names:Object.freeze(names),module,open,resolve,get,pnetcdf,
    symbols:name=>[...entry(name).exports]});
}

export async function checkLinks() {
  const full=await openFull();
  const links=JSON.parse(await read('link.json'));
  const providers=JSON.parse(await read('providers.json'));
  assert.equal(full.names.length,198);
  const tables=new Map();
  for(const name of full.names) {
    const info=links[name];
    const archive=await verified(name,info.sha256);
    assert.equal(archive.toString('ascii',0,8),'!<arch>\n');
    const mod=await full.module(name);
    if(!tables.has(mod)) {
      const driver=WebAssembly.Module.imports(mod).some(x=>['lmx_transfer','lmx_mpi'].includes(x.module));
      const functions=driver ? WebAssembly.Module.exports(mod).filter(x=>x.kind==='function').map(x=>x.name)
        : Object.entries((await full.open(name)).exports).filter(([,f])=>typeof f==='function').map(([key])=>key);
      tables.set(mod,new Set(functions));
    }
    assert(providers.modules[info.module].archives.includes(name),name);
    assert(info.exports.length>0,name);
    for(const symbol of info.exports)assert(tables.get(mod).has(symbol),name+' '+symbol);
  }
  assert.deepEqual((await full.pnetcdf([6,7,42])).values,[6,7,42]);
  const sqlite=await full.resolve('liblmx_sqlite3.a','sqlite3_libversion_number');
  assert(sqlite.fn()>3000000);
  await assert.rejects(full.resolve('libssl.a','sqlite3_libversion_number'),RangeError);
  console.log('PASS: '+full.names.length+' archives and their function exports in '+tables.size+' WASM modules');
}
