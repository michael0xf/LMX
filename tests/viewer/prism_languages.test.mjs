import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { highlightSource, normalizeLanguage, isPrismLanguage, isCLanguage } from "../../html/c-highlight.mjs";
import { languageAliases } from "../../html/code-languages.mjs";
import { comparisonCases, aliasCases, loadComparisonCase } from "./language_cases.mjs";

const vendor = new URL("../../html/vendor/prism-1.30.0/", import.meta.url);
const manifest = JSON.parse(readFileSync(new URL("LANGUAGES.json", vendor), "utf8"));
const sha = bytes => createHash("sha256").update(bytes).digest("hex");
const roles = /^(name|type|keyword|function|number|string|comment|preprocessor|operator|punctuation|constant)$/;

function checked(source, language) {
  const spans = highlightSource(source, language);
  let offset = 0;
  for (const span of spans) {
    assert.equal(span.start, offset, language + ": contiguous source ranges");
    assert.ok(Number.isInteger(span.end) && span.end > offset && span.end <= source.length, language);
    assert.match(span.kind, roles);
    offset = span.end;
  }
  assert.equal(offset, source.length, language + ": complete source coverage");
  assert.equal(spans.map(span => source.slice(span.start, span.end)).join(""), source);
  return spans;
}

function kindAt(source, spans, text, occurrence = 0) {
  let position = -1;
  for (let index = 0; index <= occurrence; index++) position = source.indexOf(text, position + 1);
  assert.ok(position >= 0, "Probe is present: " + text);
  return spans.find(span => span.start <= position && span.end > position)?.kind;
}

test("all comparison grammars are unmodified official Prism 1.30.0 bytes in dependency order", () => {
  const bytes = readFileSync(new URL(manifest.bundle, vendor));
  assert.equal(manifest.version, "1.30.0");
  assert.equal(manifest.revision, "76dde18a575831c91491895193f56081ac08b0c5");
  assert.equal(bytes.length, manifest.bundle_bytes);
  assert.equal(sha(bytes), manifest.bundle_sha256);
  assert.equal(manifest.components.length, 20);
  assert.equal(manifest.languages.length, 18);
  assert.deepEqual([...manifest.languages].sort(), Object.keys(languageAliases).sort());
  for (const [index, component] of manifest.components.entries()) {
    const item = manifest.embedded_sources[index];
    assert.equal(item.path, `components/prism-${component}.min.js`);
    assert.equal(item.url, `https://raw.githubusercontent.com/PrismJS/prism/v1.30.0/${item.path}`);
    const embedded = bytes.subarray(item.bundle_start, item.bundle_end);
    assert.equal(embedded.length, item.bytes, component);
    assert.equal(sha(embedded), item.sha256, component);
    const required = [manifest.dependencies[component]?.require || []].flat();
    for (const dependency of required) assert.ok(manifest.components.slice(0, index).includes(dependency), component + " requires " + dependency);
  }
  const previous = JSON.parse(readFileSync(new URL("UPSTREAM.json", vendor), "utf8"));
  for (const source of previous.embedded_sources) {
    assert.equal(manifest.embedded_sources.find(item => item.path === source.path).sha256, source.sha256,
      "The C/C++ grammar inputs are preserved");
  }
  assert.equal(sha(readFileSync(new URL("LICENSE", vendor))), manifest.license.sha256);
});

test("the full local bundle does not touch the real DOM, global Prism or worker listeners", () => {
  const url = new URL(manifest.bundle, vendor).href;
  execFileSync(process.execPath, ["--input-type=module", "-e", `
    import assert from 'node:assert/strict';
    const original = { unrelated: true };
    globalThis.Prism = original;
    globalThis.window = { get document() { throw new Error('Real DOM accessed'); } };
    globalThis.self = { addEventListener() { throw new Error('Worker listener installed'); } };
    const { default: prism } = await import(${JSON.stringify(url)});
    assert.equal(globalThis.Prism, original);
    assert.equal(prism.manual, true);
    assert.equal(prism.disableWorkerMessageHandler, true);
    for (const name of ${JSON.stringify(manifest.languages)}) assert.ok(prism.languages[name], name);
    assert.equal(prism.languages.markup, undefined);
  `], { stdio: "pipe" });
});

test("fence labels and actual comparison file extensions map unambiguously", () => {
  for (const [canonical, labels] of Object.entries(languageAliases)) {
    for (const label of labels) {
      for (const spelling of [label, label.toUpperCase(), "." + label, " " + label + " "]) {
        assert.equal(normalizeLanguage(spelling), canonical, spelling);
        assert.ok(isPrismLanguage(spelling), spelling);
        assert.equal(isCLanguage(spelling), canonical === "c" || canonical === "cpp", spelling);
      }
    }
  }
  for (const [extension, canonical] of Object.entries({
    cs: "csharp", go: "go", java: "java", py: "python", ts: "typescript", js: "javascript", mjs: "javascript",
    rs: "rust", hs: "haskell", scala: "scala", erl: "erlang", lisp: "lisp", jl: "julia", pl: "perl", pm: "perl",
    c: "c", h: "c", cpp: "cpp", json: "json",
  })) assert.equal(normalizeLanguage(extension), canonical, "Actual linked raw extension: " + extension);
  for (const unsupported of ["", "text", "plaintext", "unparsed", "unknownLanguage", "lmx", "lm1", "lm2", "lm3", "jsx", "tsx", null]) {
    assert.equal(normalizeLanguage(unsupported), null, String(unsupported));
    assert.equal(isPrismLanguage(unsupported), false);
  }
});

const samples = {
  bash: { source: '#!/bin/sh\n# note\nsay() { printf "%s\\n" 42; }\n', probes: [["#!/bin/sh", "preprocessor"], ["note", "comment"], ["say", "function"], ["printf", "function"], ['"%s', "string"], ["42", "number"]] },
  c: { source: 'int next(void) { return 42; } // note\n', probes: [["int", "type"], ["next", "function"], ["return", "keyword"], ["42", "number"], ["note", "comment"]] },
  cpp: { source: 'class Counter {}; bool next() { return true; }\n', probes: [["class", "keyword"], ["Counter", "type"], ["bool", "type"], ["next", "function"], ["true", "constant"]] },
  csharp: { source: 'class Counter { public int Next() { return 42; } } // note\n', probes: [["class", "keyword"], ["Counter", "type"], ["int", "type"], ["Next", "function"], ["42", "number"], ["note", "comment"]] },
  ebnf: { source: 'number = "0" | "1" ; (* note *)\n', probes: [["number", "keyword"], ['"0"', "string"], ["|", "operator"], ["note", "comment"]] },
  erlang: { source: '-module(counter).\nnext(N) -> N + 42. % note\n', probes: [["next", "function"], ["42", "number"], ["note", "comment"]] },
  go: { source: 'func next(n int) string { return "x" } // note\n', probes: [["func", "keyword"], ["next", "function"], ["int", "type"], ["string", "type"], ['"x"', "string"], ["note", "comment"]] },
  haskell: { source: 'next :: Int -> Int\nnext n = n + 42\nmessage = "x" -- note\n', probes: [["next n", "function"], ["Int", "type"], ["42", "number"], ['"x"', "string"], ["note", "comment"]] },
  java: { source: 'class Counter { int next() { return 42; } } // note\n', probes: [["class", "keyword"], ["Counter", "type"], ["int", "type"], ["next", "function"], ["42", "number"], ["note", "comment"]] },
  javascript: { source: 'const next = (n) => helper(n, 42); const s = `x${next(1)}`; // note\n', probes: [["const", "keyword"], ["helper", "function"], ["42", "number"], ["`x", "string"], ["note", "comment"]] },
  json: { source: '{ "name": "x", "n": 42, "active": true }\n', probes: [['"name"', "name"], ['"x"', "string"], ["42", "number"], ["true", "constant"]] },
  julia: { source: 'struct Counter\nvalue::Int\nend\nfunction next(n::Int)\nreturn n + 42\nend\nmessage = "x" # note\n', probes: [["struct", "keyword"], ["Counter", "type"], ["Int", "type"], ["next", "function"], ["42", "number"], ['"x"', "string"], ["note", "comment"]] },
  lisp: { source: '(defclass counter () ())\n(defgeneric next (value))\n(defun emit () (format t "~a" 42)) ; note\n', probes: [["defclass", "keyword"], ["counter", "type"], ["defgeneric", "keyword"], ["next", "function"], ["emit", "function"], ['"~a"', "string"], ["42", "number"], ["note", "comment"]] },
  perl: { source: 'sub next { return 42; }\nmy $s = "x"; # note\n', probes: [["sub", "keyword"], ["next", "function"], ["42", "number"], ['"x"', "string"], ["note", "comment"]] },
  python: { source: 'def next_value(n: int) -> str:\n    return helper(n, 42)\n# note\n', probes: [["def", "keyword"], ["next_value", "function"], ["int", "type"], ["str", "type"], ["helper", "function"], ["42", "number"], ["note", "comment"]] },
  rust: { source: 'fn next(n: i32) -> bool { println!("x {}", n); true } // note\n', probes: [["fn", "keyword"], ["next", "function"], ["i32", "type"], ["bool", "type"], ["println!", "function"], ['"x', "string"], ["note", "comment"]] },
  scala: { source: 'class Counter { def next(n: Int): String = "x" } // note\n', probes: [["class", "keyword"], ["Counter", "type"], ["next", "function"], ["Int", "type"], ["String", "type"], ['"x"', "string"], ["note", "comment"]] },
  typescript: { source: 'function next(n: number): string { console.log(n); return "x"; } // note\n', probes: [["function", "keyword"], ["next", "function"], ["number", "type"], ["string", "type"], ["console", "name"], ["log", "function"], ['"x"', "string"], ["note", "comment"]] },
};

for (const [language, { source, probes }] of Object.entries(samples)) {
  test(language + " maps its lexical roles to the shared semantic palette", () => {
    const spans = checked(source, language);
    for (const [text, kind] of probes) assert.equal(kindAt(source, spans, text), kind, language + ": " + text);
  });
}

test("every grammar preserves Unicode, CRLF, final newlines and incomplete input", () => {
  for (const language of Object.keys(languageAliases)) {
    for (const source of ["", "\n", "\r\n\r\n", "\t\r\n\t", "😀\ud800\u00a0\0\r\n", '"<script>not executed</script>"\r\n', "unterminated(/*\n'\"", samples[language].source.replace(/\n/g, "\r\n")]) {
      checked(source, language);
    }
  }
});

test("real comparison blocks cover every bundled language and retain their exact source", async () => {
  assert.deepEqual([...new Set(comparisonCases.map(item => item.language))].sort(), Object.keys(languageAliases).sort());
  for (const example of [...comparisonCases, ...aliasCases]) {
    const loaded = await loadComparisonCase(example);
    assert.equal(normalizeLanguage(loaded.label), loaded.language, loaded.path);
    const spans = checked(loaded.text, loaded.label);
    if (comparisonCases.includes(example)) {
      assert.ok(spans.some(span => span.kind !== "name"), loaded.path + ": grammar recognizes actual source tokens");
    }
  }
});

test("C and C++ use separate grammars and share only the semantic role palette", () => {
  const source = 'class Counter final {}; const char *s = R"tag(a\n b)tag";';
  const c = checked(source, "c"), cpp = checked(source, "cpp");
  assert.equal(kindAt(source, c, "class"), "name");
  assert.equal(kindAt(source, cpp, "class"), "keyword");
  assert.equal(kindAt(source, c, 'R"'), "name");
  assert.equal(kindAt(source, cpp, 'R"'), "string");
  for (const language of ["c", "c99", ".c", ".h"]) assert.equal(normalizeLanguage(language), "c");
  for (const language of ["cpp", "c++", ".cpp", ".hpp"]) assert.equal(normalizeLanguage(language), "cpp");
});

test("literal text and unsupported labels are never guessed to be C or another language", () => {
  const source = '<img src=x onerror="execute()">\r\nint class return 42\r\n';
  for (const language of ["text", "unparsed", "unknown", "lmx", "lm2", "jsx", "tsx", null]) {
    const spans = checked(source, language);
    assert.deepEqual(spans, [{ start: 0, end: source.length, kind: "name" }]);
  }
});

test("built-in calls, objects and constructors do not all become types", () => {
  for (const [language, source, names] of [
    ["python", "result = len(items) + helper(1)", ["len", "helper"]],
    ["go", "items = append(items, 1)", ["append"]],
    ["haskell", "result = map next values", ["map"]],
    ["bash", "printf '%s' value", ["printf"]],
  ]) {
    const spans = checked(source, language);
    for (const name of names) assert.equal(kindAt(source, spans, name), "function", language + ": " + name);
  }
  const source = "console.log(1); const x = ordinary_t;";
  const spans = checked(source, "typescript");
  assert.equal(kindAt(source, spans, "console"), "name");
  assert.equal(kindAt(source, spans, "ordinary_t"), "name");
  const haskell = "value = Just 42";
  assert.equal(kindAt(haskell, checked(haskell, "haskell"), "Just"), "constant");
  const signature = "answer :: Int\nanswer = 42";
  assert.equal(kindAt(signature, checked(signature, "haskell"), "answer"), "name");
});

test("explicit booleans and null literals share a constant role without absorbing unrelated names", () => {
  for (const [language, source, values] of [
    ["cpp", "true false nullptr", ["true", "false", "nullptr"]],
    ["python", "True False None", ["True", "False", "None"]],
    ["javascript", "true false null undefined", ["true", "false", "null"]],
    ["typescript", "true false null undefined", ["true", "false", "null"]],
    ["java", "true false null", ["true", "false", "null"]],
    ["csharp", "true false null", ["true", "false", "null"]],
    ["scala", "true false null", ["true", "false", "null"]],
    ["json", "[true, false, null]", ["true", "false", "null"]],
    ["go", "true false nil _", ["true", "false", "nil"]],
    ["rust", "true false", ["true", "false"]],
    ["lisp", "(list nil t)", ["nil", "t)"]],
  ]) {
    const spans = checked(source, language);
    for (const value of values) assert.equal(kindAt(source, spans, value), "constant", language + ": " + value);
  }
  for (const language of ["javascript", "typescript"]) {
    assert.equal(kindAt("undefined", checked("undefined", language), "undefined"), "name");
  }
  assert.equal(kindAt("_", checked("_", "go"), "_"), "name");
  const shell = "true; false; echo $PATH";
  const spans = checked(shell, "bash");
  for (const name of ["true", "false"]) assert.equal(kindAt(shell, spans, name), "function", name);
  assert.equal(kindAt(shell, spans, "$PATH"), "name");
});
