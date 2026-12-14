import { LMXParseError, Statement } from "./model.mjs";
import { lex } from "./lexer.mjs";
import { OPEN, CLOSE, balanced } from "./regions.mjs";

// Keep the reference parser's Python whitespace and splitlines conventions.
const SPACE = "[\\u0009-\\u000d\\u001c-\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028\\u2029\\u202f\\u205f\\u3000]";
const LEADING_SPACE = new RegExp(`^${SPACE}+`, "u");
const TRAILING_SPACE = new RegExp(`${SPACE}+$`, "u");
const DOTTED_LEVEL = new RegExp(`^${SPACE}*\\.(?:${SPACE}|\\.)`, "u");

function strip(text) {
  return text.replace(LEADING_SPACE, "").replace(TRAILING_SPACE, "");
}

function splitLines(text) {
  const lines = [];
  let start = 0;
  for (const match of text.matchAll(/\r\n|[\n\v\f\r\x1c-\x1e\x85\u2028\u2029]/gu)) {
    const end = match.index + match[0].length;
    lines.push(text.slice(start, end));
    start = end;
  }
  if (start < text.length) lines.push(text.slice(start));
  return lines;
}

function statementHead(statement) {
  let depth = 0;
  for (let index = 0; index < statement.tokens.length; index += 1) {
    const token = statement.tokens[index];
    if (depth === 0 && token.text === ":") {
      return statement.tokens.slice(0, index).map(item => item.text);
    }
    if (OPEN.has(token.text)) depth += 1;
    else if (CLOSE.has(token.text)) depth -= 1;
  }
  return null;
}

/** Build the written indentation tree. return and end remain ordinary names. */
export function parseSource(text, source = "<input>") {
  const tokens = lex(text, source);
  const lines = splitLines(text);
  const byLine = new Map();
  for (const token of tokens) {
    if (!byLine.has(token.line)) byLine.set(token.line, []);
    byLine.get(token.line).push(token);
  }
  const roots = [];
  let levels = [];
  let lists = [roots];
  let lastAt = new Map();
  let previous = null;
  let comments = [];
  let pending = [];
  let firstLine = 0;
  let firstIndent = 0;
  let continuationIndent = null;
  let protectedUntil = 0;
  let block = 0;

  function indentOf(raw, number) {
    const prefix = raw.match(/^[ \t]*/u)[0];
    if (prefix.includes(" ") && prefix.includes("\t")) {
      throw new LMXParseError("mixed spaces and tabs in indentation are outside the bootstrap subset", null,
        { source, line: number, column: 1 });
    }
    return prefix.includes("\t") ? prefix.length * 8 : prefix.length;
  }

  function levelOf(indent, token, marker) {
    if (!levels.length) {
      levels = [indent];
      lists = [roots];
      return 0;
    }
    const established = levels.indexOf(indent);
    if (established !== -1) return established;
    if (indent > levels.at(-1)) {
      if (marker) throw new LMXParseError("an anonymous fence section is outside the bootstrap subset", token);
      if (previous === null) throw new LMXParseError("a deeper line has no open parent", token);
      if (statementHead(previous) === null) {
        throw new LMXParseError("a vertical anonymous field after a scalar is outside the bootstrap subset", token);
      }
      levels.push(indent);
      lists.push(previous.children);
      return levels.length - 1;
    }
    throw new LMXParseError("dedent does not match an established indentation level", token);
  }

  for (let index = 0; index < lines.length; index += 1) {
    const number = index + 1;
    const physical = lines[index].replace(/[\r\n]+$/u, "");
    const current = byLine.get(number) || [];
    const insideLiteral = number <= protectedUntil;
    if (!physical.replace(/^[ \t]+|[ \t]+$/gu, "") && !insideLiteral) {
      if (pending.length) {
        const opened = balanced(pending, { incomplete: true });
        if (opened.length) {
          throw new LMXParseError("blank physical line closes a block with a missing bracket", opened.at(-1));
        }
      }
      levels = [];
      lists = [roots];
      lastAt = new Map();
      previous = null;
      block += 1;
      comments = [];
      continue;
    }
    if (!current.length && !pending.length) {
      if (physical.replace(LEADING_SPACE, "").startsWith("#")) comments.push(physical);
      continue;
    }
    if (!current.length && insideLiteral && number < protectedUntil) continue;
    if (!current.length && pending.length && !insideLiteral) continue;
    if (!pending.length) {
      firstLine = number;
      firstIndent = indentOf(physical, number);
      continuationIndent = null;
      if (DOTTED_LEVEL.test(physical)) {
        throw new LMXParseError("dotted level notation is outside the bootstrap subset", current[0]);
      }
    } else if (!insideLiteral) {
      const nowIndent = indentOf(physical, number);
      if (nowIndent <= firstIndent && !CLOSE.has(current[0].text)) {
        throw new LMXParseError("a continued bounded line must be deeper than its opening line", current[0]);
      }
      if (!CLOSE.has(current[0].text)) {
        if (continuationIndent === null) continuationIndent = nowIndent;
        else if (nowIndent !== continuationIndent) {
          throw new LMXParseError("nested vertical fields inside a bounded region are outside the bootstrap subset", current[0]);
        }
      }
    }
    for (const token of current) pending.push(token);
    for (const token of current) {
      const newlines = token.text.match(/\r\n|\r|\n/gu)?.length || 0;
      protectedUntil = Math.max(protectedUntil, token.line + newlines);
    }
    const opened = balanced(pending, { incomplete: true });
    if (opened.length || number < protectedUntil) continue;
    const statement = new Statement(pending, [], source, firstLine, pending[0].column,
      lines.slice(firstLine - 1, number).join(""), { leading_comments: comments });
    pending = [];
    comments = [];
    const stripped = strip(statement.raw).split("#", 1)[0].replace(TRAILING_SPACE, "");
    const isFence = /^-{3,80}$/u.test(stripped);
    const level = levelOf(firstIndent, statement.tokens[0], isFence);
    statement.level = level;
    statement.block = block;
    if (isFence) {
      for (const depth of [...lastAt.keys()].sort((a, b) => b - a)) {
        if (depth >= level) {
          lastAt.get(depth).trailers.push(...statement.tokens);
          break;
        }
      }
      levels = levels.slice(0, level + 1);
      lists = lists.slice(0, level + 1);
      lastAt = new Map([...lastAt].filter(([depth]) => depth < level));
      previous = null;
      continue;
    }
    levels = levels.slice(0, level + 1);
    lists = lists.slice(0, level + 1);
    lists[level].push(statement);
    lastAt = new Map([...lastAt].filter(([depth]) => depth <= level));
    lastAt.set(level, statement);
    previous = statement;
  }
  if (pending.length) {
    balanced(pending);
    throw new LMXParseError("unfinished source statement", pending[0]);
  }
  return roots;
}
