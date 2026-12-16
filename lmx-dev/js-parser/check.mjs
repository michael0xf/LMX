#!/usr/bin/env node
/** One JSON request: inspect syntax only, without name binding or execution. */
import { readFileSync } from "node:fs";
import { lex, parseSource, parseStream, LMXParseError } from "./index.mjs";

function issue(error, phase) {
  return {phase, message: error.message, line: error.line || 1, column: error.column || 1};
}

function topLevelTokenIndex(tokens, spelling) {
  let depth = 0;
  for (let index = 0; index < tokens.length; index += 1) {
    const token = tokens[index];
    if (token.text === "(" || token.text === "[" || token.text === "{") depth += 1;
    else if (token.text === ")" || token.text === "]" || token.text === "}") depth -= 1;
    else if (depth === 0 && token.text === spelling) return index;
  }
  return null;
}

/** Written ``Name :: DATA`` at statement top level (named signature spelling). */
function namedSignatureLine(tokens) {
  const separator = topLevelTokenIndex(tokens, "::");
  return separator === 1 && tokens.length >= 3
    && tokens[0].kind === "name" && tokens[1].text === "::";
}

function inspect(text, source) {
  let statements;
  const unsupported = [], errors = [];
  try { statements = parseSource(text, source); }
  catch (error) {
    if (!(error instanceof LMXParseError)) throw error;
    const row = issue(error, "source");
    const outsideSubset = /^[ \t]*---[ \t]*$/mu.test(text)
      || /^\.(?:[ \t]|\.|$)/mu.test(text)
      || /^[ \t]*#[^ \t#\r\n][^\r\n]*:/mu.test(text);
    if (/outside|unsupported/u.test(error.message) || outsideSubset) {
      if (outsideSubset) row.message += " (source form outside documentation-parser subset)";
      unsupported.push(row);
    }
    else errors.push(row);
    return {source, status: errors.length ? "invalid" : "unsupported", errors, unsupported};
  }
  let count = 0;
  function walk(nodes) {
    for (const node of nodes) {
      count += 1;
      if (namedSignatureLine(node.tokens)) {
        walk(node.children);
        continue;
      }
      try { parseStream(node.tokens, {sourceText: text}); }
      catch (error) {
        if (!(error instanceof LMXParseError)) throw error;
        const row = issue(error, "expression");
        // Arbitrary data is not necessarily an expression. Only unambiguous
        // spelling violations are language diagnostics at this stage.
        const at = node.tokens.findIndex(token => token.line === row.line && token.column === row.column);
        const token = node.tokens[at], next = node.tokens[at + 1];
        // An unqualified pointer TYPE may be passed as data, e.g. sizeof(@).
        // This syntax-only service has no receiving contract, so it cannot
        // decide that this bare TYPE token is a prefix operator missing input.
        const barePointerType = token?.text === "@" && (!next || [")", "]", ",", ";"].includes(next.text));
        if (/requires spaces|must adjoin|does not form a binary operator/u.test(error.message) && !barePointerType) errors.push(row);
        else unsupported.push(row);
      }
      walk(node.children);
    }
  }
  walk(statements);
  return {source, status: errors.length ? "invalid" : unsupported.length ? "partial" : "parsed",
    statements: count, tokens: lex(text, source).length, errors, unsupported};
}

try {
  const request = JSON.parse(readFileSync(0, "utf8"));
  if (!Array.isArray(request.sources)) throw new Error("sources must be an array");
  const results = request.sources.map(item => {
    if (typeof item.text !== "string" || typeof item.source !== "string")
      throw new Error("each source needs text and source strings");
    return inspect(item.text, item.source);
  });
  process.stdout.write(JSON.stringify({parser: "lmx-dev/js-parser", profile: "repair-2026-12-14",
    scope: "source structure and supported expression spelling; no name/type/runtime admission",
    results}) + "\n");
} catch (error) {
  process.stderr.write(error.message + "\n");
  process.exitCode = 2;
}
