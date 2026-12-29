/** Exact-spelling lexer for the temporary Python bootstrap's syntax subset. */
import {
  LMXParseError,
  NumberLiteral,
  SourceComment,
  Token,
  pythonRepr,
} from "./model.mjs";

// A negative lookahead enforces Python's strict \Z: JavaScript's $ alone also
// accepts the position before a final line ending.
const DECIMAL_FLOAT = /^(?:(?:[0-9]+\.[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?|[0-9]+[eE][+-]?[0-9]+)([fFlL]?)(?![\s\S])/;
const HEX_FLOAT = /^0[xX](?:[0-9a-fA-F]+(?:\.[0-9a-fA-F]*)?|\.[0-9a-fA-F]+)[pP][+-]?[0-9]+([fFlL]?)(?![\s\S])/;
const INTEGER = /^(0[xX][0-9a-fA-F]+|[0-9]+)([uUlL]*)(?![\s\S])/;
const INTEGER_SUFFIXES = new Set(["", "u", "l", "ul", "lu", "ll", "ull", "llu"]);

/** Read one numeric spelling once, retaining C99 spelling and suffix facts. */
export function readNumber(spelling) {
  const floating = HEX_FLOAT.exec(spelling) || DECIMAL_FLOAT.exec(spelling);
  if (floating !== null) {
    return new NumberLiteral(
      spelling, true, spelling.toLowerCase().startsWith("0x"), false,
      "", floating[1].toLowerCase(), null,
    );
  }
  const match = INTEGER.exec(spelling);
  if (match === null) {
    throw new LMXParseError(`invalid C99 numeric literal ${pythonRepr(spelling)}`);
  }
  const digits = match[1];
  let suffix = match[2].toLowerCase();
  if (!INTEGER_SUFFIXES.has(suffix)) {
    throw new LMXParseError(`invalid C99 integer suffix in ${pythonRepr(spelling)}`);
  }
  if (suffix === "lu") suffix = "ul";
  if (suffix === "llu") suffix = "ull";
  const hexadecimal = digits.toLowerCase().startsWith("0x");
  const octal = !hexadecimal && digits.length > 1 && digits.startsWith("0");
  if (octal && /[89]/.test(digits)) {
    throw new LMXParseError(`invalid C99 octal literal ${pythonRepr(spelling)}`);
  }
  const value = BigInt(octal ? "0o" + digits : digits);
  return new NumberLiteral(spelling, false, hexadecimal, octal, suffix, "", value);
}

const NUMBER = /(?:0[xX](?:[0-9a-fA-F]+(?:\.[0-9a-fA-F]*)?|\.[0-9a-fA-F]+)[pP][+-]?[0-9]+[fFlL]?|0[xX][0-9a-fA-F]+(?:[uU](?:ll|LL|[lL])?|(?:ll|LL|[lL])[uU]?)?|(?:(?:[0-9]+\.[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?|[0-9]+[eE][+-]?[0-9]+)[fFlL]?|[0-9]+(?:[uU](?:ll|LL|[lL])?|(?:ll|LL|[lL])[uU]?)?)/y;
// One opening dot is syntax, not package or scope lookup. Both parts use the
// same ordinary identifier alphabet as ALPHA/ALNUM below; '*' names a family.
const DOTTED_NAME = /[\p{L}_][\p{L}\p{N}_]*\.(?:\*|[\p{L}_][\p{L}\p{N}_]*)/uy;
// Foreign door spellings keep their existing dotted and C pointer members.
const FOREIGN_DOOR = /(?:c|py)\.(?:\*|[A-Za-z_][A-Za-z_0-9]*(?:(?:\.|->)[A-Za-z_][A-Za-z_0-9]*)*)/y;
const RAW_FILE_COMMENT = /^#{3,80}[ \t]*(?:\r\n|\r|\n|$)/;
const OPERATORS = [
  ">>>", "<<<", ">>=", "<<=", "**=", ":=", "::", ".:", "->", "++", "--", "**",
  "<=", ">=", "!=", "==", "&&", "||", "<<", ">>", "+=", "-=",
  "*=", "/=", "%=", "&=", "|=", "^=",
  "(", ")", "[", "]", "{", "}", ":", ";", ",", "\\", ".", "@",
  "+", "-", "*", "/", "%", "=", "<", ">", "!", "~", "&", "|", "^", "?",
].sort((left, right) => right.length - left.length);

// Python's isspace()/regex \s include U+001C..U+001F and U+0085, but not
// U+FEFF. JavaScript's built-in \s has different membership.
const SPACE = /^[\u0009-\u000D\u001C-\u0020\u0085\u00A0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000]$/u;
const DOT_DESIGNATOR = /^\.[\u0009-\u000D\u001C-\u0020\u0085\u00A0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000]*[\p{L}_`]/u;
const ALPHA = /^\p{L}$/u;
const ALNUM = /^[\p{L}\p{N}]$/u;
const DECIMAL_DIGIT = /^\p{Nd}$/u;

// Non-decimal characters for which Python str.isdigit() is true. Their entry
// into the number branch matters even though the C99 reader only accepts ASCII.
const OTHER_DIGITS = [
  [0xB2, 0xB3], [0xB9, 0xB9], [0x1369, 0x1371], [0x19DA, 0x19DA],
  [0x2070, 0x2070], [0x2074, 0x2079], [0x2080, 0x2089],
  [0x2460, 0x2468], [0x2474, 0x247C], [0x2488, 0x2490],
  [0x24EA, 0x24EA], [0x24F5, 0x24FD], [0x24FF, 0x24FF],
  [0x2776, 0x277E], [0x2780, 0x2788], [0x278A, 0x2792],
  [0x10A40, 0x10A43], [0x10E60, 0x10E68], [0x11052, 0x1105A],
  [0x1F100, 0x1F10A],
];

function digit(character) {
  if (DECIMAL_DIGIT.test(character)) return true;
  const value = character.codePointAt(0);
  return OTHER_DIGITS.some(([first, last]) => first <= value && value <= last);
}

function characterAt(text, position) {
  return position < text.length ? String.fromCodePoint(text.codePointAt(position)) : "";
}

function codePointLength(text) {
  let count = 0;
  for (const character of text) count += 1;
  return count;
}

function utf8Length(text) {
  let count = 0;
  for (const character of text) {
    const value = character.codePointAt(0);
    if (value >= 0xD800 && value <= 0xDFFF) {
      // Python's UTF-8 encode also refuses lone surrogates. Do not silently
      // replace one with U+FFFD and report offsets for a different document.
      throw new TypeError("source contains an unpaired Unicode surrogate");
    }
    count += value <= 0x7F ? 1 : value <= 0x7FF ? 2 : value <= 0xFFFF ? 3 : 4;
  }
  return count;
}

const PUNCTUATION = new Set(["(", ")", "[", "]", "{", "}", ":", ";", ",", "\\", "."]);

// These boundary readers only shield display text that the strict bootstrap
// subset rejects. They neither decode the contents nor construct syntax trees.
function quoteRunEnd(text, start, quote) {
  let end = start;
  while (end < text.length && text[end] === quote) end += 1;
  return end;
}

function rawQuoteEnd(text, start, quote, count) {
  let end = start;
  while (end < text.length) {
    if (text[end] !== quote) {
      end += 1;
      continue;
    }
    const next = quoteRunEnd(text, end, quote);
    // A longer run stays content; its value loses one quote, but the source
    // spelling must stay untouched in a highlighter.
    if (next - end === count) return next;
    end = next;
  }
  return end;
}

function pureFence(text, start, marker) {
  let end = start;
  while (text[end] === marker) end += 1;
  const count = end - start;
  if (count < 3 || count > 80) return null;
  while (text[end] === " " || text[end] === "\t") end += 1;
  if (end < text.length && text[end] !== "\r" && text[end] !== "\n") return null;
  return { count, end };
}

function afterLineEnding(text, end) {
  if (text.startsWith("\r\n", end)) return end + 2;
  return end < text.length ? end + 1 : end;
}

function rawBlockEnd(text, openingEnd, marker, count) {
  let start = afterLineEnding(text, openingEnd);
  while (start < text.length) {
    let end = start;
    while (end < text.length && text[end] !== "\r" && text[end] !== "\n") end += 1;
    let runEnd = start;
    while (runEnd < end && text[runEnd] === marker) runEnd += 1;
    let trailing = runEnd;
    while (trailing < end && (text[trailing] === " " || text[trailing] === "\t")) trailing += 1;
    if (runEnd - start === count && trailing === end) return end;
    start = afterLineEnding(text, end);
  }
  return text.length;
}

function scan(text, source, comments, display) {
  const result = [];
  let pos = 0;
  let line = 1;
  let column = 1;
  let byteOffset = 0;
  let lineStart = 0;
  let mixDepth = 0;

  function span(piece, kind) {
    if (!display || !piece.length) return;
    const previous = result[result.length - 1];
    if ((kind === "plain" || kind === "comment" || kind === "string")
        && previous?.kind === kind && previous.end === pos) {
      previous.end += piece.length;
    } else {
      result.push({ start: pos, end: pos + piece.length, kind });
    }
  }

  function token(kind, piece, number = null, displayKind = kind) {
    if (display) {
      span(piece, displayKind);
    } else {
      result.push(new Token(kind, piece, line, column, source, number, pos, pos + piece.length));
    }
  }

  function advance(piece) {
    pos += piece.length;
    if (display) {
      const lastEnding = Math.max(piece.lastIndexOf("\n"), piece.lastIndexOf("\r"));
      if (lastEnding !== -1) lineStart = pos - piece.length + lastEnding + 1;
      return;
    }
    byteOffset += utf8Length(piece);
    const physicalLines = piece.split(/\r\n|\r|\n/);
    if (physicalLines.length > 1) {
      line += physicalLines.length - 1;
      const last = physicalLines[physicalLines.length - 1];
      column = codePointLength(last) + 1;
      lineStart = pos - last.length;
    } else {
      column += codePointLength(piece);
    }
  }

  function consumePlain(end) {
    const piece = text.slice(pos, end);
    span(piece, "plain");
    advance(piece);
  }

  function recoverNumber() {
    let end = pos + characterAt(text, pos).length;
    while (end < text.length) {
      const next = characterAt(text, end);
      if (!ALNUM.test(next) && next !== "_") break;
      end += next.length;
    }
    consumePlain(end);
  }

  while (pos < text.length) {
    const ch = characterAt(text, pos);
    if (SPACE.test(ch)) {
      let end = pos + ch.length;
      while (end < text.length) {
        const next = characterAt(text, end);
        if (!SPACE.test(next)) break;
        end += next.length;
      }
      const piece = text.slice(pos, end);
      span(piece, "plain");
      advance(piece);
      continue;
    }
    if (ch === "#" && pos === lineStart && pureFence(text, pos, "#") !== null) {
      const at = display ? null : new Token("op", ch, line, column, source);
      if (!display && RAW_FILE_COMMENT.test(text.slice(pos))) {
        throw new LMXParseError("raw file comments are outside the bootstrap subset", at);
      }
      const fence = pureFence(text, pos, "#");
      const end = rawBlockEnd(text, fence.end, "#", fence.count);
      const piece = text.slice(pos, end);
      span(piece, "comment");
      advance(piece);
      continue;
    }
    if (ch === "#") {
      let end = pos;
      while (end < text.length && text[end] !== "\r" && text[end] !== "\n"
             && !(display && mixDepth > 0 && text[end] === "}")) end += 1;
      if (comments !== null) {
        comments.push(new SourceComment(text.slice(pos, end), source, line, column, byteOffset));
      }
      span(text.slice(pos, end), "comment");
      advance(text.slice(pos, end));
      continue;
    }
    const start = pos;
    const location = display ? null : new Token("op", ch, line, column, source);
    if (display && pos === lineStart && ch === "=") {
      const fence = pureFence(text, pos, ch);
      if (fence !== null) {
        const end = rawBlockEnd(text, fence.end, ch, fence.count);
        const piece = text.slice(pos, end);
        span(piece, "string");
        advance(piece);
        continue;
      }
    }
    if (!display && ch === "%" && /^[ \t]*$/.test(text.slice(lineStart, pos))) {
      throw new LMXParseError("disabled source with % is outside the bootstrap subset", location);
    }
    if (!display && ch === "\0") {
      throw new LMXParseError("NUL outside a text literal", location);
    }
    if (ch === "`") {
      let end = pos + 1;
      let closed = false;
      while (end < text.length) {
        if (!display && text[end] === "\0") {
          throw new LMXParseError("NUL in an exact identifier", location);
        }
        if (text[end] === "`") {
          if (end + 1 < text.length && text[end + 1] === "`") {
            end += 2;
            continue;
          }
          end += 1;
          closed = true;
          break;
        }
        end += 1;
      }
      if (!closed && !display) throw new LMXParseError("unterminated exact identifier", location);
      const piece = text.slice(start, end);
      token("name", piece);
      advance(piece);
      continue;
    }
    const wide = ch === "L" && pos + 1 < text.length && "\"'".includes(text[pos + 1]);
    if (ch === '"' || ch === "'" || wide) {
      const quotePos = pos + Number(wide);
      const quote = text[quotePos];
      if (text.startsWith(quote.repeat(3), quotePos)) {
        if (!display) throw new LMXParseError("raw quoted text is outside the bootstrap subset", location);
        const openingEnd = quoteRunEnd(text, quotePos, quote);
        const count = openingEnd - quotePos;
        if (count > 80) {
          consumePlain(openingEnd);
          continue;
        }
        const end = rawQuoteEnd(text, openingEnd, quote, count);
        const piece = text.slice(start, end);
        span(piece, "string");
        advance(piece);
        continue;
      }
      let end = quotePos + 1;
      let closed = false;
      while (end < text.length) {
        const current = text[end];
        if (current === quote) {
          end += 1;
          closed = true;
          break;
        }
        if (current === "\r" || current === "\n") {
          if (!display) throw new LMXParseError("unescaped physical newline in an ordinary literal", location);
          break;
        }
        if (current === "\\") {
          end += 1;
          if (end >= text.length) {
            if (!display) throw new LMXParseError("unterminated escape in a literal", location);
            break;
          }
          if (text[end] === "\r" && end + 1 < text.length && text[end + 1] === "\n") end += 1;
        }
        end += 1;
      }
      if (!closed && !display) throw new LMXParseError("unterminated ordinary literal", location);
      const following = characterAt(text, end);
      if (!display && end < text.length && (ALNUM.test(following) || "_`\"'".includes(following))) {
        throw new LMXParseError("an ordinary literal needs a field boundary", location);
      }
      const piece = text.slice(start, end);
      token(quote === '"' ? "string" : "char", piece, null, "string");
      advance(piece);
      continue;
    }
    const following = characterAt(text, pos + ch.length);
    if (digit(ch) || (ch === "." && pos + 1 < text.length && digit(following))) {
      NUMBER.lastIndex = pos;
      const match = NUMBER.exec(text);
      if (match === null) {
        if (!display) throw new LMXParseError("invalid C99 numeric literal", location);
        recoverNumber();
        continue;
      }
      let piece = match[0];
      if (piece.endsWith(".") && text.startsWith("(", pos + piece.length)) {
        piece = piece.slice(0, -1);
      }
      const end = pos + piece.length;
      const next = characterAt(text, end);
      if (end < text.length && (ALNUM.test(next) || next === "_")) {
        if (!display) throw new LMXParseError("invalid C99 numeric literal or missing field boundary", location);
        recoverNumber();
        continue;
      }
      let fact;
      try {
        fact = readNumber(piece);
      } catch (error) {
        if (display) {
          consumePlain(end);
          continue;
        }
        if (!(error instanceof LMXParseError)) throw error;
        throw new LMXParseError(error.message, location);
      }
      token("number", piece, fact);
      advance(piece);
      continue;
    }
    if (ALPHA.test(ch) || ch === "_") {
      FOREIGN_DOOR.lastIndex = DOTTED_NAME.lastIndex = pos;
      const foreign = FOREIGN_DOOR.exec(text);
      const dotted = DOTTED_NAME.exec(text);
      const name = foreign && foreign[0].length >= (dotted?.[0].length || 0) ? foreign : dotted;
      if (name !== null) {
        const piece = name[0];
        token("name", piece, null, /^(?:c|py)\./u.test(piece) ? "door" : "name");
        advance(piece);
        continue;
      }
      let end = pos + ch.length;
      while (end < text.length) {
        const next = characterAt(text, end);
        if (!ALNUM.test(next) && next !== "_") break;
        end += next.length;
      }
      const piece = text.slice(pos, end);
      token("name", piece);
      advance(piece);
      continue;
    }
    if (!display && ch === "." && DOT_DESIGNATOR.test(text.slice(pos))) {
      throw new LMXParseError("unexpected dot before a designator; a name permits one attached dot, then backslash steps", location);
    }
    const op = OPERATORS.find((candidate) => text.startsWith(candidate, pos));
    if (op === undefined) {
      if (!display) throw new LMXParseError(`unsupported source character ${pythonRepr(ch)}`, location);
      consumePlain(pos + ch.length);
      continue;
    }
    token("op", op, null, PUNCTUATION.has(op) ? "punctuation" : "operator");
    if (display && op === "{") mixDepth += 1;
    if (display && op === "}") mixDepth = Math.max(0, mixDepth - 1);
    advance(op);
  }
  return result;
}

/** Return exact-spelling tokens and optionally append retained line comments. */
export function lex(text, source = "<input>", { comments = null } = {}) {
  return scan(text, source, comments, false);
}

/** Source-covering UTF-16 ranges for display, without syntax acceptance. */
export function scanHighlight(text) {
  return scan(text, "<highlight>", null, true);
}

/** Collect every line comment, including comments after the last statement. */
export function sourceComments(text, source = "<input>") {
  const comments = [];
  lex(text, source, { comments });
  return comments;
}
