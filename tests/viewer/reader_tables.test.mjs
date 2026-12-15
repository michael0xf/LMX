import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { runInNewContext } from "node:vm";

const require = createRequire(import.meta.url);
const markdownit = require("../../html/vendor/markdown-it.min.js");
const reader = readFileSync(new URL("../../html/reader.js", import.meta.url), "utf8");
const begin = reader.indexOf("  function installBorderedTables(parser) {");
const end = reader.indexOf("\n  const md =", begin);
assert.ok(begin >= 0 && end > begin, "Reader exposes its Markdown table extension");
function render(source, extension = true) {
  const parser = markdownit({ html: false });
  if (extension) runInNewContext(reader.slice(begin, end) + "\ninstallBorderedTables(parser);", { parser });
  return parser.render(source);
}

test("bordered API-comment tables hide decoration but retain real columns and alignment", () => {
  const source = "|------|-------|\n| Name | Value |\n|:-----|------:|\n| first | 42 |\n|------|-------|\n";
  const actual = render(source);
  assert.equal((actual.match(/<table>/g) || []).length, 1);
  assert.equal((actual.match(/<tr>/g) || []).length, 2);
  assert.match(actual, /<th style="text-align:left">Name<\/th>/);
  assert.match(actual, /<td style="text-align:right">42<\/td>/);
  assert.doesNotMatch(actual, /------/);
});

test("one-column and nested bordered tables keep all data rows", () => {
  const source = "- Example\n\n  |-----|\n  | Mode |\n  |-----|\n  | capture |\n  | playback |\n  |-----|\n";
  const actual = render(source);
  assert.match(actual, /<ul>/);
  assert.match(actual, /<td>capture<\/td>/);
  assert.match(actual, /<td>playback<\/td>/);
  assert.equal((actual.match(/<tr>/g) || []).length, 3);
  assert.doesNotMatch(actual, /-----/);
});

test("ordinary tables, isolated separators, code and nonmatching borders remain unchanged", () => {
  for (const source of [
    "| Name | Value |\n|---|---|\n|---|---|\n",
    "Literal separator:\n\n|-----|-----|\n\n| Name | Value |\n|---|---|\n| a | b |\n",
    "```text\n|-----|\n| Name |\n|-----|\n| value |\n|-----|\n```\n",
    "    |-----|\n    | Name |\n    |-----|\n",
    "|-----|-----|-----|\n| Name | Value |\n|---|---|\n| a | b |\n",
  ]) assert.equal(render(source), render(source, false), source);
});

test("the real miniaudio EN/RU backend and configuration tables contain no printed borders", () => {
  for (const suffix of ["", ".ru"]) {
    const source = readFileSync(new URL(`../../docs/core_catalog/bindings/help/media_miniaudio${suffix}.md`, import.meta.url), "utf8");
    const plain = render(source, false);
    const actual = render(source);
    assert.match(plain, /<p>\|[-|: ]+\|<\/p>/, "Regression fixture has native-comment borders");
    assert.doesNotMatch(actual, /<p>\|[-|: ]+\|<\/p>/);
    assert.doesNotMatch(actual, /<td>:?-{3,}:?<\/td>/);
    assert.equal((actual.match(/<table>/g) || []).length, (plain.match(/<table>/g) || []).length);
    for (const value of ["ma_backend_wasapi", "ma_thread_priority_normal", "ma_ios_session_category_ambient", "ma_device_type_capture"]) assert.ok(actual.includes(value), value);
  }
});
