/** Syntax records shared by the browser and Node.js entry points. */
export class NumberLiteral {
  constructor(spelling, floating, hexadecimal, octal, suffix, float_suffix, value) {
    Object.assign(this, { spelling, floating, hexadecimal, octal, suffix, float_suffix, value });
    Object.freeze(this);
  }
}

export class Token {
  constructor(kind, text, line, column, source = "<input>", number = null, start = null, end = null) {
    Object.assign(this, { kind, text, line, column, source, number, start, end });
    Object.freeze(this);
  }
}

export class SourceComment {
  constructor(text, source, line, column, offset) {
    Object.assign(this, { text, source, line, column, offset });
    Object.freeze(this);
  }
}

export class Statement {
  constructor(tokens, children, source, line, column, raw = "", {
    trailers = [], leading_comments = [], level = 0, block = 0,
  } = {}) {
    Object.assign(this, {
      tokens, children, source, line, column, raw,
      trailers, leading_comments, level, block,
    });
  }
}

export class Expr {
  constructor(kind, value = null, args = [], token = null) {
    Object.assign(this, { kind, value, args, token });
  }
}

export class LMXParseError extends Error {
  constructor(message, token = null, { source = null, line = 1, column = 1 } = {}) {
    super(message);
    this.name = "LMXParseError";
    this.source = source || (token ? token.source : "<input>");
    this.line = token ? token.line : line;
    this.column = token ? token.column : column;
  }

  toString() {
    return `${this.source}:${this.line}:${this.column}: ${this.message}`;
  }
}

export function codePointLength(text) {
  return [...text].length;
}

/** Python-compatible string spelling for diagnostics from the reference parser. */
export function pythonRepr(value) {
  const quote = value.includes("'") && !value.includes('"') ? '"' : "'";
  let result = quote;
  for (const character of value) {
    const point = character.codePointAt(0);
    if (character === "\\" || character === quote) result += `\\${character}`;
    else if (character === "\t") result += "\\t";
    else if (character === "\n") result += "\\n";
    else if (character === "\r") result += "\\r";
    else if (character !== " " && /[\p{C}\p{Z}]/u.test(character)) {
      const width = point <= 0xff ? 2 : point <= 0xffff ? 4 : 8;
      const prefix = width === 2 ? "x" : width === 4 ? "u" : "U";
      result += `\\${prefix}${point.toString(16).padStart(width, "0")}`;
    } else result += character;
  }
  return result + quote;
}

/** JSON retains exact integer values as decimal strings, never rounded numbers. */
export function stringify(value, space = 2) {
  return JSON.stringify(value, (_key, item) => typeof item === "bigint" ? item.toString() : item, space);
}
