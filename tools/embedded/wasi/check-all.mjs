// Exercise actual calls from inside an LMX program translated to WebAssembly.
import assert from 'node:assert/strict';
import {mkdtempSync,rmSync,readFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {openLibraries} from './libraries.mjs';
import {services,runProgram} from './run.mjs';
import {checkCoverage} from './coverage.mjs';
import {checkPorts} from './ports/check.mjs';
import {checkWorkers} from './workers/check.mjs';

const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const catalog=read('providers.json');
const hostMode=process.argv.includes('--host');
const dir=mkdtempSync(join(tmpdir(),'lmx-check-'));
const seen=new Set();
const hostPassed=new Set();
const add=(items,set)=>{for(const item of items) set.add(item);};
let last;
try {
  await checkWorkers();
  const api=await services({host:hostMode});
  assert(!api.has('process'));
  assert(!api.has('database'));
  assert(!api.has('curlGet'));
  assert(!api.has('playPCM'));
  assert(!api.has('vector'));
  assert.deepEqual(api.get('sqlite')('SELECT 42 AS n').rows,[['42']]);
  assert.equal(api.get('normalCDF')('0'),0.5);
  const limited=await services({host:hostMode, audio:hostMode, science:hostMode,
    processes:new Map([['nodeVersion',{file:process.execPath,args:['--version']}]])});
  assert.equal((await limited.get('process')('{"name":"nodeVersion"}')).stdout.trim(),process.version);
  await assert.rejects(limited.get('process')('{"name":"unregistered"}'), /not registered/);
  if(hostMode) {
    process.env.SDL_AUDIO_DRIVER='dummy';
    assert.equal(limited.get('playPCM')('[[0,0,0,0],16000]'),4);
    assert.deepEqual(limited.get('vector')('["hdf5",[17,42]]').values,[17,42]);
  }
  const expected=['wasm','host','science'];
  const sequence=[];
  api.set('check',async group=>{
    try {
      assert.equal(group,expected[sequence.length]);
      sequence.push(group);
      if (group==='wasm') {
        const libs=await openLibraries({preopens:{'/tests':dir}});
        add(await checkCoverage(libs,dir),seen);
        add(await checkPorts(libs),seen);
        assert.deepEqual([...seen].sort(),catalog.wasm);
        return {wasm:seen.size};
      }
      if (!hostMode) return {skipped:group};
      const {openHost}=await import('./host/index.mjs');
      const host=openHost();
      if(group==='host'){
        const {checkSystem}=await import('./host/system-test.mjs');
        const {checkNetwork}=await import('./host/net-test.mjs');
        add(checkSystem(host.system,dir),hostPassed);
        add(await checkNetwork(host.network),hostPassed);
        if (process.env.LMX_WASI_TEST_SSH==='1') {
          const {checkSFTP}=await import('./host/sftp-test.mjs');
          await checkSFTP(host.sftp);
          console.log('OpenSSH: verified host key and SFTP binary download');
        }
        if (process.env.LMX_WASI_TEST_TLS==='1') console.log('HTTPS: loopback trust checks passed');
      } else {
        const {checkScience}=await import('./host/science-test.mjs');
        add(checkScience(host.science),hostPassed);
      }
      return {group,passed:hostPassed.size};
    } catch(error) {last=error; throw error;}
  });
  const code=await runProgram(fileURLToPath(new URL('../../programs/services',import.meta.url)),api);
  if(last) throw last;
  assert.equal(code,0);
  assert.deepEqual(sequence,expected);
  if(hostMode){
    assert.deepEqual([...hostPassed].sort(),catalog.host);
    add(hostPassed,seen);
    assert.deepEqual([...seen].sort(),catalog.archives);
  }
  console.log('PASS: '+seen.size+'/'+catalog.archives.length+' distinct libraries. Direct WASM: '+
    catalog.wasm.length+'. Host checks: '+hostPassed.size+'.');
} finally { rmSync(dir,{recursive:true,force:true}); }
