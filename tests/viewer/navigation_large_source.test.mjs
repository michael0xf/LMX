import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

const source = readFileSync(new URL('../../html/navigation.js', import.meta.url), 'utf8');
function between(first, next) {
  const start = source.indexOf(first);
  const end = source.indexOf(next, start + first.length);
  assert(start >= 0 && end > start);
  return source.slice(start, end);
}
function fixture(raw, tops, scrollY = 0) {
  const metrics = {rects:0,queries:0};
  const rows = tops.map((top,index)=>({dataset:{line:String(index+1)},
    getBoundingClientRect() {metrics.rects++;return {top:top-scrollY};}}));
  const page = {dataset:{rawSource:String(raw)}, firstElementChild:{}, rows,
    contains(node) {return this.rows[Number(node.dataset.line)-1]===node;},
    querySelectorAll() {metrics.queries++;return this.rows;}};
  const api = runInNewContext(
    between('  const rawSourceRows =', '  const lineNumberForNode =')
    + between('  const currentLineNumber =', '  const syncHashToCurrentPage =')
    + '\n({closestLineRow,currentLineNumber});',
    {document:{getElementById(id) {return page.rows[Number(id.replace('line-',''))-1];}},
      window:{scrollY},toolbarOffset:()=>40});
  return {page,rows,metrics,...api};
}

test('Raw source exact anchors avoid scanning all rows',()=>{
  const f=fixture(true,Array.from({length:271131},(_,i)=>i*24));
  assert.equal(f.closestLineRow(f.page,192104),f.rows[192103]);
  assert.equal(f.metrics.queries,0);
  assert.equal(f.metrics.rects,0);
});

test('Raw source viewport lookup measures logarithmically and caches only its current pre',()=>{
  const target=192104;
  const f=fixture(true,Array.from({length:271131},(_,i)=>i*24),(target-1)*24-46);
  assert.equal(f.currentLineNumber(f.page),target);
  assert(f.metrics.rects<=20,'Must not measure 190,000 preceding rows');
  assert.equal(f.metrics.queries,1);
  assert.equal(f.currentLineNumber(f.page),target);
  assert.equal(f.metrics.queries,1);
  f.page.firstElementChild={};
  f.page.rows=f.rows.slice(0,2);
  assert.equal(f.currentLineNumber(f.page),2);
  assert.equal(f.metrics.queries,2,'A replacement local file must not reuse old rows');
});

test('Markdown retains document-order traversal for nested table geometry',()=>{
  const f=fixture(false,[0,100,20]);
  assert.equal(f.currentLineNumber(f.page),1);
  assert.equal(f.metrics.rects,2);
});
