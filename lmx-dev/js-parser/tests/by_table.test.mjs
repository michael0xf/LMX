import test from "node:test";
import assert from "node:assert/strict";
import { lex, parseExpression } from "../index.mjs";

// The grouping of a path and of the signs around it, by the table of operations (LMX_grammar: «To dereference the whole selected path, use `(S\p)@`»;
// LMX_semantics: the power binds, on its left, more tightly than unary `+`, `-` and `~`). The kernel's Reader reads the same.
const show = e => e.kind === "name" ? e.value : e.kind === "lexical_scope" ? "scope"
  : e.args.length === 1 && ["group", "computed_step"].includes(e.kind) ? show(e.args[0])
  : `${e.kind === "path" ? "path" : e.value}(${e.args.map(show).join(" ")})`;
const read = text => show(parseExpression(lex(text)));

for (const [text, tree] of [
  ["S\\p@", "path(S @(p))"], ["(S\\p)@", "@(path(S p))"], ["S\\p++", "++(path(S p))"], ["S\\p@\\q", "path(S @(p) q)"],
  ["\\f\\g", "path(scope f g)"], ["\\f@", "path(scope @(f))"], ["\\f++", "path(scope ++(f))"], ["@\\f", "@(path(scope f))"],
  ["p\\\\f", "path(p path(scope f))"], ["p\\@f", "path(p @(f))"], ["p\\@f++", "++(path(p @(f)))"], ["p\\-f\\g", "path(p -(path(f g)))"],
  ["!p ** f", "**(!(p) f)"], ["++p ** f", "**(++(p) f)"], ["-p ** f", "-(**(p f))"],
]) test(`${text} is ${tree}`, () => assert.equal(read(text), tree));

test("a sign that adjoins nothing is refused", () => {
  for (const text of ["a\\", "x@y", "p\\- f"]) assert.throws(() => read(text));
});
