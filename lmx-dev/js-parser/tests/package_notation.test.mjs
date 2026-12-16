import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { lex, scanHighlight } from "../lexer.mjs";
import { parseExpression } from "../expression.mjs";
import { parseSource } from "../source.mjs";
import { highlightSource } from "../highlight.mjs";

const expression = text => parseExpression(lex(text), { sourceText: text });
const spellings = tokens => tokens.map(token => token.text);
const foreignRoots = new Set(["c", "py"]);
const ordinaryRoots = ["obj", "custom_package", "archive2", "my_crypto", "Image",
  "_", "_private", "пакет", "𝒙٢", "image", "math", "net", "sys", "c", "py"];

test("dotted spelling does not depend on local declarations or package lookup", () => {
  const source = "Demo:\n    obj :int 1\n    custom_package :int 2\n    return: obj.field custom_package.item\n";
  const body = parseSource(source)[0].children;
  assert.equal(parseExpression(body[0].tokens, { sourceText: source }).value, "obj");
  assert.equal(parseExpression(body[1].tokens, { sourceText: source }).value, "custom_package");
  const returned = parseExpression(body[2].tokens, { sourceText: source });
  assert.deepEqual(returned.args.map(item => item.value), ["obj.field", "custom_package.item"]);
});

test("user-defined package roots share the same first-dot spelling", () => {
  const source = "archive2.special\\entry(input)";
  assert.deepEqual(spellings(lex(source)), ["archive2.special", "\\", "entry", "(", "input", ")"], source);
  assert.equal(expression("import: archive2.*").args[0].value, "archive2.*");
});

test("any ordinary identifier accepts one opening dot and an explicit import family", () => {
  for (const root of ordinaryRoots) {
    const source = `${root}.library\\field`;
    assert.deepEqual(spellings(lex(source)), [`${root}.library`, "\\", "field"], root);
    const path = expression(source);
    assert.equal(path.kind, "path", root);
    assert.equal(path.value, "\\", root);
    assert.deepEqual(path.args.map(step => step.value), [`${root}.library`, "field"], root);
    const imported = expression(`import: ${root}.*`);
    assert.equal(imported.kind, "frame", root);
    assert.equal(imported.value, "import", root);
    assert.equal(imported.args[0].value, `${root}.*`, root);
  }
});

test("subsequent native steps use backslashes and the initial dot must adjoin its names", () => {
  for (const root of ordinaryRoots.filter(root => !foreignRoots.has(root))) {
    assert.throws(() => lex(`${root}.library.field`), /unexpected dot/u, root);
    assert.throws(() => lex(`${root}.library.поле`), /unexpected dot/u, root);
    assert.throws(() => expression(`${root}.library->field`), undefined, root);
  }
  for (const source of [
    "item . field", "item. field", "image .field", "image. field", "пакет .поле",
  ]) assert.throws(() => lex(source), /unexpected dot/u, source);
  for (const root of ordinaryRoots) {
    const local = expression(`${root}\\layers`);
    assert.deepEqual(local.args.map(step => step.value), [root, "layers"], root);
  }
});

test("foreign member chains keep their existing atom spelling and source positions", () => {
  const source = "c.item->length c.item.length py.a.b c.sizeof(@)";
  assert.deepEqual(spellings(lex(source)).slice(0, 4),
    ["c.item->length", "c.item.length", "py.a.b", "c.sizeof"]);
  const tokens = lex("\n  image.tjpgdec\\JDEC", "package.lm3");
  assert.deepEqual(tokens.map(({ text, line, column, start, end }) => [text, line, column, start, end]), [
    ["image.tjpgdec", 2, 3, 3, 16], ["\\", 2, 16, 16, 17], ["JDEC", 2, 17, 17, 21],
  ]);
});

test("package types and calls preserve the complete written native path", () => {
  const declaration = expression(String.raw`decoder :image.tjpgdec\JDEC`);
  assert.equal(declaration.kind, "declaration");
  assert.equal(declaration.value, "decoder");
  assert.equal(declaration.args[0].value, String.raw`image.tjpgdec\JDEC`);
  const call = expression(String.raw`crypto.monocypher\crypto_aead_lock(@data)`);
  assert.equal(call.kind, "call");
  assert.equal(call.args[0].kind, "path");
  assert.deepEqual(call.args[0].args.map(step => step.value),
    ["crypto.monocypher", "crypto_aead_lock"]);
});

test("dotted name highlighting covers exact source and keeps native path separators", () => {
  for (const root of ordinaryRoots) {
    const source = `${root}.library\\field(value)`;
    const spans = highlightSource(source);
    assert.equal(spans.map(({ start, end }) => source.slice(start, end)).join(""), source, root);
    const classified = spans.map(span => [source.slice(span.start, span.end), span.kind]);
    assert.deepEqual(classified.slice(0, 3), [
      [`${root}.library`, foreignRoots.has(root) ? "door" : "name"],
      ["\\", "punctuation"], ["field", "call"],
    ], root);
    const significant = scanHighlight(source).filter(span => span.kind !== "plain");
    assert.deepEqual(significant.map(({ start, end }) => source.slice(start, end)), spellings(lex(source)), root);
  }
  for (const source of ["пакет.поле", "𝒙٢.𝒚٣", "c.fooЖ", "py.поле"]) {
    assert.deepEqual(spellings(lex(source)), [source]);
    assert.deepEqual(scanHighlight(source), [{ start: 0, end: source.length,
      kind: /^(?:c|py)\./u.test(source) ? "door" : "name" }]);
  }
});

test("the shipped JPEG lm3 example passes the source-only syntax frontend", () => {
  const source = "docs/core_catalog/examples/more_systems_jpeg_blocks.lm3";
  const text = readFileSync(new URL(`../../../${source}`, import.meta.url), "utf8");
  const response = JSON.parse(execFileSync(process.execPath,
    [fileURLToPath(new URL("../check.mjs", import.meta.url))], {
      input: JSON.stringify({ sources: [{ source, text }] }), encoding: "utf8",
    }));
  assert.equal(response.results.length, 1);
  assert.equal(response.results[0].status, "parsed", JSON.stringify(response.results[0]));
  assert.deepEqual(response.results[0].errors, []);
  assert.deepEqual(response.results[0].unsupported, []);
});
