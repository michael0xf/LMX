'use strict';
const { Context, LmxError, Kind } = require('./index');
const assert = require('node:assert/strict');

const request = 'message:\n    id: "list-1"\n    limit: 7200000\n    expression:\n        invoke:\n            method: "tools/list"\n';
const ctx = new Context();
const doc = ctx.read('count: 0\n');
try {
  assert.equal(ctx.abi(), 1);
  assert.equal(ctx.loaderCheck(), 0);
  assert.equal(doc.get('count').asLong(), 0);
  doc.putLong('count', 1);
  assert.equal(doc.dumps().trim(), 'count: 1');
  assert.equal(doc.kind(), Kind.STRUCT);
  doc.put('title', ctx.text('ёж'));
  assert.equal(doc.get('title').view().toString(), 'ёж');
  doc.append('tag', ctx.integer(2n));
  doc.append('tag', ctx.integer(3));
  assert.equal(doc.nth('tag', 1).asLong(), 3);
  assert.equal(doc.key(1).view().toString(), 'title');
  doc.erase(1);
  assert.equal(doc.count(), 3);
  assert.equal(doc.at(1).asDouble(), 2);
  assert.equal(ctx.real(2.5).asDouble(), 2.5);
  assert.equal(ctx.bool(true).asLong(), 1);
  const bytes = ctx.bytes(Uint8Array.of(0,255,1)), copy = bytes.view();
  bytes.release();
  assert.deepEqual(copy, Buffer.from([0,255,1]));
  assert.throws(() => bytes.view(), /Released/);
  const a = ctx.create(Kind.ARRAY);
  a.append(null, ctx.integer(3));
  assert.equal(a.at(0).asLong(), 3);
  assert.throws(() => doc.get('missing'), LmxError);
  assert.equal(ctx.status(), 1);
  assert.equal(ctx.diagnostic().get('code').asLong(), 1);
  for (const id of ['first', 'second', 'third']) {
    const text = ctx.messageText(request.replace('list-1', id));
    assert.match(text, /catalogue/);
    assert.ok(text.includes('correlation("' + id + '")'));
  }
  assert.throws(() => ctx.do('missing'), LmxError);
  assert.throws(() => doc.bind('missing'), LmxError);
  assert.throws(() => doc.invoke([a]), LmxError);
} finally { ctx.close(); }
assert.throws(() => doc.count(), /Released/);
console.log('PASS Node.js');
