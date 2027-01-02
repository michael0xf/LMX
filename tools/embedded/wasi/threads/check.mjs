import assert from 'node:assert/strict';
import {square,squares,batchCost} from './index.mjs';

export async function checkThreads(){
  assert.equal(await square(-8),64);
  const xs=Array.from({length:65536},(_,i)=>i/2-121);
  assert.deepEqual(await squares(xs),xs.map(n=>n*n));
  const {serial,parallel}=await batchCost([[1,2,3,4,5],[1,-1,3,-3,5]]);
  assert(serial>0 && Math.abs(serial-parallel)<0.0001);
  assert.throws(()=>square(46341));
  assert.throws(()=>batchCost([[1,2],[1]]));
  return ['liblmx_sys_tinycthread.a','liblmx_klib_threads.a','liblmx_cute_sync.a','liblmx_kann.a'];
}
