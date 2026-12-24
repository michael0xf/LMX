/** Display ranges only: no DOM, generated HTML, name lookup or source execution. */
import { scanHighlight } from "./lexer.mjs?v=55";

/** Recognize only the language tags and source extensions used by this reader. */
export function isLmxLanguage(language) {
  return typeof language === "string" && /^\.?(?:lmx|lm2|lm3)$/i.test(language.trim());
}

/**
 * Return ordered {start,end,kind} ranges covering the exact UTF-16 source.
 * Heads and calls are visual hints from the next written ':' or '(' on the
 * same physical line. Their names are not keywords or resolved declarations.
 */
export function highlightSource(text) {
  const spans = scanHighlight(text);
  for (let index = 0; index < spans.length; index += 1) {
    const current = spans[index];
    if (current.kind !== "name") continue;
    let following = index + 1;
    if (spans[following]?.kind === "plain"
        && /^[^\S\r\n]*$/u.test(text.slice(spans[following].start, spans[following].end))) {
      following += 1;
    }
    const next = spans[following];
    if (next?.kind !== "punctuation" && next?.kind !== "operator") continue;
    const punct = text.slice(next.start, next.end);
    if (punct === "::" && next.start >= current.end) {
      current.kind = "signature";
      continue;
    }
    if (next.end !== next.start + 1) continue;
    // A colon right after a name heads a Frame (grammar). In `name :TYPE value` the colon touches the type and not the name
    // (grammar: single_declaration ::= name horizontal_space+ ":" type_head), so that name is declared, not a head.
    if (text[next.start] === ":") {
      const touchesType = next.start + 1 < text.length && !/\s/u.test(text[next.start + 1]);
      if (next.start === current.end || !touchesType) current.kind = "head";
    }
    else if ((text[next.start] === "(" || text[next.start] === "[") && next.start >= current.end) current.kind = "call";
  }

  // Classification needs token boundaries; after it, adjacent same-color
  // spans can share a DOM wrapper. Compact in place for large adapter files.
  let used = 0;
  for (let index = 0; index < spans.length; index += 1) {
    const current = spans[index];
    const previous = used ? spans[used - 1] : null;
    if (previous?.kind === current.kind && previous.end === current.start) {
      previous.end = current.end;
    } else {
      spans[used++] = current;
    }
  }
  spans.length = used;
  return spans;
}
