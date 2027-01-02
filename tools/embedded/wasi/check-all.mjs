// Run the checks from LMX, compare exact library identities and reject overlap.
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {mkdtempSync,rmSync,readFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {openLibraries} from './libraries.mjs';
import {services,runProgram} from './run.mjs';
import {checkCoverage} from './coverage.mjs';
import {checkPorts} from './ports/check.mjs';
import {checkExtra} from './extra/check.mjs';
import {checkWorkers} from './workers/check.mjs';
import {checkThreads} from './threads/check.mjs';
import {checkSystem} from './system/check.mjs';
import {checkEvents} from './event/check.mjs';
import {checkDB} from './db/check.mjs';
import {checkMPI} from './mpi/check.mjs';
import {checkScience} from './science/check.mjs';
import {checkLinks,openFull} from './full.mjs';
import {checkL2} from './check/l2/check.mjs';
import {checkOpenSSL} from './openssl/check.mjs';
import {checkTransfer} from './transfer/check.mjs';
import {checkNode} from './check-node.mjs';
import {checkClients} from './clients/check.mjs';
import {checkSFTP} from './sftp/check.mjs';

const bytes=name=>readFileSync(new URL(name,import.meta.url));
const catalog=JSON.parse(bytes('providers.json'));
for(const [name,entry] of Object.entries(catalog.modules)) {
  assert.equal(createHash('sha256').update(bytes(name)).digest('hex'),entry.sha256,name);
}
const dir=mkdtempSync(join(tmpdir(),'lmx-check-'));
const wasm=new Set(),node=new Set();
function add(items,set=wasm) {
  for(const name of items) {
    assert(!wasm.has(name)&&!node.has(name),'Duplicate check '+name);
    set.add(name);
  }
}
let last;
try {
  await checkLinks();
  await checkL2();
  await checkWorkers();
  const api=await services();
  for (const name of ['process','database','curlGet','playPCM','vector']) assert(!api.has(name));
  assert.deepEqual(api.get('sqlite')('SELECT 42 AS n').rows,[['42']]);
  assert.equal(api.get('normalCDF')('0'),0.5);
  assert.equal(api.get('encodeURL')('1 + Я'),'1%20%2B%20%D0%AF');
  assert.deepEqual(JSON.parse(api.get('bsonJSON')('{"value":42}')),{value:42});
  assert.deepEqual(api.get('endpoint')('[::1]:8080'),{ip:'::1',port:8080});
  assert.equal(api.get('atomicAdd')('[35,7]'),42);
  const limited=await services({science:true, audio:(samples,rate)=>{
    assert.equal(rate,16000);
    assert.deepEqual(samples,Int16Array.of(0,-1,1,0));
    return samples.length;
  }, processes:new Map([['nodeVersion',{file:process.execPath,args:['--version']}]])});
  assert.equal((await limited.get('process')('{"name":"nodeVersion"}')).stdout.trim(),process.version);
  await assert.rejects(limited.get('process')('{"name":"unregistered"}'), /not registered/);
  assert.equal(limited.get('playPCM')('[[0,-1,1,0],16000]'),4);
  assert.deepEqual(limited.get('vector')('["hdf5",[17,42]]').values,[17,42]);
  const expected=['wasm','host','science'];
  const sequence=[];
  api.set('check',async group=>{
    try {
      assert.equal(group,expected[sequence.length]);
      sequence.push(group);
      if(group==='wasm') {
        const libs=await openLibraries({preopens:{'/tests':dir}});
        add(await checkCoverage(libs,dir));
        add(await checkPorts(libs));
        add(await checkExtra(libs));
        add(await checkThreads());
        add(checkSystem(libs));
        add(await checkEvents());
        add(checkDB());
      } else if(group==='host') {
        await checkNode();
        add(checkOpenSSL());
        add(await checkTransfer((await openFull()).get));
        await checkClients();
        await checkSFTP();
        if(process.env.LMX_WASI_TEST_SSH==='1')console.log('OpenSSH: portable SFTP checks passed');
      } else {
        add(checkScience());
        add(checkMPI());
      }
      return {group,wasm:wasm.size,node:node.size};
    } catch(error) {last=error; throw error;}
  });
  const code=await runProgram(fileURLToPath(new URL('../../programs/services',import.meta.url)),api);
  if(last) throw last;
  assert.equal(code,0);
  assert.deepEqual(sequence,expected);
  assert.deepEqual([...wasm].sort(),catalog.wasm);
  assert.deepEqual([...node].sort(),catalog.node);
  assert.deepEqual([...wasm,...node].sort(),catalog.archives);
  assert.equal(catalog.archives.length,198);
  console.log('PASS: '+(wasm.size+node.size)+'/'+catalog.archives.length+
    ' distinct library checks. WASM: '+wasm.size+'. Node-only: '+node.size+'.');
} finally {rmSync(dir,{recursive:true,force:true});}
