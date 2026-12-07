import { Expr, LMXParseError, codePointLength, pythonRepr } from "./model.mjs";
import { OPEN, CLOSE, balanced, splitTopLevel } from "./regions.mjs";

// C priorities; LMX uses '=' for equality and ':=' for assignment.
const BINARY = new Map([
  [":=", [10, 10]], ["+=", [10, 10]], ["-=", [10, 10]], ["*=", [10, 10]],
  ["/=", [10, 10]], ["%=", [10, 10]], ["<<=", [10, 10]], [">>=", [10, 10]],
  ["&=", [10, 10]], ["|=", [10, 10]], ["^=", [10, 10]],
  ["||", [30, 31]], ["&&", [40, 41]], ["|", [50, 51]], ["^", [60, 61]],
  ["&", [70, 71]], ["=", [80, 81]], ["==", [80, 81]], ["!=", [80, 81]],
  ["<", [90, 91]], ["<=", [90, 91]], [">", [90, 91]], [">=", [90, 91]],
  ["<<", [100, 101]], [">>", [100, 101]], ["+", [110, 111]], ["-", [110, 111]],
  ["*", [120, 121]], ["/", [120, 121]], ["%", [120, 121]],
]);

const LITERALS = new Set(["number", "string", "char"]);
const PREFIX = new Set(["+", "-", "!", "~", "@", "\\", "++", "--"]);
const POSTFIX = new Set(["(", "[", "\\", ".", "++", "--"]);

class ExpressionParser {
  constructor(tokens) {
    this.tokens = tokens;
    this.pos = 0;
  }

  peek() {
    return this.pos < this.tokens.length ? this.tokens[this.pos] : null;
  }

  take() {
    const token = this.peek();
    if (token === null) {
      const origin = this.tokens.length ? this.tokens[this.tokens.length - 1] : null;
      throw new LMXParseError("expected an expression", origin);
    }
    this.pos += 1;
    return token;
  }

  region(opener) {
    const start = this.pos;
    const opened = [opener];
    while (this.pos < this.tokens.length) {
      const token = this.take();
      if (OPEN.has(token.text)) {
        opened.push(token);
      } else if (CLOSE.has(token.text)) {
        if (opened[opened.length - 1].text !== CLOSE.get(token.text)) {
          throw new LMXParseError(`unmatched closing ${pythonRepr(token.text)}`, token);
        }
        opened.pop();
        if (opened.length === 0) {
          return this.tokens.slice(start, this.pos - 1);
        }
      }
    }
    throw new LMXParseError(`missing ${pythonRepr(OPEN.get(opener.text))}`, opener);
  }

  expression(minimum = 0) {
    const token = this.take();
    let left;
    if (LITERALS.has(token.kind)) {
      left = new Expr(token.kind, token.text, [], token);
    } else if (token.kind === "name") {
      left = new Expr("name", token.text, [], token);
    } else if (PREFIX.has(token.text)) {
      left = new Expr("unary", token.text, [this.expression(130)], token);
    } else if (token.text === "(" || token.text === "[") {
      const inner = this.region(token);
      left = new Expr(token.text === "(" ? "group" : "array", null,
        regionFields(inner), token);
    } else {
      throw new LMXParseError(`unsupported expression start ${pythonRepr(token.text)}`, token);
    }

    while (this.peek() !== null) {
      const following = this.peek();
      const op = following.text;
      if (POSTFIX.has(op)) {
        if ((op === "(" || op === "[") &&
            ["group", "array", "call", "index"].includes(left.kind)) {
          const previous = this.tokens[this.pos - 1];
          const attached = previous.line === following.line &&
            previous.column + codePointLength(previous.text) === following.column;
          if (!attached) {
            // Separate anonymous fields do not become calls or indexes.
            break;
          }
        }
        if (150 < minimum) {
          break;
        }
        this.take();
        if (op === "(") {
          let contents = this.region(following);
          if (left.kind === "name" && (left.value === "sizeof" || left.value === "offsetof")) {
            left = new Expr("name", "c." + left.value, [], left.token);
          }
          let arguments_;
          if (left.kind === "name" && left.value === "c.sizeof") {
            // Preserve the raw TYPE-or-expression operand until a consumer
            // has a lexical namespace; bare @ and []T need not be expressions.
            const segments = splitTopLevel(contents, new Set([";", ","]));
            if (segments.length > 1 && segments[segments.length - 1].length === 0) {
              segments.pop();
            }
            if (segments.length !== 1 || segments[0].length === 0) {
              throw new LMXParseError("c.sizeof takes one TYPE or expression", following);
            }
            contents = segments[0];
            let parsed;
            try {
              parsed = [parseExpression(contents)];
            } catch (error) {
              if (!(error instanceof LMXParseError)) {
                throw error;
              }
              parsed = [];
            }
            arguments_ = [new Expr("type_or_expression", contents, parsed, contents[0])];
          } else {
            arguments_ = actuals(contents);
          }
          left = new Expr("call", null, [left, ...arguments_], following);
        } else if (op === "[") {
          const inner = this.region(following);
          if (inner.length === 0) {
            throw new LMXParseError("an index needs an expression", following);
          }
          left = new Expr("index", null, [left, parseExpression(inner)], following);
        } else if (op === "\\" || op === ".") {
          const name = this.take();
          if (name.kind !== "name") {
            throw new LMXParseError("a path step needs a name", name);
          }
          left = new Expr("path", name.text, [left], following);
        } else {
          left = new Expr("postfix", op, [left], following);
        }
        continue;
      }
      if (op === ":" && left.kind === "name") {
        if (minimum > 0) {
          break;
        }
        this.take();
        if (left.value === "cast") {
          const opening = this.take();
          if (opening.text !== "(") {
            throw new LMXParseError("cast: expects a parenthesized TYPE", opening);
          }
          const typeTokens = this.region(opening);
          if (typeTokens.length === 0) {
            throw new LMXParseError("cast: needs a TYPE", opening);
          }
          left = new Expr("cast", typeTokens, [this.expression(0)], left.token);
        } else {
          const rest = this.tokens.slice(this.pos);
          this.pos = this.tokens.length;
          left = new Expr("frame", left.value, sequence(rest), left.token);
        }
        continue;
      }
      if (op === "?") {
        if (20 < minimum) {
          break;
        }
        this.take();
        const yes = this.expression(21);
        const colon = this.take();
        if (colon.text !== ":") {
          throw new LMXParseError("conditional expression needs ':'", colon);
        }
        const no = this.expression(20);
        left = new Expr("conditional", null, [left, yes, no], following);
        continue;
      }
      if (!BINARY.has(op)) {
        break;
      }
      const [lbp, rbp] = BINARY.get(op);
      if (lbp < minimum) {
        break;
      }
      this.take();
      left = new Expr("binary", op, [left, this.expression(rbp)], following);
    }
    return left;
  }
}

function sequence(tokens) {
  const parser = new ExpressionParser(tokens);
  const fields = [];
  let expectField = true;
  while (parser.peek() !== null) {
    if (parser.peek().text === ",") {
      const comma = parser.take();
      if (expectField) {
        throw new LMXParseError("skipped field positions are outside the bootstrap subset", comma);
      }
      expectField = true;
      continue;
    }
    fields.push(parser.expression());
    expectField = false;
  }
  return fields;
}

function regionFields(tokens) {
  const segments = splitTopLevel(tokens);
  if (segments.length === 1) {
    return sequence(tokens);
  }
  if (segments[segments.length - 1].length === 0) {
    segments.pop();
  }
  if (segments.some((segment) => segment.length === 0)) {
    throw new LMXParseError("skipped segment positions are outside the bootstrap subset",
      tokens.length ? tokens[0] : null);
  }
  return segments.map((segment) => new Expr("group", "segment", sequence(segment), segment[0]));
}

function actuals(tokens) {
  if (tokens.length === 0) {
    return [];
  }
  const segments = splitTopLevel(tokens);
  if (segments[segments.length - 1].length === 0) {
    segments.pop();
  }
  if (segments.some((segment) => segment.length === 0)) {
    throw new LMXParseError("skipped actual positions are outside the bootstrap subset", tokens[0]);
  }
  const arguments_ = [];
  for (const segment of segments) {
    if (segment.length >= 2 && segment[0].kind === "name" && segment[1].text === ":=") {
      if (splitTopLevel(segment.slice(2), new Set([","])).length > 1) {
        throw new LMXParseError("comma does not close a named actual; use ';' between actuals", segment[1]);
      }
      const value = parseExpression(segment.slice(2));
      arguments_.push(new Expr("named", segment[0].text, [value], segment[0]));
    } else {
      const fields = sequence(segment);
      if (segments.length > 1 && fields.length !== 1) {
        throw new LMXParseError("a multi-field semicolon actual segment is outside the bootstrap subset", segment[0]);
      }
      if (fields.some((item) => item.kind === "binary" && item.value === ":=")) {
        throw new LMXParseError("a named actual needs its own ';'-terminated field", segment[0]);
      }
      for (const field of fields) {
        arguments_.push(field);
      }
    }
  }
  return arguments_;
}

/** Parse one complete expression while preserving explicit group boundaries. */
export function parseExpression(tokens) {
  if (tokens.length === 0) {
    throw new LMXParseError("expected an expression");
  }
  balanced(tokens);
  const parser = new ExpressionParser(tokens);
  const expression = parser.expression();
  if (parser.peek() !== null) {
    const token = parser.peek();
    throw new LMXParseError(`unexpected token ${pythonRepr(token.text)} after expression`, token);
  }
  return expression;
}
