import test from "node:test";
import assert from "node:assert/strict";
import { lex, parseExpression, parseStream, parseSource, highlightSource } from "../index.mjs";

const expression = (text, options = {}) => parseExpression(lex(text), {sourceText: text, ...options});
const stream = text => parseStream(lex(text), {sourceText: text});

test("single declarations differ from three ordinary stream atoms", () => {
  const node = expression("i :int 5");
  assert.equal(node.kind, "declaration");
  assert.equal(node.value, "i");
  assert.equal(node.args[0].value, "int");
  assert.equal(node.args[1].value, "5");
  assert.equal(stream("a T b").length, 3);
  assert.equal(expression("a :T b").kind, "declaration");
  assert.equal(expression("arg :T").args.length, 1);
  assert.equal(expression("int: a := 1, b := 2").kind, "frame");
});

test("explicit initializer grouping preserves its complete value", () => {
  const node = expression("a :int (x + y)");
  assert.equal(node.args[1].kind, "group");
  assert.equal(node.args[1].args[0].value, "+");
});

test("unary attachment and binary spaces are significant", () => {
  assert.equal(expression("-x").kind, "unary");
  assert.equal(expression("x - y").kind, "binary");
  assert.equal(expression("value <<< count").value, "<<<");
  for (const text of ["x-y", "x- y", "x -y", "- x", "@ x", "x ++"])
    assert.throws(() => expression(text));
});

test("address then dereference follows the author's two identities", () => {
  for (const text of ["@ptr@", "@int_value@"]) {
    const node = expression(text);
    assert.equal(node.kind, "postfix");
    assert.equal(node.value, "@");
    assert.equal(node.args[0].kind, "unary");
    assert.equal(node.args[0].value, "@");
  }
  assert.throws(() => expression("()@()"));
});

test("a whole mixed path remains one structure with a computed pointer step", () => {
  const call = expression("light\\(choose(type(pixel)))\\white()");
  assert.equal(call.kind, "call");
  const path = call.args[0];
  assert.equal(path.kind, "path");
  assert.equal(path.value, "\\");
  assert.equal(path.args.length, 3);
  assert.equal(path.args[1].kind, "computed_step");
  assert.equal(path.args[1].value, "pointer");
  assert.equal(path.args[1].args[0].args[0].value, "choose");
  assert.throws(() => expression("S\\ field"));
});

test("leading lexical path differs from postfix dereference", () => {
  const path = expression("\\state");
  assert.equal(path.args[0].kind, "lexical_scope");
  assert.equal(expression("ptr@\\field").args[0].kind, "postfix");
});

test("occurrence selectors retain their full written head", () => {
  const node = expression("S\\(i + 1)name\\value");
  assert.equal(node.args[1].kind, "occurrence");
  assert.equal(node.args[1].value, "(i + 1)name");
  assert.equal(expression("(2)name").kind, "occurrence");
});

test("computed type spelling is retained without expression placeholders", () => {
  const node = expression("a :[e + 1]\\(i + 2)@(j + 1) value");
  assert.equal(node.args[0].value, "[e + 1]\\(i + 2)@(j + 1)");
  assert.ok(node.args[0].written.length);
});

test("a square suffix after a name takes one element; a call of that element stays", () => {
  const node = expression("table[i + 1]");
  assert.equal(node.kind, "element");
  assert.equal(node.args.length, 2);
  assert.equal(node.args[0].kind, "name");
  assert.equal(node.args[1].kind, "binary");
  const called = expression("table[i](x)");
  assert.equal(called.kind, "call");
  assert.equal(called.args[0].kind, "element");
  assert.equal(expression("callable(one)").args.length, 2);
  assert.throws(() => expression("callable[a b]"));
});

test("registered exact operators have explicit prefix, suffix and binary forms", () => {
  const name = String.fromCharCode(96) + "op" + String.fromCharCode(96);
  const operators = {[name]: ["prefix", "suffix", "binary"]};
  assert.equal(expression(name + "x", {operators}).kind, "unary");
  assert.equal(expression("x" + name, {operators}).kind, "postfix");
  assert.equal(expression("x " + name + " y", {operators}).kind, "binary");
  const binaryOnly = {[name]: "binary"};
  const grouped = expression("1 + 2 " + name + " 3", {operators: binaryOnly});
  assert.equal(grouped.args[1].value, name);
});

test("operator template sides select adjacency independently of argument names", () => {
  const name = String.fromCharCode(96) + "op" + String.fromCharCode(96);
  assert.equal(expression(name + "x", {operators: {[name]: {template: {left: 0, right: 1}}}}).kind, "unary");
  assert.equal(expression("x" + name, {operators: {[name]: {left: 1, right: 0}}}).kind, "postfix");
  assert.equal(expression("x " + name + " y", {operators: {[name]: {left: 1, right: 1}}}).kind, "binary");
  assert.throws(() => expression("x " + name + " y", {operators: {[name]: {left: 0, right: 0}}}), /template/u);
});

test("depth is retained in a structure headed dot", () => {
  const node = expression("a .(d + 1)+ b");
  assert.equal(node.kind, "depth_operation");
  assert.equal(node.value, ".");
  assert.equal(node.args[0].value, "+");
  assert.equal(node.args[1].value, "+");
});

test("service names and dispatch use ordinary source lookup", () => {
  assert.equal(expression("sys.operators").kind, "name");
  const node = expression("dispatch(methods, code, args)");
  assert.equal(node.kind, "call");
  assert.equal(node.args.length, 4);
});

test("source nesting and highlighting preserve actual source characters", () => {
  const text = "Demo:\n    a :int 5\n    int: b := 1, c := 2\n";
  const source = parseSource(text);
  assert.equal(source.length, 1);
  assert.equal(source[0].children.length, 2);
  const spans = highlightSource(text);
  assert.equal(spans.map(s => text.slice(s.start, s.end)).join(""), text);
  assert.ok(!spans.some(s => s.kind === "head" && text.slice(s.start, s.end) === "a"));
});


test("power assignment has one token and assignment precedence", () => {
  const text = "a **= b ** 2";
  assert.deepEqual(lex(text).map(token => token.text), ["a", "**=", "b", "**", "2"]);
  const tree = expression(text);
  assert.equal(tree.value, "**=");
  assert.equal(tree.args[1].value, "**");
  assert.equal(expression("a += b **= 2").args[1].value, "**=");
  assert.equal(highlightSource(text).find(span => span.start === 2).end, 5);
});

test("power stays right associative and stronger than a leading sign", () => {
  const signed = expression("-2 ** 2");
  assert.equal(signed.kind, "unary");
  assert.equal(signed.args[0].value, "**");
  assert.equal(expression("2 ** 3 ** 4").args[1].value, "**");
  assert.equal(expression("2 ** -2").args[1].value, "-");
});

test("type@ remains the pointer-chain type operation", () => {
  assert.equal(expression("type@(ptr)").args[0].value, "type@");
});

test("conditional separators do not become single declarations", () => {
  const node = expression("ready ? a + b : c");
  assert.equal(node.kind, "conditional");
  assert.equal(node.args[1].value, "+");
  assert.equal(node.args[2].value, "c");
});

test("lexical scope may be passed or addressed without a following field", () => {
  assert.equal(expression('\\').kind, "lexical_scope");
  assert.equal(expression('@\\').args[0].kind, "lexical_scope");
  assert.equal(expression('currentCall(\\)').args[1].kind, "lexical_scope");
});


test("structural type heads and return descriptions remain source data", () => {
  assert.equal(expression("@: first := @remember, second := @accumulate").kind, "frame");
  assert.equal(expression("return: @").args[0].kind, "type_form");
  assert.equal(expression("[n + 1]int: a b").value, "[n + 1]int");
  assert.equal(expression("type(x): arg").value, "type(x)");
});


test("signed stream items and cast type data do not imply a binary operation", () => {
  assert.equal(stream("a -b").length, 2);
  assert.equal(stream("a -b")[1].kind, "unary");
  assert.throws(() => expression("a -b"));
  assert.equal(expression("cast: (size_t) -1").kind, "cast");
  assert.equal(expression("cast: (@) wide").value, "@");
});

test("matrix operation remains distinct from adjacent element taking", () => {
  assert.equal(expression("arr0 [+] arr1").kind, "matrix_operation");
  assert.equal(expression("matrix [*] vector").value, "[*]");
  assert.equal(expression("[-]A").value, "[-]");
  assert.throws(() => expression("[-] A"), /must adjoin/u);
  assert.equal(expression("callable[one]").kind, "element");
});
