// Typed Linux services. A Node caller may use the entire native API, but
// guests only see the explicit operations passed to runProgram.
import {realpathSync, statSync} from 'node:fs';
import {resolve} from 'node:path';

function integer(n, min = -2147483648, max = 2147483647) {
  if (!Number.isInteger(n) || n < min || n > max) throw RangeError('Invalid integer argument');
  return n;
}
function numbers(values, length) {
  if (!Array.isArray(values) || values.length > 65536 || !values.every(Number.isFinite) ||
      (length != null && length !== values.length)) throw TypeError('Expected a bounded array of numbers');
  return values;
}
function text(input) {
  if (typeof input !== 'string' || input.includes('\0') || Buffer.byteLength(input) > 65536)
    throw TypeError('Expected a short string');
  return input;
}

export function system(lib) {
  const cache = new Map();
  function invoke(sig, ...args) {
    if (!cache.has(sig)) cache.set(sig, lib.func(sig));
    return cache.get(sig)(...args);
  }
  return Object.freeze({
    basename: s => invoke('str gb_path_base_name(str)', text(s)),
    nextChar: s => invoke('long ic_next_char(str, long)', text(s), 0),
    location() {
      const buffer = Buffer.alloc(8192);
      const n = invoke('int wai_getExecutablePath(void *, int, void *)', buffer, buffer.length, null);
      if (n <= 0 || n >= buffer.length) throw Error('Cannot resolve the executable');
      return buffer.toString('utf8', 0, n);
    },
    dialogBackend() {
      return invoke('int tinyfd_messageBox(str, str, str, str, int)', 'tinyfd_query', '', 'ok', 'info', 1);
    },
    readFile(name) {
      const file = realpathSync(name);
      const stat = statSync(file);
      if (!stat.isFile() || stat.size > 16777216) throw Error('Expected file up to 16 MiB');
      const fp = invoke('void *knet_open(str, str)', file, 'r');
      if (!fp) throw Error('Cannot open file');
      try {
        const b = Buffer.alloc(stat.size);
        if (invoke('long knet_read(void *, void *, long)', fp, b, b.length) !== stat.size)
          throw Error('Short read');
        return b;
      } finally { invoke('int knet_close(void *)', fp); }
    },
    time: () => invoke('int64_t apr_time_now()'),
    base64(s) {
      const data = Buffer.from(text(s));
      const n = invoke('int apr_base64_encode_len(int)', data.length);
      const out = Buffer.alloc(n);
      invoke('int apr_base64_encode_binary(void *, void *, int)', out, data, data.length);
      return out.toString('ascii', 0, out.indexOf(0));
    },
    surface: rgb => invoke('int lmx_surface(int)', integer(rgb, 0, 0xffffff)),
    ticks() {
      invoke('void stm_setup()');
      const a = invoke('uint64_t stm_now()'), b = invoke('uint64_t stm_now()');
      return invoke('double stm_ns(uint64_t)', invoke('uint64_t stm_diff(uint64_t, uint64_t)', b, a));
    },
    scalePCM(samples, gain) {
      if (!Number.isFinite(gain) || gain < 0 || gain > 1) throw RangeError('Expected gain 0 to 1');
      const pcm = new Int16Array(numbers(samples).map(n => integer(n,-32768,32767)));
      invoke('void ma_apply_volume_factor_pcm_frames_s16(void *, uint64_t, uint32_t, float)', pcm, pcm.length, 1, gain);
      return Array.from(pcm);
    },
    playPCM(samples, rate) {
      const data = new Int16Array(numbers(samples).map(n=>integer(n,-32768,32767)));
      const n = invoke('int lmx_play_pcm(void *, int, int)', data, data.length, integer(rate,8000,96000));
      if (n !== data.length) throw Error('SDL audio device: ' + invoke('str SDL_GetError()'));
      return n;
    },
    wavInfo(bytes) {
      if (!Buffer.isBuffer(bytes) || bytes.length < 44 || bytes.length > 16777216) throw TypeError('Expected WAV data');
      const p = invoke('void *cs_read_mem_wav(void *, size_t, void *)', bytes, bytes.length, null);
      if (!p) throw Error('Invalid WAV');
      try {
        return {rate: invoke('int cs_get_sample_rate(void *)', p), channels: invoke('int cs_get_channel_count(void *)',p),
          samples: invoke('int cs_get_sample_count(void *)',p)};
      } finally { invoke('void cs_free_audio_source(void *)',p); }
    },
    atomicAdd([a, b]) {
      const v = Buffer.alloc(16);
      invoke('int cute_atomic_set(void *, int)', v, integer(a));
      invoke('int cute_atomic_add(void *, int)', v, integer(b));
      return invoke('int cute_atomic_get(void *)',v);
    },
    square: n => invoke('int lmx_thread_square(int)', integer(n,-46340,46340)),
    squares(values) {
      const data = new Float64Array(numbers(values));
      invoke('void lmx_parallel_squares(void *, int)',data,data.length);
      return Array.from(data);
    },
    batchCost([x,y]) {
      const out = new Float32Array(2);
      if (invoke('int lmx_batch_cost(void *, void *, int, void *)', new Float32Array(numbers(x)),
          new Float32Array(numbers(y,x.length)), integer(x.length,2,4096),out)) throw Error('KANN parallel model unavailable');
      return {serial: out[0], parallel: out[1]};
    },
    jit([op,x,y]) {
      const out = new BigInt64Array(1);
      if (invoke('int lmx_arithmetic(int, int, int, void *)', ['+','-','*'].indexOf(op),integer(x),integer(y),out))
        throw Error('SLJIT could not compile this operation');
      return out[0].toString();
    },
    spreadsheet(file, values) {
      const data = numbers(values).map(n=>integer(n));
      const writer = invoke('void *xlsxiowrite_open(str, str)',resolve(file),'Data');
      if (!writer) throw Error('XLSX open failed');
      try {
        for (const value of data) invoke('void xlsxiowrite_add_cell_int(void *, int64_t)', writer, value);
        invoke('void xlsxiowrite_next_row(void *)', writer);
      } finally {
        if (invoke('int xlsxiowrite_close(void *)',writer)) throw Error('XLSX close failed');
      }
    }
  });
}
