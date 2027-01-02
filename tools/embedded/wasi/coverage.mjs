// Execute representative wasm32 operations, including real C callbacks, on
// the shipped library module. The CLI preopens only a fresh fixture directory.
import assert from 'node:assert/strict';
import {mkdtempSync, readFileSync, writeFileSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join, resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

const eq = assert.equal;
const same = assert.deepEqual;
const near = (x, y, eps = 1e-6) => assert(Math.abs(x - y) <= eps, x + ' != ' + y);

// A Wasm table takes a funcref, not a JS function. This tiny typed module
// imports one JS callback and re-exports it with the requested C ABI.
function typedCallback(signature, fn) {
  const type = {i: 0x7f, d: 0x7c, f: 0x7d};
  const [args, result] = signature.split('>');
  const vec = s => [s.length, ...Array.from(s, c => type[c])];
  const types = [1, 0x60, ...vec(args), ...vec(result)];
  const mod = new WebAssembly.Module(new Uint8Array([
    0, 97, 115, 109, 1, 0, 0, 0,
    1, types.length, ...types,
    2, 7, 1, 1, 104, 1, 102, 0, 0,  // import h.f of type 0
    7, 5, 1, 1, 102, 0, 0            // export f at index 0
  ]));
  return new WebAssembly.Instance(mod, {h: {f: fn}}).exports.f;
}

// Pass a fresh instance opened with preopens: {'/tests': dir}.
// Test buffers are private to this run. Reacquire views after library calls
// because WASM allocations can grow memory and detach old ArrayBuffers.
export async function checkCoverage(libs, dir) {
  const e = libs.exports;
  const passed = new Set();
  const table = e.__indirect_function_table;
  const slots = [];
  let next = 0;
  function callback(sig, fn) {
    if (next === slots.length) slots.push(table.grow(1));
    const index = slots[next++];
    table.set(index, typedCallback(sig, fn));
    return index;
  }
  const capacity = 256 * 1024;
  const p = e.malloc(capacity) >>> 0;
  assert(p);
  const q = p + 65536, r = q + 65536, t = r + 65536;
  const bytes = (addr, size) => new Uint8Array(e.memory.buffer, addr, size);
  const view = () => new DataView(e.memory.buffer);
  const u32 = a => view().getUint32(a, true);
  const put32 = (a, x) => view().setUint32(a, x, true);
  const put16 = (a, x) => view().setUint16(a, x, true);
  const f64 = a => view().getFloat64(a, true);
  const put64 = (a, x) => view().setFloat64(a, x, true);
  const f32 = a => view().getFloat32(a, true);
  const putf = (a, x) => view().setFloat32(a, x, true);
  const text = (addr, length) => {
    assert(addr);
    if (length === undefined) length = bytes(addr).indexOf(0);
    assert(length >= 0);
    return Buffer.from(bytes(addr, length)).toString('utf8');
  };
  function put(addr, value) {
    const data = typeof value === 'string' ? Buffer.from(value + '\0') : value;
    bytes(addr, data.length).set(data);
    return addr;
  }
  function file(name, data) {
    if (data !== undefined) writeFileSync(join(dir, name), data);
    return put(t + 32768, '/tests/' + name);
  }
  function test(name, action) {
    const archive = 'lib' + (('lib' + name + '.a') in libs.info.linked ? '' : 'lmx_') + name + '.a';
    assert(archive in libs.info.linked && !passed.has(archive), archive);
    bytes(p, capacity).fill(0);
    next = 0;
    try {
      action();
      passed.add(archive);
    } catch (err) {
      throw new Error(archive + ': ' + err.message, {cause: err});
    } finally {
      for (let i = 0; i < next; i++) table.set(slots[i], null);
    }
  }
  try {
    test('expat', () => {
      assert(libs.validXML('<a>тест</a>'));
      assert(!libs.validXML('<a>'));
    });
    test('h3', () => {
      eq(e.maxGridDiskSize(2, p), 0);
      eq(view().getBigInt64(p, true), 19n);
    });
    test('jansson', () => {
      const json = e.json_integer(42n);
      assert(json);
      eq(e.json_integer_value(json), 42n);
      e.json_delete(json);
    });
    test('afan_neural_network', () => eq(e.compute_error(2, 6), 8));
    test('arc_cmp', () => {
      const out = [];
      const writer = callback('iii>i', (_, src, count) => {
        out.push(...bytes(src, count));
        return count;
      });
      e.cmp_init(p, q, 0, 0, writer);
      eq(e.cmp_write_pfix(p, 42), 1);
      same(out, [42]);
    });
    test('arc_kuba_zip', () => eq(e.lmx_kuba_mz_crc32(0, put(p, '123456789'), 9) >>> 0, 0xcbf43926));
    test('arc_lzma_sdk', () => {
      e.CrcGenerateTable();
      eq(e.CrcCalc(put(p, '123456789'), 9) >>> 0, 0xcbf43926);
    });
    test('arc_mpack', () => {
      eq(e.mpack_utf8_check(put(p, 'я'), 2), 1);
      eq(e.mpack_utf8_check(p, 1), 0);
    });
    test('arc_nanopb', () => {
      e.pb_ostream_from_buffer(p, q, 16);
      eq(e.pb_encode_varint(p, 300n), 1);
      same([...bytes(q, 2)], [172, 2]);
    });
    test('arc_zstd', () => {
      const n = e.ZSTD_compress(q, 1024, put(p, 'abcabc'), 6, 1);
      assert(n > 0 && n <= 1024);
      eq(e.ZSTD_decompress(r, 1024, q, n), 6);
      eq(text(r), 'abcabc');
    });
    test('canard', () => {
      // The UAVCAN v0 data type signature is fed to CRC-16 in little-endian order.
      let expected = 0xffff;
      for (const c of [8,7,6,5,4,3,2,1]) {
        expected ^= c << 8;
        for (let n = 0; n < 8; n++)
          expected = ((expected << 1) ^ (expected & 0x8000 ? 0x1021 : 0)) & 0xffff;
      }
      eq(e.canard_v0_crc_seed_from_data_type_signature(0x0102030405060708n), expected);
    });
    test('ccd', () => {
      put64(p + 8, 3);
      put64(r, 2);
      eq(e.ccdVec3PointSegmentDist2(p, q, r, t), 9);
    });
    test('cminpack', () => {
      put64(p, 3); put64(p + 8, 4);
      near(e.enorm(2, p), 5);
    });
    test('cmpfit', () => {
      const residuals = callback('iiiiii>i', (m, n, x, y) => {
        put64(y, f64(x) - 3);
        put64(y + 8, f64(x) - 5);
        return 0;
      });
      assert(e.mpfit(residuals, 2, 1, p, 0, 0, 0, 0) > 0);
      near(f64(p), 4);
    });
    test('coremqtt', () => {
      eq(e.MQTT_MatchTopic(put(p, 'a/b'), 3, put(q, 'a/+'), 3, r), 0);
      eq(bytes(r, 1)[0], 1);
    });
    test('correct', () => {
      const code = e.correct_reed_solomon_create(0x11d, 1, 1, 8);
      assert(code);
      e.correct_reed_solomon_encode(code, put(p, 'example'), 7, q);
      eq(text(q, 7), 'example');
      assert(bytes(q + 7, 8).some(x => x));
      e.correct_reed_solomon_destroy(code);
    });
    test('correct_fec', () => {
      const code = e.init_rs_char(8, 0x11d, 1, 1, 8, 240);
      assert(code);
      e.encode_rs_char(code, put(p, 'example'), q);
      assert(bytes(q, 8).some(x => x));
      e.free_rs_char(code);
    });
    test('cute_aseprite', () => {
      // A 2 by 3 pixel RGBA file with a single empty frame.
      put32(p, 144); put16(p + 4, 0xa5e0); put16(p + 6, 1);
      put16(p + 8, 2); put16(p + 10, 3); put16(p + 12, 32);
      put32(p + 128, 16); put16(p + 132, 0xf1fa); put16(p + 136, 100);
      const ase = e.cute_aseprite_load_from_memory(p, 144, 0);
      assert(ase);
      same([u32(ase + 4), u32(ase + 8)], [2, 3]);
      e.cute_aseprite_free(ase);
    });
    test('cute_c2', () => {
      putf(p + 8, 1); putf(q + 8, 1);
      eq(e.c2CircletoCircle(p, q), 1);
      putf(q, 3);
      eq(e.c2CircletoCircle(p, q), 0);
    });
    test('cute_png', () => {
      e.cp_load_blank(p, 3, 2);
      same([u32(p), u32(p + 4)], [3, 2]);
      assert(u32(p + 8));
      e.cp_free_png(p);
    });
    test('cute_spritebatch', () => {
      e.spritebatch_set_default_config(p);
      same([u32(p), u32(p + 4), u32(p + 8)], [4, 2048, 2048]);
    });
    test('cute_tiled', () => {
      const data = '{"type":"map","width":1,"height":1,"tilewidth":8,"tileheight":8,"layers":[]}';
      const map = e.cute_tiled_load_map_from_memory(put(p, data), data.length, 0);
      assert(map);
      e.cute_tiled_free_map(map);
    });
    test('cwalk', () => {
      eq(e.cwk_path_join(put(p, '/tmp/a'), put(q, '../b'), r, 128), 6);
      eq(text(r), '/tmp/b');
    });
    test('decnumber', () => {
      e.decNumberFromInt32(p, -42);
      eq(text(e.decNumberToString(p, q)), '-42');
    });
    test('divsufsort', () => {
      eq(e.divsufsort(put(p, 'aba'), q, 3), 0);
      same([...new Int32Array(e.memory.buffer, q, 3)], [2, 0, 1]);
    });
    test('divsufsort64', () => {
      eq(e.divsufsort64(put(p, 'aba'), q, 3n), 0);
      same([...new BigInt64Array(e.memory.buffer, q, 3)], [2n, 0n, 1n]);
    });
    test('dmtx', () => {
      e.dmtxMatrix3Identity(p);
      same([...new Float64Array(e.memory.buffer, p, 9)], [1,0,0,0,1,0,0,0,1]);
    });
    test('documents_cgltf', () => {
      eq(e.cgltf_decode_uri(put(p, 'a%20b')), 3);
      eq(text(p), 'a b');
    });
    test('documents_ezxml', () => {
      const data = '<test id="42"/>';
      const xml = e.ezxml_parse_str(put(p, data), data.length);
      assert(xml);
      eq(text(e.ezxml_attr(xml, put(q, 'id'))), '42');
      e.ezxml_free(xml);
    });
    test('documents_fast_obj', () => {
      const mesh = e.fast_obj_read(file('mesh.obj', 'v 0 0 0\nv 1 0 0\nv 0 1 0\nf 1 2 3\n'));
      assert(mesh);
      eq(u32(mesh), 4); // Includes the reserved position at index zero.
      e.fast_obj_destroy(mesh);
    });
    test('documents_gumbo', () => {
      const tag = e.gumbo_tag_enum(put(p, 'DIV'));
      eq(text(e.gumbo_normalized_tagname(tag)), 'div');
    });
    test('documents_libyaml', () => {
      eq(e.yaml_parser_initialize(p), 1);
      e.yaml_parser_set_input_string(p, put(q, 'k: 42\n'), 6);
      const events = [];
      for (let i = 0; i < 12; i++) {
        eq(e.yaml_parser_parse(p, r), 1);
        events.push(u32(r));
        e.yaml_event_delete(r);
        if (events.at(-1) === 2) break;
      }
      same(events, [1, 3, 9, 6, 6, 10, 4, 2]);
      e.yaml_parser_delete(p);
    });
    test('documents_md4c', () => {
      const mark = callback('iii>i', () => 0);
      for (let i = 8; i < 24; i += 4) put32(p + i, mark);
      let output = '';
      put32(p + 24, callback('iiii>i', (_, str, size) => {
        output += text(str, size);
        return 0;
      }));
      eq(e.md_parse(put(q, '**hello**'), 9, p, 0), 0);
      eq(output, 'hello');
    });
    test('documents_md4c_html', () => {
      let output = '';
      const write = callback('iii>', (str, size) => { output += text(str, size); });
      eq(e.md_html(put(p, '# hello'), 7, write, 0, 0, 0), 0);
      eq(output.trim(), '<h1>hello</h1>');
    });
    test('documents_pdfgen', () => {
      const doc = e.pdf_create(300, 400, 0);
      assert(doc);
      eq(e.pdf_width(doc), 300);
      eq(e.pdf_height(doc), 400);
      assert(e.pdf_append_page(doc));
      e.pdf_destroy(doc);
    });
    test('documents_tomlc99', () => {
      eq(e.toml_utf8_to_ucs(put(p, 'я'), 2, q), 2);
      eq(u32(q), 0x44f);
    });
    test('documents_yxml', () => {
      e.yxml_init(p, q, 1024);
      for (const c of Buffer.from('<doc>x</doc>')) assert(e.yxml_parse(p, c) >= 0);
      eq(e.yxml_eof(p), 0);
    });
    test('ea_libc', () => eq(e.lmx_ea_strlen(put(p, 'LMX')), 3));
    test('erfa', () => near(e.eraAnp(-Math.PI / 2), 1.5 * Math.PI));
    test('extras_cglm', () => {
      putf(p, 2); putf(q, 3);
      eq(e.glmc_vec3_dot(p, q), 6);
    });
    test('extras_qrcodegen', () => {
      assert(e.qrcodegen_encodeText(put(p, 'LMX'), q, r, 0, 1, 40, -1, 1));
      eq(e.qrcodegen_getSize(r), 21);
    });
    test('extras_quirc', () => {
      const qr = e.quirc_new();
      assert(qr);
      eq(e.quirc_resize(qr, 32, 64), 0);
      assert(e.quirc_begin(qr, p, q));
      same([u32(p), u32(q)], [32, 64]);
      e.quirc_end(qr);
      eq(e.quirc_count(qr), 0);
      e.quirc_destroy(qr);
    });
    test('extras_tiny_regex_c', () => {
      eq(e.re_match(put(p, '[0-9]+'), put(q, 'value42'), r), 5);
      eq(u32(r), 2);
    });
    test('fixkalman', () => {
      e.kalman_filter_initialize(p, 3, 1);
      same([...bytes(p, 3)], [3, 1, 0]);
    });
    test('fixmath', () => eq(e.fix16_mul(3 << 16, 4 << 16), 12 << 16));
    test('fixmatrix', () => {
      put32(p, 3 << 16); put32(p + 4, 4 << 16);
      eq(e.fa16_norm(p, 1, 2), 5 << 16);
    });
    test('fp16', () => {
      eq(e.lmx_fp16_ieee_from_float(1.5), 0x3e00);
      eq(e.lmx_fp16_ieee_to_float(0x3e00), 1.5);
    });
    test('fusion', () => {
      e.FusionAhrsInitialise(p);
      e.FusionAhrsGetQuaternion(q, p);
      same([...new Float32Array(e.memory.buffer, q, 4)], [1, 0, 0, 0]);
    });
    test('genann', () => near(e.genann_act_sigmoid(0, 0), 0.5));
    test('geodesic', () => {
      e.geod_init(p, 1, 0);
      e.geod_inverse(p, 0, 0, 0, 90, q, 0, 0);
      near(f64(q), Math.PI / 2);
    });

    let gif, png, jpeg;
    test('graphics_msf_gif', () => {
      assert(e.msf_gif_begin(p, 16, 16));
      assert(e.msf_gif_frame(p, q, 5, 16, 64));
      e.msf_gif_end(r, p);
      assert(u32(r) && u32(r + 4));
      gif = Buffer.from(bytes(u32(r), u32(r + 4)));
      eq(gif.toString('ascii', 0, 3), 'GIF');
      e.msf_gif_free(r);
    });
    test('graphics_gifdec', () => {
      const one = Buffer.from('47494638396101000100800000000000ffffff2c00000000010001000002024401003b', 'hex');
      const image = e.gd_open_gif(file('frame.gif', one));
      assert(image);
      eq(e.gd_get_frame(image), 1);
      e.gd_render_frame(image, q);
      eq(e.gd_get_frame(image), 0);
      e.gd_close_gif(image);
    });
    test('graphics_lodepng', () => {
      eq(e.lodepng_encode32(p, p + 4, put(q, [32, 64, 128, 255]), 1, 1), 0);
      png = Buffer.from(bytes(u32(p), u32(p + 4)));
      e.free(u32(p));
      same([...png.slice(0, 4)], [137, 80, 78, 71]);
    });
    test('graphics_libspng', () => {
      const ctx = e.spng_ctx_new(0);
      assert(ctx);
      eq(e.spng_set_png_buffer(ctx, put(p, png), png.length), 0);
      eq(e.spng_get_ihdr(ctx, q), 0);
      same([u32(q), u32(q + 4)], [1, 1]);
      e.spng_ctx_free(ctx);
    });
    test('graphics_tpng', () => {
      const pixels = e.tpng_get_rgba(put(p, png), png.length, q, q + 4);
      assert(pixels);
      same([...bytes(pixels, 4)], [32, 64, 128, 255]);
      e.free(pixels);
    });
    test('graphics_microui', () => {
      e.mu_rect(p, 1, 2, 30, 40);
      same([...new Int32Array(e.memory.buffer, p, 4)], [1, 2, 30, 40]);
    });
    test('graphics_nuklear', () => {
      e.nk_rgba(p, 1, 2, 3, 4);
      same([...bytes(p, 4)], [1, 2, 3, 4]);
    });
    test('graphics_olive', () => {
      e.olivec_canvas(p, q, 2, 2, 2);
      e.olivec_fill(p, 0xff336699);
      eq(u32(q + 12), 0xff336699);
    });
    test('graphics_qoi', () => {
      put32(p, 1); put32(p + 4, 1); put(p + 8, [4, 0]);
      const data = e.qoi_encode(put(q, [2, 4, 8, 255]), p, r);
      assert(data);
      const rgba = e.qoi_decode(data, u32(r), p, 4);
      assert(rgba);
      same([...bytes(rgba, 4)], [2, 4, 8, 255]);
      e.free(rgba);
      e.free(data);
    });
    test('stb', () => {
      const parts = [];
      const write = callback('iii>', (_, src, n) => parts.push(Buffer.from(bytes(src, n))));
      bytes(p, 16 * 16 * 3).fill(64);
      eq(e.stbi_write_jpg_to_func(write, 0, 16, 16, 3, p, 90), 1);
      jpeg = Buffer.concat(parts);
      same([...jpeg.slice(0, 2)], [255, 216]);
    });
    test('graphics_nanojpeg', () => {
      e.njInit();
      eq(e.njDecode(put(p, jpeg), jpeg.length), 0);
      same([e.njGetWidth(), e.njGetHeight()], [16, 16]);
      e.njDone();
    });
    test('graphics_tjpgdec', () => {
      let offset = 0;
      const read = callback('iii>i', (_, dest, n) => {
        const block = jpeg.subarray(offset, offset + n);
        if (dest) put(dest, block);
        offset += block.length;
        return block.length;
      });
      eq(e.jd_prepare(p, read, q, 65536, 0), 0);
      let count = 0;
      const draw = callback('iii>i', () => { count++; return 1; });
      eq(e.jd_decomp(p, draw, 0), 0);
      assert(count > 0);
    });
    test('imath', () => {
      eq(e.mp_int_init_value(p, 40), 0);
      eq(e.mp_int_add_value(p, 2, p), 0);
      eq(e.mp_int_to_int(p, q), 0);
      eq(u32(q), 42);
      e.mp_int_clear(p);
    });
    test('inih', () => {
      const rows = [];
      const visit = callback('iiii>i', (_, section, key, value) => {
        rows.push([text(section), text(key), text(value)]);
        return 1;
      });
      eq(e.ini_parse_string(put(p, '[a]\nb=1\n'), visit, 0), 0);
      same(rows, [['a', 'b', '1']]);
    });
    test('kann_data', () => {
      const data = e.kann_data_read(file('values.tsv', 'one\t3\t4\ntwo\t5\t6\n'));
      assert(data);
      same([u32(data), u32(data + 4)], [2, 2]);
      eq(f32(u32(u32(data + 12)) + 4), 4);
      e.kann_data_free(data);
    });
    test('kissfft', () => eq(e.kiss_fft_next_fast_size(17), 18));
    test('lbfgs', () => {
      e.lbfgs_parameter_init(p);
      eq(u32(p), 6);
      const x = e.lbfgs_malloc(16);
      assert(x);
      e.lbfgs_free(x);
    });
    test('libbf', () => {
      e.bf_init(p, q);
      e.bf_init(p, r);
      e.bf_set_zero(q, 0);
      e.bf_set_inf(r, 0);
      assert(e.bf_cmp(q, r) < 0);
      e.bf_set_inf(r, 1);
      assert(e.bf_cmp(q, r) > 0);
    });
    test('liquid_dsp', () => eq(e.liquid_count_ones(0xf008), 5));
    test('lsoda', () => {
      // LSODA's BLAS helpers use one-based indices.
      put64(p + 8, 1); put64(p + 16, -3); put64(p + 24, 2);
      eq(e.idamax(3, p, 1), 2);
    });
    test('lwip', () => eq(e.lwip_htons(0xabcd), 0xcdab));
    test('media_dr_flac', () => {
      // STREAMINFO only, 44.1 kHz stereo, 16-bit samples.
      put(p, [102,76,97,67, 128,0,0,34, 16,0,16,0]);
      put(p + 18, [10,196,66,240]);
      const stream = e.drflac_open_memory(p, 42, 0);
      assert(stream);
      eq(u32(stream + 24), 44100);
      e.drflac_close(stream);
    });
    test('media_dr_mp3', () => {
      putf(p, -0.5); putf(p + 4, 0.5);
      e.drmp3dec_f32_to_s16(p, q, 2);
      same([...new Int16Array(e.memory.buffer, q, 2)], [-16384, 16384]);
    });
    test('media_dr_wav', () => eq(e.drwav_bytes_to_u32(put(p, [1,2,3,4])), 0x04030201));
    test('media_h264bsd', () => eq(e.h264bsdCountLeadingZeros(0x10000000, 32), 3));
    test('media_jo_gif', () => {
      e.jo_gif_start(p, file('test.gif'), 16, 16, 0, 7);
      assert(u32(p));
      bytes(q, 16 * 16 * 4).fill(255);
      e.jo_gif_frame(p, q, 1, 0);
      e.jo_gif_end(p);
      const data = readFileSync(join(dir, 'test.gif'));
      eq(data.toString('ascii', 0, 6), 'GIF89a');
      eq(data.at(-1), 59);
    });
    test('media_jo_mp1', () => {
      // One mono MPEG layer I frame with all bit allocations zero.
      put(p, [0xff, 0xff, 0x10, 0xc0]);
      assert(e.jo_read_mp1(p, 68, q, q + 4, q + 8, q + 12));
      eq(u32(q + 8), 44100);
      assert(u32(q) && u32(q + 4));
      e.free(u32(q));
    });
    test('media_jo_mpeg', () => {
      const fp = e.fopen(file('test.mpg'), put(q, 'wb'));
      assert(fp);
      e.jo_write_mpeg(fp, p, 32, 32, 25);
      eq(e.fclose(fp), 0);
      const stream = readFileSync(join(dir, 'test.mpg'));
      assert(stream.includes(Buffer.from([0,0,1,0xb3])));
    });
    test('media_minih264', () => {
      put32(p, 32); put32(p + 4, 32); put32(p + 8, 1);
      eq(e.H264E_sizeof(p, q, r), 0);
      assert(u32(q) && u32(r));
    });
    test('media_minimp3', () => {
      // Three empty 128 kbps Layer III frames and their sync headers.
      for (let i = 0; i < 3; i++) put(p + i * 417, [0xff, 0xfb, 0x90, 0]);
      eq(e.mp3dec_detect_buf(p, 3 * 417), 0);
    });
    test('media_nestegg', () => {
      const ebml = Buffer.from('1a45dfa3874282847765626d', 'hex');
      eq(e.nestegg_sniff_webm(put(p, ebml), ebml.length), 1);
      eq(e.nestegg_sniff_mkv(p, ebml.length), 0);
    });
    test('media_pl_mpeg', () => {
      const buf = e.plm_buffer_create_with_memory(put(p, [0xaa, 0xb1]), 2, 0);
      assert(buf);
      eq(e.plm_buffer_read(buf, 12), 0xaab);
      e.plm_buffer_destroy(buf);
    });
    test('media_tinysoundfont', () => {
      // Empty MIDI track with only a tempo event.
      const event = Buffer.from('4d546864000000060000000100604d54726b0000000b00ff510307a12000ff2f00', 'hex');
      const message = e.tml_load_memory(put(p, event), event.length);
      assert(message);
      eq(e.tml_get_tempo_value(message), 500000);
      e.tml_free(message);
    });
    test('minizip', () => eq(e.unzStringFileNameCompare(put(p, 'LMX'), put(q, 'lmx'), 2), 0));
    test('minmea', () => eq(e.minmea_checksum(put(p, '$ABC*40')), 0x40));
    test('mpdec', () => {
      const n = e.mpd_qnew();
      assert(n);
      e.mpd_defaultcontext(p);
      e.mpd_set_i32(n, 42, p);
      const digits = e.mpd_to_sci(n, 0);
      eq(text(digits), '42');
      e.free(digits);
      e.mpd_del(n);
    });
    test('nanomodbus', () => eq(e.nmbs_crc_calc(put(p, '123456789'), 9, 0), 0x374b));
    test('nnabla_c_runtime', () => {
      put32(p, 3); put32(p + 4, q);
      put32(q, 2); put32(q + 4, 3); put32(q + 8, 4);
      eq(e.lmx_nnabla_calc_shape_size(p), 24);
    });
    test('nnom', () => {
      e.local_relu_q7(put(p, [127, 0, 255]), 3);
      same([...bytes(p, 3)], [127, 0, 0]);
    });
    test('ns_css', () => {
      eq(e.css__number_from_string(put(p, '1.5pt'), 5, 0, q), 1536);
      eq(u32(q), 3);
    });
    test('ns_dom', () => {
      eq(e.dom_string_create(put(p, 'д'), 2, q), 0);
      const s = u32(q);
      eq(e.dom_string_length(s), 1);
      eq(e.dom_string_byte_length(s), 2);
      e.dom_string_destroy(s);
    });
    test('ns_hubbub', () => {
      const type = 'text/html; charset=UTF-8';
      eq(e.hubbub_charset_parse_content(put(p, type), type.length), 106);
    });
    test('ns_nsbmp', () => {
      // The bitmap callback owns one 32-bit RGBA pixel in the scratch area.
      put32(p, callback('iii>i', () => t));
      put32(p + 4, callback('i>', () => {}));
      put32(p + 8, callback('i>i', addr => addr));
      const image = Buffer.from('424d3a000000000000003600000028000000010000000100000001001800' +
        '00000000040000000000000000000000000000000000000003020100', 'hex');
      eq(e.bmp_create(q, p), 0);
      eq(e.bmp_analyse(q, image.length, put(r, image)), 0);
      eq(e.bmp_decode(q), 0);
      same([...bytes(t, 3)], [1,2,3]);
      e.bmp_finalise(q);
    });
    test('ns_nsgif', () => {
      put32(p, callback('ii>i', () => t));
      put32(p + 4, callback('i>', () => {}));
      put32(p + 8, callback('i>i', addr => addr));
      eq(e.nsgif_create(p, 0, q), 0);
      const image = u32(q);
      eq(e.nsgif_data_scan(image, gif.length, put(r, gif)), 0);
      e.nsgif_data_complete(image);
      eq(e.nsgif_frame_decode(image, 0, q + 4), 0);
      eq(u32(q + 4), t);
      e.nsgif_destroy(image);
    });
    test('ns_parserutils', () => eq(e.parserutils_charset_mibenum_from_name(put(p, 'UTF-8'), 5), 106));
    test('ns_svgtiny', () => {
      const plot = e.svgtiny_create();
      const xml = '<svg width="16" height="16"><rect width="3" height="4"/></svg>';
      eq(e.svgtiny_parse(plot, put(p, xml), xml.length, put(q, 'test.svg'), 16, 16), 0);
      e.svgtiny_free(plot);
    });
    test('ns_wapcaplet', () => {
      eq(e.lwc_intern_string(put(p, 'ABC'), 3, q), 0);
      const value = u32(q);
      eq(e.lwc_string_tolower(value, q + 4), 0);
      eq(e.lwc_intern_string(put(p, 'abc'), 3, q + 8), 0);
      eq(u32(q + 4), u32(q + 8));
      e.lwc_string_destroy(value);
      e.lwc_string_destroy(u32(q + 4));
    });
    test('pcg', () => eq(e.pcg_rotr_32(0x12345678, 8) >>> 0, 0x78123456));
    test('pffft', () => {
      assert(e.pffft_is_valid_size(128, 0));
      assert(!e.pffft_is_valid_size(127, 0));
    });
    test('pid', () => {
      putf(p, 2); putf(p + 16, -10); putf(p + 20, 10); putf(p + 32, 1);
      e.PIDController_Init(p);
      eq(e.PIDController_Update(p, 3, 1), 4);
    });
    test('quadpack', () => {
      const f = callback('di>d', x => x * x);
      near(e.lmx_quadpack_G_K21(f, 0, 1, p, q, r, 0), 1 / 3);
    });
    test('quadrature_api', () => {
      const f = callback('d>d', x => x);
      near(e.c99_quad_dqk21(f, 0, 4, p, q, r), 8);
    });
    test('quiet', () => {
      const keys = e.quiet_profile_keys_str(put(p, '{"profile":{}}'), q);
      eq(u32(q), 1);
      eq(text(u32(keys)), 'profile');
      e.free(u32(keys)); e.free(keys);
    });
    test('rng', () => {
      e.lmx_rng_seed(p, 42n); e.lmx_rng_seed(q, 42n);
      const first = e.lmx_rng_next(p);
      eq(e.lmx_rng_next(q), first);
      assert(e.lmx_rng_next(p) !== first);
    });
    test('rtree', () => {
      const tree = e.rtree_new();
      assert(tree);
      put64(q, 1); put64(q + 8, 1);
      assert(e.rtree_insert(tree, p, q, r));
      eq(e.rtree_count(tree), 1);
      e.rtree_free(tree);
    });
    test('ryu', () => {
      e.d2s_buffered(1.25, p);
      eq(Number(text(p)), 1.25);
    });
    test('sgp4', () => {
      assert(e.isLeap(2000));
      assert(!e.isLeap(1900));
    });
    test('shapelib', () => eq(text(e.SHPTypeName(1)), 'Point'));
    test('sobol', () => eq(e.lmx_sobol_i4_bit_hi1(42), 6));
    test('softfloat', () => eq(e.f32_mul(0x40000000, 0x40400000), 0x40c00000));
    test('sparse_grid_hw', () => eq(e.lmx_sparse_i4_power(2, 5), 32));
    test('sqlite3', () => same(libs.sql('SELECT 6*7 AS value').rows, [['42']]));
    test('sqlite_vec', () => eq(e.vector_byte_size(223, 8), 32)); // Eight float32 elements.
    test('static_embeddings', () => {
      new Uint32Array(e.memory.buffer, p, 4).set([q, 4, 2, 2]);
      new Float32Array(e.memory.buffer, q, 4).set([1, 10, 3, 20]);
      put32(r + 4, 1);
      eq(e.lmx_static_embeddings_encode_ids(p, r, 2, 0, t, 2), 0);
      same([f32(t), f32(t + 4)], [2, 15]);
    });
    test('stc', () => {
      assert(e.utf8_valid_n(put(p, 'Б'), 2));
      eq(e.utf8_tolower(0x411), 0x431);
    });
    test('storage_flashdb', () => eq(e.fdb_calc_crc32(0, put(p, '123456789'), 9) >>> 0, 0xcbf43926));
    test('storage_heatshrink', () => {
      const enc = e.heatshrink_encoder_alloc(8, 4);
      assert(enc);
      bytes(p, 128).fill(42);
      eq(e.heatshrink_encoder_sink(enc, p, 128, q), 0);
      eq(u32(q), 128);
      eq(e.heatshrink_encoder_finish(enc), 1);
      eq(e.heatshrink_encoder_poll(enc, r, 1024, q), 0);
      const size = u32(q);
      assert(size > 0 && size < 128);
      e.heatshrink_encoder_free(enc);
      const dec = e.heatshrink_decoder_alloc(1024, 8, 4);
      assert(dec);
      eq(e.heatshrink_decoder_sink(dec, r, size, q), 0);
      eq(e.heatshrink_decoder_poll(dec, t, 1024, q), 0);
      eq(u32(q), 128);
      same(bytes(t, 128), bytes(p, 128));
      e.heatshrink_decoder_free(dec);
    });
    test('storage_littlefs', () => eq(~e.lfs_crc(-1, put(p, '123456789'), 9) >>> 0, 0xcbf43926));
    test('storage_spiffs', () => {
      const size = e.SPIFFS_buffer_bytes_for_filedescs(p, 1);
      assert(size > 0);
      eq(e.SPIFFS_buffer_bytes_for_filedescs(p, 4), size * 4);
    });
    test('storage_tinycbor', () => {
      e.cbor_encoder_init(p, q, 64, 0);
      eq(e.cbor_encode_uint(p, 42n), 0);
      same([...bytes(q, 2)], [24, 42]);
    });
    test('stroud', () => near(e.lmx_stroud_ball_unit_volume_nd(2), Math.PI));
    test('sys_cjson', () => {
      const item = e.cJSON_Parse(put(p, '42'));
      assert(item);
      eq(e.cJSON_GetNumberValue(item), 42);
      e.cJSON_Delete(item);
    });
    test('sys_jsmn', () => {
      e.jsmn_init(p);
      eq(e.jsmn_parse(p, put(q, '{"a":1}'), 7, r, 16), 3);
    });
    test('sys_libvterm', () => {
      const vt = e.vterm_new(24, 80);
      assert(vt);
      e.vterm_set_size(vt, 27, 96);
      e.vterm_get_size(vt, p, q);
      same([u32(p), u32(q)], [27, 96]);
      e.vterm_free(vt);
    });
    test('sys_lz4', () => {
      const n = e.LZ4_compress_default(put(p, 'ABABAB'), q, 6, 64);
      assert(n > 0);
      eq(e.LZ4_decompress_safe(q, r, n, 64), 6);
      eq(text(r), 'ABABAB');
    });
    test('sys_microtar', () => {
      eq(e.mtar_open(p, file('one.tar'), put(q, 'w')), 0);
      eq(e.mtar_write_file_header(p, put(q, 'hello'), 3), 0);
      eq(e.mtar_write_data(p, put(r, 'LMX'), 3), 0);
      eq(e.mtar_finalize(p), 0);
      eq(e.mtar_close(p), 0);
      const tar = readFileSync(join(dir, 'one.tar'));
      eq(tar.toString('ascii', 512, 515), 'LMX');
    });
    test('sys_miniz', () => eq(e.mz_crc32(0, put(p, '123456789'), 9) >>> 0, 0xcbf43926));
    test('sys_monocypher', () => {
      bytes(p, 8).fill(127);
      e.crypto_wipe(p, 8);
      assert(bytes(p, 8).every(x => x === 0));
    });
    test('tess2', () => {
      const tess = e.tessNewTess(0);
      assert(tess);
      new Float32Array(e.memory.buffer, p, 6).set([0, 0, 1, 0, 0, 1]);
      e.tessAddContour(tess, 2, p, 8, 3);
      assert(e.tessTesselate(tess, 0, 0, 3, 2, 0));
      eq(e.tessGetElementCount(tess), 1);
      e.tessDeleteTess(tess);
    });
    test('tinn', () => {
      e.xtbuild(p, 2, 3, 1);
      putf(q, 1);
      const pred = e.xtpredict(p, q);
      assert(pred && Number.isFinite(f32(pred)));
      e.xtfree(p);
    });
    test('tinyspline', () => {
      eq(e.ts_bspline_new(4, 2, 3, 1, p, q), 0);
      eq(e.ts_bspline_degree(p), 3);
      eq(e.ts_bspline_num_control_points(p), 4);
      e.ts_bspline_free(p);
    });
    test('tlsf', () => {
      const pool = e.tlsf_create_with_pool(p, 65536);
      assert(pool);
      const memory = e.tlsf_malloc(pool, 128);
      assert(memory >= p && memory + 128 <= q);
      e.tlsf_free(pool, memory);
      eq(e.tlsf_check(pool), 0);
      e.tlsf_destroy(pool);
    });
    test('tomfloat', () => {
      eq(e.mpf_init(p, 64), 0);
      eq(e.mpf_const_d(p, 42), 0);
      eq(e.mpf_cmp_d(p, 42, q), 0);
      eq(u32(q), 0);
      e.mpf_clear(p);
    });
    test('tommath', () => {
      eq(e.mp_init(p), 0);
      e.mp_set_i32(p, 21);
      eq(e.mp_add(p, p, p), 0);
      eq(e.mp_get_i32(p), 42);
      e.mp_clear(p);
    });
    test('unibreak', () => {
      eq(e.ub_get_next_char_utf8(put(p, 'я'), 2, q), 0x44f);
      eq(u32(q), 2);
    });
    test('wavelib', () => eq(e.factorial(5), 120));
    test('xls', () => {
      const out = e.transcode_utf16_to_utf8(put(p, [0x4f, 4]), 2);
      eq(text(out), 'я');
      e.free(out);
    });
    test('xlsxio_read', () => eq(e.XML_Char_icmp_ins(put(p, 'Cell'), put(q, 'cell')), 0));
    test('xxhash_modern', () => eq(e.LMXC99_XXH_XXH32(p, 0, 0) >>> 0, 0x02cc5d05));
    test('pcre2-8', () => {
      const re = e.pcre2_compile_8(put(p, '[0-9]+'), 6, 0, q, q + 4, 0);
      assert(re);
      const md = e.pcre2_match_data_create_8(2, 0);
      assert(md);
      eq(e.pcre2_match_8(re, put(r, 'abc42'), 5, 0, 0, md, 0), 1);
      e.pcre2_match_data_free_8(md);
      e.pcre2_code_free_8(re);
    });
    test('pcre2-posix', () => {
      eq(e.pcre2_regcomp(p, put(q, '[0-9]+'), 0), 0);
      eq(e.pcre2_regexec(p, put(r, 'abc42'), 1, t, 0), 0);
      same([u32(t), u32(t + 4)], [3, 5]);
      e.pcre2_regfree(p);
    });
    test('sharpyuv', () => {
      const matrix = e.SharpYuvGetConversionMatrix(0);
      assert(matrix);
      assert(u32(matrix) > 0 && u32(matrix) !== u32(e.SharpYuvGetConversionMatrix(3)));
    });
    let webp;
    test('webp', () => {
      const n = e.WebPEncodeLosslessRGBA(put(p, [0, 230, 128, 255]), 1, 1, 4, q);
      assert(n > 0);
      webp = Buffer.from(bytes(u32(q), n));
      eq(webp.toString('ascii', 8, 12), 'WEBP');
      e.WebPFree(u32(q));
    });
    test('webpdemux', () => {
      put32(p, put(q, webp)); put32(p + 4, webp.length);
      const demux = e.WebPDemuxInternal(p, 0, 0, 0x0107);
      assert(demux);
      eq(e.WebPDemuxGetFrame(demux, 1, r), 1);
      e.WebPDemuxReleaseIterator(r);
      e.WebPDemuxDelete(demux);
    });
    test('webpmux', () => {
      put32(p, put(q, webp)); put32(p + 4, webp.length);
      const mux = e.WebPMuxCreateInternal(p, 1, 0x0109);
      assert(mux);
      eq(e.WebPMuxGetCanvasSize(mux, r, t), 1);
      same([u32(r), u32(t)], [1, 1]);
      e.WebPMuxDelete(mux);
    });
    test('tiff', () => {
      e.TIFFReverseBits(put(p, [1, 2]), 2n);
      same([...bytes(p, 2)], [128, 64]);
    });
    test('z', () => {
      const input = new Uint8Array([1,2,3,4]);
      same(libs.decompress(libs.compress(input), input.length), input);
    });
    return [...passed].sort();
  } finally {
    e.free(p);
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const root = resolve(process.argv[2]);
  const {openLibraries} = await import(pathToFileURL(join(root, 'libraries.mjs')));
  const dir = mkdtempSync(join(tmpdir(), 'lmx-wasi-tests-'));
  try {
    const libs = await openLibraries({preopens: {'/tests': dir}});
    const passed = await checkCoverage(libs, dir);
    console.log('WASI: representative operations passed in ' + passed.length + ' archives');
    if (process.argv[3]) writeFileSync(process.argv[3], JSON.stringify(passed, null, 2) + '\n');
  } finally {
    rmSync(dir, {recursive: true, force: true});
  }
}
