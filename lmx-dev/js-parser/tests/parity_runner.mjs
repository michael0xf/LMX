// JSONL transport for differential tests. This module runs the parser only.
import { createInterface } from 'node:readline';
import {
  lex, sourceComments, parseSource, parseExpression, splitTopLevel, readNumber,
} from '../index.mjs';

function reviveNumber(_key, value) {
  if (value && typeof value === 'object' && typeof value.floating === 'boolean'
      && typeof value.spelling === 'string' && typeof value.value === 'string') {
    return { ...value, value: BigInt(value.value) };
  }
  return value;
}

function run(request) {
  switch (request.op) {
    case 'lex': {
      if (!request.comments) return lex(request.text, request.source);
      const comments = [];
      const tokens = lex(request.text, request.source, { comments });
      return { tokens, comments };
    }
    case 'source_comments': return sourceComments(request.text, request.source);
    case 'parse_source': return parseSource(request.text, request.source);
    case 'parse_expression': return parseExpression(request.tokens);
    case 'split_top_level': return splitTopLevel(request.tokens, new Set(request.separators));
    case 'read_number': return readNumber(request.spelling);
    default: throw new Error(`Unknown parity operation: ${request.op}`);
  }
}

const lines = createInterface({ input: process.stdin, crlfDelay: Infinity });
for await (const line of lines) {
  let response;
  try {
    response = { ok: true, value: run(JSON.parse(line, reviveNumber)) };
  } catch (error) {
    response = {
      ok: false,
      error: {
        message: error.message,
        source: error.source ?? null,
        line: error.line ?? null,
        column: error.column ?? null,
        display: String(error),
      },
    };
  }
  process.stdout.write(`${JSON.stringify(response, (_key, value) =>
    typeof value === 'bigint' ? value.toString() : value)}\n`);
}
