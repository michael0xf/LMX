import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { highlightSource, isCLanguage } from "../../html/c-highlight.mjs";

const sha = value => createHash("sha256").update(value).digest("hex");
const vendor = new URL("../../html/vendor/prism-1.30.0/", import.meta.url);

function checked(source) {
  const spans = highlightSource(source);
  let offset = 0;
  for (const span of spans) {
    assert.equal(span.start, offset);
    assert.ok(Number.isInteger(span.end) && span.end > offset && span.end <= source.length);
    assert.match(span.kind, /^(name|type|keyword|function|number|string|comment|preprocessor|operator|punctuation)$/);
    offset = span.end;
  }
  assert.equal(offset, source.length);
  assert.equal(spans.map(span => source.slice(span.start, span.end)).join(""), source);
  return spans;
}

function kindAt(source, spans, spelling, skip = 0) {
  let position = -1;
  for (let i = 0; i <= skip; i++) position = source.indexOf(spelling, position + 1);
  assert.ok(position >= 0, spelling);
  return spans.find(span => span.start <= position && span.end > position)?.kind;
}

test("the local bundle contains exact Prism 1.30.0 core/clike/c bytes and MIT licence", () => {
  const manifest = JSON.parse(readFileSync(new URL("UPSTREAM.json", vendor), "utf8"));
  const bundle = readFileSync(new URL(manifest.bundle, vendor));
  assert.equal(manifest.version, "1.30.0");
  assert.equal(manifest.revision, "76dde18a575831c91491895193f56081ac08b0c5");
  assert.deepEqual(manifest.components, ["core", "clike", "c"]);
  assert.equal(sha(bundle), manifest.bundle_sha256);
  for (const source of manifest.embedded_sources) {
    const embedded = bundle.subarray(source.bundle_start, source.bundle_end);
    assert.equal(embedded.length, source.bytes);
    assert.equal(sha(embedded), source.sha256, source.path);
  }
  const license = readFileSync(new URL("LICENSE", vendor));
  assert.equal(sha(license), manifest.license.sha256);
  assert.match(license.toString(), /Copyright \(c\) 2012 Lea Verou/);
});

test("loading Prism does not touch the real DOM, globals or worker listeners", () => {
  const url = new URL("prism-c.mjs", vendor).href;
  const probe = `
    import assert from 'node:assert/strict';
    const original = { unrelated: true };
    globalThis.Prism = original;
    globalThis.window = { get document() { throw new Error('DOM accessed'); } };
    globalThis.self = { addEventListener() { throw new Error('Worker listener installed'); } };
    const { default: prism } = await import(${JSON.stringify(url)});
    assert.equal(globalThis.Prism, original);
    assert.equal(prism.manual, true);
    assert.equal(prism.disableWorkerMessageHandler, true);
    assert.ok(prism.languages.c && prism.languages.clike);
    assert.equal(prism.languages.javascript, undefined);
    assert.equal(prism.languages.markup, undefined);
  `;
  execFileSync(process.execPath, ["--input-type=module", "-e", probe], { stdio: "pipe" });
});

test("only the supported C labels use this adapter", () => {
  for (const label of ["c", "C", ".C", "h", ".H", "C99", " inc ", "INL"]) assert.ok(isCLanguage(label), label);
  for (const label of ["cpp", "c++", "javascript", "js", "lmx", "lm2", "clike", "in", "generic", "", null]) {
    assert.equal(isCLanguage(label), false, String(label));
  }
});

test("C scalar types, C99 restrict and ordinary keywords have separate categories", () => {
  const source = "static inline unsigned long count(uint32_t n, const char *restrict label) {\n"
    + "  if (n > 0x1.fp+2) return helper(n, 'x');\n  double value = .5e+2;\n}\n";
  const spans = checked(source);
  for (const value of ["unsigned", "long", "uint32_t", "char", "double"]) assert.equal(kindAt(source, spans, value), "type", value);
  for (const value of ["static", "inline", "const", "restrict", "if", "return"]) assert.equal(kindAt(source, spans, value), "keyword", value);
  for (const value of ["count", "helper"]) assert.equal(kindAt(source, spans, value), "function", value);
  for (const value of ["0x1.fp+2", ".5e+2"]) assert.equal(kindAt(source, spans, value), "number", value);
  assert.equal(kindAt(source, spans, "label"), "name");
  assert.equal(kindAt(source, spans, "'x'"), "string");
  assert.equal(kindAt(source, spans, "("), "punctuation");
});

test("macros retain nested strings, numbers, functions and multiline comments", () => {
  const source = '#include <stdint.h>\r\n#define SHIFT(v) ((v) << 2) \\\r\n'
    + '  /* note\r\n     int 42 */ + helper("<script>😀</script>")\r\n';
  const spans = checked(source);
  for (const value of ["#include", "#define"]) assert.equal(kindAt(source, spans, value), "preprocessor", value);
  assert.equal(kindAt(source, spans, "<stdint.h>"), "string");
  assert.equal(kindAt(source, spans, "SHIFT"), "function");
  assert.equal(kindAt(source, spans, "2)"), "number");
  assert.equal(kindAt(source, spans, "int 42"), "comment");
  assert.equal(kindAt(source, spans, "<script>"), "string");
});

test("comments and escaped literals shield source-looking contents", () => {
  const source = '/* return int f(123); */\nchar *s = "a\\\" int \\n 😀\\\\z"; char q = \'\\\'\'; // int 17\n';
  const spans = checked(source);
  assert.equal(kindAt(source, spans, "return"), "comment");
  assert.equal(kindAt(source, spans, "int", 1), "string");
  assert.equal(kindAt(source, spans, "int", 2), "comment");
  assert.equal(kindAt(source, spans, "😀"), "string");
});

test("type-name hints do not claim general typedef or name resolution", () => {
  const source = "struct Node; union Packet; enum Mode; size_t n; typedef int Custom; Custom x; ordinary_name();";
  const spans = checked(source);
  for (const value of ["Node", "Packet", "Mode", "size_t"]) assert.equal(kindAt(source, spans, value), "type", value);
  assert.equal(kindAt(source, spans, "Custom", 0), "name");
  assert.equal(kindAt(source, spans, "Custom", 1), "name");
});

test("wide C99 literal prefixes belong to the whole string or character token", () => {
  const source = '#define GREETING L"hello 😀"\r\nwchar_t *text = L"wide\\n"; wchar_t c = L\'x\';\r\n';
  const spans = checked(source);
  for (const spelling of ['L"hello 😀"', 'L"wide\\n"', "L'x'"]) {
    const position = source.indexOf(spelling);
    const span = spans.find(item => item.start <= position && item.end >= position + spelling.length);
    assert.equal(span?.kind, "string", spelling);
  }
});

test("all UTF-16 text and physical line endings survive incomplete C and empty input", () => {
  for (const source of ["", "\n", "\r\n\r\n", "\t\r\n\t", "name\rname\n", "/* unterminated\r\n😀",
    'char *s = "unterminated\r\nint x = 1;\r\n', '"😀\ud800\u00a0"\r\n', "#define X(a) a \\\r\n  + 1\r\n",
    "<img onerror=alert(1)>\0/* literal */"]) checked(source);
  assert.throws(() => highlightSource(null), TypeError);
});
