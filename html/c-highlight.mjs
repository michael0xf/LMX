/** C display ranges only: no HTML, source execution or syntax acceptance. */
import Prism from "./vendor/prism-1.30.0/prism-c.mjs";

// Include C99 wide-literal prefixes in the same colour as their literal.
// These objects are also used inside the upstream macro grammar.
Prism.languages.c.string.pattern = /(?:\bL)?"(?:\\(?:\r\n|[\s\S])|[^"\\\r\n])*"/;
Prism.languages.c.char.pattern = /(?:\bL)?'(?:\\(?:\r\n|[\s\S])|[^'\\\r\n]){0,32}'/;

// Prism's C grammar includes scalar types among keywords. Give those words
// their requested type colour; restrict is a C99 keyword missing upstream.
Prism.languages.c.keyword = [Prism.languages.c.keyword, /\brestrict\b/];
Prism.languages.c["class-name"] = [Prism.languages.c["class-name"], {
  pattern: /(\bunion\s+)\w+/,
  lookbehind: true,
}];
Prism.languages.insertBefore("c", "keyword", {
  type: /\b(?:void|char|short|int|long|float|double|signed|unsigned|_Bool|_Complex|_Imaginary)\b/,
});

export function isCLanguage(language) {
  return typeof language === "string" && /^\.?(?:c|h|c99|inc|inl)$/i.test(language.trim());
}

function tokenKind(token, inherited) {
  switch (token.type) {
    case "type":
    case "class-name": return "type";
    case "keyword": return "keyword";
    case "function": return "function";
    case "number": return "number";
    case "string":
    case "char": return "string";
    case "comment": return "comment";
    case "directive":
    case "directive-hash": return "preprocessor";
    case "operator": return "operator";
    case "punctuation": return "punctuation";
    case "macro-name":
      return [token.alias].flat().includes("function") ? "function" : "name";
    case "constant": return "name";
    // The macro/expression containers are not one uniformly coloured range.
    // Nested strings, comments, types and numbers keep their own categories.
    default: return inherited;
  }
}

/** Ordered, non-overlapping {start,end,kind} ranges over the original UTF-16. */
export function highlightSource(text) {
  if (typeof text !== "string") throw new TypeError("C source must be a string");
  const spans = [];
  let offset = 0;
  function visit(value, inherited = "name") {
    if (typeof value === "string") {
      if (!value.length) return;
      const end = offset + value.length;
      const previous = spans[spans.length - 1];
      if (previous?.kind === inherited && previous.end === offset) previous.end = end;
      else spans.push({ start: offset, end, kind: inherited });
      offset = end;
    } else if (Array.isArray(value)) {
      for (const item of value) visit(item, inherited);
    } else {
      visit(value.content, tokenKind(value, inherited));
    }
  }
  visit(Prism.tokenize(text, Prism.languages.c));
  if (offset !== text.length) throw new Error("C display ranges lost source text");
  return spans;
}
