'use strict';
const koffi = require('koffi');

const Kind = Object.freeze({ NULL: 1, BOOL: 2, INTEGER: 3, REAL: 4, TEXT: 5, BYTES: 6,
  STRUCT: 7, ARRAY: 8, LINK: 9, METHOD: 10, RESOURCE: 11, OTHER: 12 });

class LmxError extends Error {
  constructor(code, message) {
    super(message || 'LMX status ' + code);
    this.code = code;
  }
}

function key(s) {
  if (typeof s !== 'string' || s.includes('\0')) throw new TypeError('Expected NUL-free string');
  return s;
}
function index(i) {
  if (!Number.isSafeInteger(i) || i < 0 ||
      (koffi.sizeof('size_t') === 4 && i > 0xffffffff)) throw new RangeError('Expected size_t');
  return i;
}
function long(x) {
  if ((typeof x !== 'bigint' && !Number.isSafeInteger(x)) ||
      BigInt.asIntN(8 * koffi.sizeof('long'), BigInt(x)) !== BigInt(x))
    throw new RangeError('Expected C long. Use bigint above 2^53-1.');
  return x;
}

function drop(slot) {
  if (slot.ptr != null) {
    slot.owner.api.lmx_release(slot.ptr);
    slot.ptr = null;
    slot.owner.live.delete(slot);
  }
}
function dispose(owner) {
  if (owner.ptr == null) return;
  for (const slot of owner.live) drop(slot);
  const rc = owner.api.lmx_close(owner.ptr);
  if (!rc) owner.ptr = null;
  return rc;
}
// The registry retains only the native state, never the JS objects.
const values = new FinalizationRegistry(drop);
const contexts = new FinalizationRegistry(dispose);
const state = Symbol('native state');
const own = Symbol('owned handle');

function open(c) {
  if (c[state].ptr == null) throw new Error('Closed LMX context');
  return c[state].ptr;
}
function check(c, rc) {
  if (rc !== 0) throw new LmxError(rc, c.error());
}
function ptr(c, v) {
  if (!(v instanceof Value) || v[state].owner !== c[state]) throw new TypeError('Expected value of this context');
  if (v[state].ptr == null) throw new Error('Released LMX value');
  return v[state].ptr;
}
const optional = (c, v) => v == null ? null : ptr(c, v);
function owned(c, p) {
  if (p == null) throw new LmxError(c.status(), c.error());
  return new Value(own, c, p);
}
function input(c, fn, data) {
  const bytes = Buffer.from(data);
  return owned(c, fn(open(c), bytes, bytes.length));
}

class Context {
  constructor(path = process.env.LMX_LIBRARY) {
    if (!path) throw new Error('Specify the shared library or set LMX_LIBRARY');
    const lib = koffi.load(path);
    const api = Object.create(null);
    for (const sig of require('./abi')) {
      const fn = lib.func(sig);
      api[fn.name] = fn;
    }
    if (api.lmx_abi() !== 1) throw new Error('LMX ABI 1 required');
    const p = api.lmx_open(1);
    if (p == null) throw new Error('Cannot open LMX context');
    this[state] = { ptr: p, api, lib, live: new Set() };
    contexts.register(this, this[state], this);
  }
  close() {
    const rc = dispose(this[state]);
    if (rc) throw new LmxError(rc, this.error());
    contexts.unregister(this);
  }
  abi() { return this[state].api.lmx_abi(); }
  status() { return this[state].api.lmx_status(open(this)); }
  error() { return this[state].api.lmx_error(open(this)); }
  diagnostic() { return owned(this, this[state].api.lmx_diagnostic(open(this))); }
  read(data) { return input(this, this[state].api.lmx_read, data); }
  message(request) { return input(this, this[state].api.lmx_message, request); }
  messageText(request) {
    const reply = this.message(request);
    try { return reply.dumps(); } finally { reply.release(); }
  }
  create(kind) { return owned(this, this[state].api.lmx_new(open(this), kind)); }
  integer(x) { return owned(this, this[state].api.lmx_long(open(this), long(x))); }
  real(x) { return owned(this, this[state].api.lmx_double(open(this), x)); }
  bool(x) { return owned(this, this[state].api.lmx_bool(open(this), x ? 1 : 0)); }
  text(s) { return owned(this, this[state].api.lmx_text(open(this), s, Buffer.byteLength(s))); }
  bytes(b) { return input(this, this[state].api.lmx_bytes, b); }
  do(name, value, options) {
    return owned(this, this[state].api.lmx_do(open(this), key(name), optional(this, value), optional(this, options)));
  }
  loaderCheck() { return this[state].api.lmx_loader_check(); }
  loaderList(folder = null, online = false, consent = false) {
    const api = this[state].api, path = folder === null ? null : key(folder), required = [0];
    const rc = api.lmx_loader_list(path, online === true ? 1 : 0, consent === true ? 1 : 0, null, 0, required);
    if (rc || !required[0]) throw new LmxError(14, 'Cannot read module catalogue');
    const bytes = Buffer.alloc(index(Number(required[0])));
    if (api.lmx_loader_list(path, 0, 0, bytes, bytes.length, required))
      throw new LmxError(14, 'Cannot retrieve module catalogue');
    return bytes.toString('utf8', 0, Number(required[0]) - 1);
  }
  loaderInstall(selection, folder = null, online = false, consent = false) {
    const completed = [0];
    const status = this[state].api.lmx_loader_install(key(selection), folder === null ? null : key(folder),
      online === true ? 1 : 0, consent === true ? 1 : 0, completed);
    return {status, completed: Number(completed[0])};
  }
  loaderApply(action, name = null, version = null, folder = null, online = false, consent = false) {
    const args = [name, version, folder].map(v => v === null ? null : key(v));
    return this[state].api.lmx_loader_apply(key(action), ...args, online === true ? 1 : 0, consent === true ? 1 : 0);
  }
}

class Value {
  #ctx;
  constructor(token, ctx, p) {
    if (token !== own) throw new TypeError('Use a Context to obtain values');
    this.#ctx = ctx;
    this[state] = { ptr: p, owner: ctx[state] };
    ctx[state].live.add(this[state]);
    values.register(this, this[state], this);
  }
  release() { drop(this[state]); values.unregister(this); }
  #call(name, ...args) {
    return this.#ctx[state].api[name](ptr(this.#ctx, this), ...args);
  }
  #out(name) {
    const value = [null];
    check(this.#ctx, this.#call(name, value));
    return value[0];
  }
  write() { return owned(this.#ctx, this.#call('lmx_write')); }
  dumps() {
    const text = this.write();
    try { return text.view().toString('utf8'); } finally { text.release(); }
  }
  kind() { return this.#out('lmx_kind'); }
  count() { return this.#out('lmx_count'); }
  at(i) { return owned(this.#ctx, this.#call('lmx_at', index(i))); }
  key(i) { return owned(this.#ctx, this.#call('lmx_key', index(i))); }
  get(k) { return owned(this.#ctx, this.#call('lmx_get', key(k))); }
  nth(k, i) { return owned(this.#ctx, this.#call('lmx_nth', key(k), Buffer.byteLength(k), index(i))); }
  asLong() { return this.#out('lmx_as_long'); }
  asDouble() { return this.#out('lmx_as_double'); }
  view() {
    const p = [null], n = [0];
    check(this.#ctx, this.#call('lmx_view', p, n));
    return n[0] ? Buffer.from(new Uint8Array(koffi.view(p[0], n[0]))) : Buffer.alloc(0);
  }
  putLong(k, x) { check(this.#ctx, this.#call('lmx_put_long', key(k), long(x))); }
  put(k, v) { check(this.#ctx, this.#call('lmx_put', key(k), ptr(this.#ctx, v))); }
  append(k, v) { check(this.#ctx, this.#call('lmx_append', k == null ? null : key(k), ptr(this.#ctx, v))); }
  erase(i) { check(this.#ctx, this.#call('lmx_erase', index(i))); }
  bind(name) { return owned(this.#ctx, this.#call('lmx_bind', key(name))); }
  invoke(args = [], named) {
    const argv = args.map(v => ptr(this.#ctx, v));
    return owned(this.#ctx, this.#call('lmx_invoke', argv.length, argv.length ? argv : null, optional(this.#ctx, named)));
  }
}
module.exports = { Context, Value, LmxError, Kind };
