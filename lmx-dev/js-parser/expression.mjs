import { Expr, LMXParseError, codePointLength, pythonRepr } from "./model.mjs";
import { OPEN, CLOSE, balanced, splitTopLevel } from "./regions.mjs";

// Binding powers are implementation details, not published sys.operators fields.
const BINARY = new Map([
  [":=", [10, 10]], ["+=", [10, 10]], ["-=", [10, 10]], ["*=", [10, 10]],
  ["/=", [10, 10]], ["%=", [10, 10]], ["<<=", [10, 10]], [">>=", [10, 10]],
  ["&=", [10, 10]], ["|=", [10, 10]], ["^=", [10, 10]], ["**=", [10, 10]],
  ["||", [30, 31]], ["&&", [40, 41]], ["|", [50, 51]], ["^", [60, 61]],
  ["&", [70, 71]], ["=", [80, 81]], ["==", [80, 81]], ["!=", [80, 81]],
  ["<", [90, 91]], ["<=", [90, 91]], [">", [90, 91]], [">=", [90, 91]],
  ["<<", [100, 101]], [">>", [100, 101]], ["<<<", [100, 101]], [">>>", [100, 101]], ["+", [110, 111]], ["-", [110, 111]],
  ["*", [120, 121]], ["/", [120, 121]], ["%", [120, 121]], ["**", [180, 180]],
]);
const LITERALS = new Set(["number", "string", "char"]);
const PREFIX = new Set(["+", "-", "!", "~", "@", "++", "--"]);
const USER_BP = 210, PATH_BP = 230, DEREF_BP = 250, ADDRESS_BP = 260, CALL_BP = 280;

export function attached(left, right) {
  return !!left && !!right && left.line === right.line
    && left.column + codePointLength(left.text) === right.column;
}

function formFor(operators, token, side) {
  const item = operators instanceof Map ? operators.get(token?.text) : operators?.[token?.text];
  if (!item) return false;
  return (Array.isArray(item) ? item : [item]).some(form => {
    if (typeof form === "string") return form === side;
    const template = form?.template || form;
    if (![0, 1].includes(template?.left) || ![0, 1].includes(template?.right)
        || !(template.left || template.right))
      throw new LMXParseError("an operator template needs left/right 0/1, 1/0 or 1/1", token);
    return side === (template.left ? template.right ? "binary" : "suffix" : "prefix");
  });
}

/** Parse source structure, never execute, look up a type, or resolve a name. */
class ExpressionParser {
  constructor(tokens, options = {}) {
    this.tokens = tokens;
    this.pos = 0;
    this.options = options;
    this.operators = options.operators || {};
  }
  peek(offset = 0) { return this.tokens[this.pos + offset] || null; }
  previous() { return this.tokens[this.pos - 1] || null; }
  take() {
    const token = this.peek();
    if (!token) throw new LMXParseError("expected an operand", this.previous());
    this.pos += 1;
    return token;
  }
  region(opener) {
    const start = this.pos, opened = [opener];
    while (this.peek()) {
      const token = this.take();
      if (OPEN.has(token.text)) opened.push(token);
      else if (CLOSE.has(token.text)) {
        if (opened.at(-1).text !== CLOSE.get(token.text))
          throw new LMXParseError("unmatched closing " + pythonRepr(token.text), token);
        opened.pop();
        if (!opened.length) return this.tokens.slice(start, this.pos - 1);
      }
    }
    throw new LMXParseError("missing " + pythonRepr(OPEN.get(opener.text)), opener);
  }
  written(tokens) {
    if (!tokens.length) return "";
    const text = this.options.sourceText;
    if (typeof text === "string" && tokens[0].start !== null && tokens.at(-1).end !== null)
      return text.slice(tokens[0].start, tokens.at(-1).end);
    let result = tokens[0].text;
    for (let i = 1; i < tokens.length; i += 1) {
      const previous = tokens[i - 1], current = tokens[i];
      result += current.line === previous.line
        ? " ".repeat(Math.max(0, current.column - previous.column - codePointLength(previous.text)))
        : "\n".repeat(current.line - previous.line) + " ".repeat(Math.max(0, current.column - 1));
      result += current.text;
    }
    return result;
  }
  joinedPath(left, step, separator) {
    return left.kind === "path"
      ? new Expr("path", "\\", [...left.args, step], left.token)
      : new Expr("path", "\\", [left, step], separator);
  }
  occurrence(opening, inner) {
    const closing = this.previous(), name = this.peek();
    if (name?.kind !== "name" || !attached(closing, name)) return null;
    this.take();
    const node = new Expr("occurrence", this.written([opening, ...inner, closing, name]),
      [parseExpression(inner, this.options), new Expr("name", name.text, [], name)], opening);
    node.written = [opening, ...inner, closing, name];
    return node;
  }
  // A postfix sign takes the operand it adjoins. `@` binds more tightly than the path, so behind a step it belongs to that step: `S\\p@` is `S\\(p@)`
  postfixed(operand, signs) {
    while (this.peek() && signs.includes(this.peek().text) && attached(this.previous(), this.peek())) {
      const token = this.take();
      operand = new Expr("postfix", token.text, [operand], token);
    }
    return operand;
  }
  step(separator) {
    return this.postfixed(this.stepOperand(separator), ["@"]);
  }
  // `\` in the position of a prefix is the lexical scope, and binds less tightly than the path and the postfix signs behind it: `\f\g++` is `\((f\g)++)`
  lexicalPath(token) {
    let inner = this.step(token), next = this.peek();
    // the path and `++`, `--` stand on one level and are taken from the left
    while (next && ["\\", "@", "++", "--"].includes(next.text) && attached(this.previous(), next)) {
      if (next.text === "\\") { this.take(); inner = this.joinedPath(inner, this.step(next), next); }
      else inner = this.postfixed(inner, [next.text]);
      next = this.peek();
    }
    const scope = new Expr("lexical_scope", null, [], token);
    return inner.kind === "path"
      ? new Expr("path", "\\", [scope, ...inner.args], token) : this.joinedPath(scope, inner, token);
  }
  stepOperand(separator) {
    if (!attached(separator, this.peek()))
      throw new LMXParseError("a path separator must adjoin its following step", separator);
    const token = this.take();
    if (token.text === "(") {
      const inner = this.region(token), occurrence = this.occurrence(token, inner);
      if (occurrence) return occurrence;
      const step = new Expr("computed_step", "pointer", parseStream(inner, this.options), token);
      if (!step.args.length) throw new LMXParseError("an empty computed path step has no pointer", token);
      return step;
    }
    if (token.kind === "name" || token.kind === "number")
      return new Expr("name", token.text, [], token);
    if (token.text === "@") {
      if (!attached(token, this.peek())) return new Expr("name", "@", [], token);
      this.pos -= 1;
      return new Expr("computed_step", "pointer", [this.expression(PATH_BP + 1)], token);
    }
    // any sign here stands where an operand is awaited: it is a prefix one, and `\\` is one of them
    if (PREFIX.has(token.text) || token.text === "\\") {
      this.pos -= 1;
      return new Expr("computed_step", "pointer", [this.expression(PATH_BP + 1)], token);
    }
    throw new LMXParseError("unsupported structural path step", token);
  }
  typeAfter(colon) {
    if (!attached(colon, this.peek()))
      throw new LMXParseError("the type must adjoin its leading ':'", colon);
    const tokens = [];
    let level = 0;
    while (this.peek()) {
      const token = this.peek();
      if (!level && tokens.length && !attached(tokens.at(-1), token)) break;
      if (!level && [",", ";", ")", "]", "}"].includes(token.text)) break;
      if (!level && BINARY.has(token.text)) break;
      this.take();
      tokens.push(token);
      if (OPEN.has(token.text)) level += 1;
      else if (CLOSE.has(token.text)) level -= 1;
    }
    if (!tokens.length) throw new LMXParseError("a declaration needs a type", colon);
    balanced(tokens);
    const node = new Expr("type_form", this.written(tokens), [], tokens[0]);
    node.written = tokens;
    return node;
  }
  unary(token) {
    // grammar: "A separate `@` anywhere else is the type `@`": a lone `@` that ends its operand, as in sizeof(@), is that type
    if (token.text === "@" && !attached(token, this.peek())
        && (!this.peek() || [")", "]", ",", ";", "}"].includes(this.peek().text)))
      return new Expr("type_form", "@", [], token);
    if (!attached(token, this.peek()))
      throw new LMXParseError("a prefix operator must adjoin its operand", token);
    const binding = token.text === "@" ? ADDRESS_BP
      // LMX_semantics: the power binds, on its left, more tightly than unary `+`, `-` and `~` alone
      : formFor(this.operators, token, "prefix") ? USER_BP + 1 : ["+", "-", "~"].includes(token.text) ? 170 : 200;
    return new Expr("unary", token.text, [this.expression(binding)], token);
  }
  structuralFrame() {
    let depth = 0;
    const start = this.pos;
    for (let i = start; i < this.tokens.length; i += 1) {
      const token = this.tokens[i], prior = this.tokens[i - 1];
      if (i > start && !depth && !attached(prior, token)) return null;
      if (!depth && token.text === ":" && i > start) {
        const head = this.written(this.tokens.slice(start, i));
        const contents = this.tokens.slice(i + 1);
        this.pos = this.tokens.length;
        if (head === "cast" && contents[0]?.text === "(") {
          const parts = new ExpressionParser(contents, this.options);
          const opening = parts.take(), type = parts.region(opening);
          return new Expr("cast", this.written(type), parseStream(contents.slice(parts.pos), this.options), this.tokens[start]);
        }
        // A bare @ in a result description is a type, not a broken address
        // expression. DATA/CODE interpretation belongs to the later consumer.
        const body = head === "return" && contents.length === 1 && contents[0].text === "@"
          ? [new Expr("type_form", "@", [], contents[0])]
          : parseStream(contents, this.options);
        return new Expr("frame", head, body, this.tokens[start]);
      }
      if (OPEN.has(token.text)) depth += 1;
      else if (CLOSE.has(token.text)) depth -= 1;
      if (!depth && BINARY.has(token.text)) return null;
    }
    return null;
  }
  expression(minimum = 0, conditionalArm = false) {
    if (minimum === 0) {
      const frame = this.structuralFrame();
      if (frame) return frame;
    }
    const token = this.take();
    let left;
    if (formFor(this.operators, token, "prefix")) left = this.unary(token);
    else if (LITERALS.has(token.kind)) left = new Expr(token.kind, token.text, [], token);
    else if (token.kind === "name") {
      if (token.text === "type" && this.peek()?.text === "@" && attached(token, this.peek())) {
        this.take();
        left = new Expr("name", "type@", [], token);
      } else left = new Expr("name", token.text, [], token);
    }
    else if (token.text === "\\") {
      left = attached(token, this.peek()) ? this.lexicalPath(token) : new Expr("lexical_scope", null, [], token);
    }
    else if (PREFIX.has(token.text)) left = this.unary(token);
    else if (token.text === "(" || token.text === "[") {
      const inner = this.region(token);
      if (token.text === "[" && inner.length === 1 && this.peek()
          && (BINARY.has(inner[0].text) || inner[0].text === "\\")) {
        if (!attached(this.previous(), this.peek()))
          throw new LMXParseError("a unary matrix operator must adjoin its operand", token);
        left = new Expr("matrix_operation", "[" + inner[0].text + "]", [this.expression(170)], token);
      } else left = token.text === "(" ? this.occurrence(token, inner) : null;
      left ||= new Expr(token.text === "(" ? "group" : "array", null,
        regionFields(inner, token.text === "[" ? {...this.options, arrayElements: true} : this.options), token);
    } else throw new LMXParseError("unsupported expression start " + pythonRepr(token.text), token);
    while (this.peek()) {
      const following = this.peek(), op = following.text, previous = this.previous();
      if (op === ":" && conditionalArm && !attached(previous, following)
          && !attached(following, this.peek(1))) break;
      if (op === "[" && this.peek(2)?.text === "]"
          && (BINARY.has(this.peek(1)?.text) || this.peek(1)?.text === "\\")) {
        const operator = this.peek(1), closing = this.peek(2);
        const powers = BINARY.get(operator.text) || [120, 121];
        if (powers[0] < minimum) break;
        if (attached(previous, following) || attached(closing, this.peek(3)))
          throw new LMXParseError("a binary matrix operator requires spaces on both sides", following);
        this.take(); this.take(); this.take();
        left = new Expr("matrix_operation", "[" + operator.text + "]",
          [left, this.expression(powers[1], conditionalArm)], following);
        continue;
      }
      if (op === ":" && left.kind === "name") {
        if (!attached(previous, following)) {
          if (USER_BP < minimum) break;
          this.take();
          const type = this.typeAfter(following), next = this.peek();
          const value = next && ![",", ";", ")", "]", "}"].includes(next.text)
            ? [this.expression(USER_BP + 1)] : [];
          left = new Expr("declaration", left.value, [type, ...value], left.token);
        } else {
          if (minimum > 0) break;
          this.take();
          const rest = this.tokens.slice(this.pos);
          this.pos = this.tokens.length;
          left = new Expr("frame", left.value, parseStream(rest, this.options), left.token);
        }
        continue;
      }
      if (["(", "["].includes(op)) {
        if (!attached(previous, following) || CALL_BP < minimum) break;
        if (op === "[" && left.kind === "array" && this.options.arrayElements) break;
        this.take();
        const contents = this.region(following);
        // a square suffix takes one element (its index is one expression); the square call of a callable is no form of LMX
        if (op === "(") left = new Expr("call", null, [left, ...actuals(contents, this.options)], following);
        else left = new Expr("element", null, [left, parseExpression(contents, this.options)], following);
        continue;
      }
      if (op === "\\") {
        if (!attached(previous, following) || PATH_BP < minimum) break;
        this.take();
        left = this.joinedPath(left, this.step(following), following);
        continue;
      }
      const suffix = ["@", "++", "--"].includes(op) || formFor(this.operators, following, "suffix");
      if (suffix && attached(previous, following)) {
        // `++` and `--` stand with the path in the table, `@` above it
        if ((op === "++" || op === "--" ? PATH_BP : DEREF_BP) < minimum) break;
        if (op === "@" && left.kind === "group" && this.peek(1)?.text === "("
            && attached(following, this.peek(1)))
          throw new LMXParseError("'()@()' does not form a binary operator", following);
        this.take();
        left = new Expr("postfix", op, [left], following);
        continue;
      }
      if (op === "." && this.peek(1)?.text === "(" && attached(following, this.peek(1))) {
        if (USER_BP < minimum) break;
        this.take();
        const opening = this.take(), inner = this.region(opening);
        const depth = parseExpression(inner, this.options), closing = this.previous(), operation = this.take();
        if (!attached(closing, operation)) throw new LMXParseError("depth must adjoin its operation", operation);
        const powers = BINARY.get(operation.text) || (formFor(this.operators, operation, "binary") ? [USER_BP, USER_BP + 1] : null);
        if (!powers) throw new LMXParseError("unregistered depth operation", operation);
        if (attached(previous, following) || attached(operation, this.peek()))
          throw new LMXParseError("a binary depth operation requires spaces on both sides", following);
        left = new Expr("depth_operation", ".", [depth,
          new Expr("binary", operation.text, [left, this.expression(powers[1])], operation)], following);
        continue;
      }
      if (op === "?") {
        if (20 < minimum) break;
        if (attached(previous, following) || attached(following, this.peek(1)))
          throw new LMXParseError("a conditional operator requires spaces on both sides", following);
        this.take();
        const yes = this.expression(0, true), beforeColon = this.previous(), colon = this.take();
        if (colon.text !== ":") throw new LMXParseError("a conditional expression needs ':'", colon);
        if (attached(beforeColon, colon) || attached(colon, this.peek()))
          throw new LMXParseError("a conditional separator requires spaces on both sides", colon);
        left = new Expr("conditional", null, [left, yes, this.expression(20, conditionalArm)], following);
        continue;
      }
      const powers = BINARY.get(op) || (formFor(this.operators, following, "binary") ? [USER_BP, USER_BP + 1] : null);
      if (!powers || powers[0] < minimum) break;
      // In storage, `a -b` is a followed by the unary expression -b.
      // parseExpression still rejects the resulting two-element stream.
      if (PREFIX.has(op) && !attached(previous, following) && attached(following, this.peek(1))) break;
      if (attached(previous, following) || attached(following, this.peek(1)))
        throw new LMXParseError("a binary operator requires spaces on both sides", following);
      this.take();
      left = new Expr("binary", op, [left, this.expression(powers[1], conditionalArm)], following);
    }
    return left;
  }
}

/** A stream is an ordered list of values/expressions, never one implicit expression. */
export function parseStream(tokens, options = {}) {
  balanced(tokens);
  const parser = new ExpressionParser(tokens, options), fields = [];
  while (parser.peek()) {
    if ([",", ";"].includes(parser.peek().text)) { parser.take(); continue; }
    fields.push(parser.expression());
  }
  return fields;
}

function regionFields(tokens, options) {
  const segments = splitTopLevel(tokens);
  if (segments.length === 1) return parseStream(tokens, options);
  if (!segments.at(-1).length) segments.pop();
  // The grouper removes single-element wrappers (semantics 6.1 and 7.6.1): a segment of one field is that field.
  // A segment of several fields, or an empty one (a missing position, grammar 2.3), stays one anonymous Structure.
  return segments.map(segment => {
    const fields = parseStream(segment, options);
    return fields.length === 1 ? fields[0] : new Expr("group", "segment", fields, segment[0]);
  });
}

function actuals(tokens, options) {
  return regionFields(tokens, options).map(field =>
    field.kind === "binary" && field.value === ":=" && field.args[0].kind === "name"
      ? new Expr("named", field.args[0].value, [field.args[1]], field.args[0].token) : field);
}

/** Parse exactly one expression. Use parseStream for storage or argument streams. */
export function parseExpression(tokens, options = {}) {
  if (!tokens.length) throw new LMXParseError("expected an expression");
  balanced(tokens);
  const parser = new ExpressionParser(tokens, options), expression = parser.expression();
  if (parser.peek()) throw new LMXParseError("unexpected token " + pythonRepr(parser.peek().text) + " after expression", parser.peek());
  return expression;
}
