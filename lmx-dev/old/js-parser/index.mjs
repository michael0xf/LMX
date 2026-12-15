/** Standalone syntax subset shared with lmx-dev/bootstrap/syntax.py. */
export {
  NumberLiteral, Token, SourceComment, Statement, Expr, LMXParseError, stringify,
} from "./model.mjs";
export { readNumber, lex, sourceComments, scanHighlight } from "./lexer.mjs";
export { highlightSource, isLmxLanguage } from "./highlight.mjs";
export { splitTopLevel } from "./regions.mjs";
export { parseSource } from "./source.mjs";
export { parseExpression } from "./expression.mjs";
