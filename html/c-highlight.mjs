/** Source display ranges only: no HTML, source execution or syntax acceptance. */
import Prism from "./vendor/prism-1.30.0/prism-languages.mjs?v=47";
import { normalizeLanguage } from "./code-languages.mjs?v=47";
export { normalizeLanguage, isPrismLanguage, isCLanguage } from "./code-languages.mjs?v=47";

// Standard type spellings have a separate colour. An arbitrary foo_t is not
// evidence of a typedef; neither this adapter nor Prism resolves C scopes.
const scalarTypes = /\b(?:void|char|short|int|long|float|double|signed|unsigned|_Bool|_Complex|_Imaginary|bool)\b/;
const standardTypes = /\b(?:size_t|ptrdiff_t|wchar_t|wint_t|sig_atomic_t|fpos_t|time_t|clock_t|div_t|ldiv_t|lldiv_t|jmp_buf|va_list|FILE|fenv_t|fexcept_t|mbstate_t|wctrans_t|wctype_t|float_t|double_t|u?int(?:8|16|32|64|_least(?:8|16|32|64)|_fast(?:8|16|32|64)|ptr|max)_t)\b/;
Prism.languages.c["class-name"] = {
  pattern: /(\b(?:enum|struct|union)\s+(?:__attribute__\s*\(\([\s\S]*?\)\)\s*)?)\w+/,
  lookbehind: true,
};
Prism.languages.cpp["class-name"].push({
  pattern: /(\bunion\s+)\w+/,
  lookbehind: true,
}, {
  pattern: /(\bstd\s*::\s*)(?:function|basic_string|string|string_view|vector|array|span|unique_ptr|shared_ptr|weak_ptr|tuple|optional|variant|pair)\b/,
  lookbehind: true,
});
for (const language of ["c", "cpp"]) {
  const grammar = Prism.languages[language];
  // Keep a literal's encoding prefix inside the same string/character range.
  grammar.string.pattern = language === "c"
    ? /(?:\bL)?"(?:\\(?:\r\n|[\s\S])|[^"\\\r\n])*"/
    : /(?:\b(?:u8|u|U|L))?"(?:\\(?:\r\n|[\s\S])|[^"\\\r\n])*"/;
  grammar.char.pattern = language === "c"
    ? /(?:\bL)?'(?:\\(?:\r\n|[\s\S])|[^'\\\r\n]){0,32}'/
    : /(?:\b(?:u8|u|U|L))?'(?:\\(?:\r\n|[\s\S])|[^'\\\r\n]){0,32}'/;
  grammar.keyword = [grammar.keyword, /\brestrict\b/];
  Prism.languages.insertBefore(language, "keyword", {
    type: language === "cpp" ? [scalarTypes, standardTypes, /\b(?:char8_t|char16_t|char32_t)\b/] : [scalarTypes, standardTypes],
  });
  // C++ extends a cloned C grammar upstream. Its macro expression must use
  // the same adapted grammar as ordinary C++ code, including nested literals.
  Prism.languages[language].macro.inside.expression.inside = Prism.languages[language];
}
Prism.languages.cpp["raw-string"].pattern = /(?:\b(?:u8|u|U|L))?R"([^()\\ ]{0,16})\([\s\S]*?\)\1"/;

// These are explicit language type spellings, not capitalization/suffix guesses.
// Upstream grammars often classify both types and built-in calls as "builtin",
// or place primitive types in the keyword category. Keep their visual meanings
// consistent with C while leaving ordinary identifiers alone.
const primitiveTypes = {
  java: /^(?:boolean|byte|char|double|float|int|long|short|void)$/,
  csharp: /^(?:bool|byte|char|decimal|double|dynamic|float|int|long|object|sbyte|short|string|uint|ulong|ushort|void)$/,
  rust: /^(?:bool|char|f(?:32|64)|[ui](?:8|16|32|64|128|size)|str)$/,
  typescript: /^(?:any|bigint|boolean|never|number|object|string|symbol|unknown|void|Array|Function|Promise)$/,
  go: /^(?:bool|byte|complex(?:64|128)|error|float(?:32|64)|u?int(?:8|16|32|64)?|rune|string|uintptr)$/,
  python: /^(?:bool|bytearray|bytes|complex|dict|float|frozenset|int|list|memoryview|object|range|set|slice|str|tuple|type)$/,
  scala: /^(?:Any|AnyRef|AnyVal|Boolean|Byte|Char|Double|Float|Int|Long|Nothing|Short|String|Unit)$/,
  haskell: /^(?:Bool|Char|Double|Either|Float|IO|Int|Integer|Maybe|Ordering|Rational|String|Word)$/,
};
Prism.languages.insertBefore("julia", "keyword", {
  type: /\b(?:Any|Bool|Char|Float(?:16|32|64)|Int(?:8|16|32|64|128)?|UInt(?:8|16|32|64|128)?|Integer|Number|Real|String|Symbol|Nothing|Tuple|Vector|Matrix|Array|Dict|Set|Function)\b/,
  "type-declaration": {
    pattern: /(\b(?:struct|abstract\s+type|primitive\s+type)\s+)[A-Za-z_]\w*/,
    lookbehind: true, alias: "class-name",
  },
});
Prism.languages.insertBefore("haskell", "constant", {
  type: /\b(?:Bool|Char|Double|Either|Float|IO|Int|Integer|Maybe|Ordering|Rational|String|Word)\b/,
});
Prism.languages.insertBefore("haskell", "operator", {
  // A simple definition with at least one argument is unambiguously a function;
  // a type signature alone may instead describe an ordinary value.
  "function-definition": { pattern: /(^[\t ]*)[a-z_][\w']*(?=[\t ]+(?:[a-z_][\w']*[\t ]+)+=)/m, lookbehind: true, alias: "function" },
});
Prism.languages.insertBefore("scala", "keyword", {
  "type-declaration": { pattern: /(\b(?:class|trait|enum)\s+)[A-Za-z_]\w*/, lookbehind: true, alias: "class-name" },
  "function-declaration": { pattern: /(\bdef\s+)[A-Za-z_]\w*/, lookbehind: true, alias: "function" },
});
for (const language of ["python", "scala", "julia", "perl"]) {
  // Recognize calls after strings, comments, declarations and keywords have
  // already been tokenized. This does not infer the type of the callee.
  Prism.languages.insertBefore(language, "punctuation", {
    "function-call": { pattern: /\b[A-Za-z_]\w*!?(?=\s*\()/, alias: "function" },
  });
}
Prism.languages.insertBefore("lisp", "keyword", {
  "type-declaration": {
    pattern: /(\(\s*)(?:defclass|defstruct|deftype|define-condition)\s+[^\s()]+/i,
    lookbehind: true,
    inside: { keyword: /^(?:defclass|defstruct|deftype|define-condition)\b/i, "class-name": /[^\s()]+/ },
  },
  "function-declaration": {
    pattern: /(\(\s*)(?:defgeneric|defmethod)\s+[^\s()]+/i,
    lookbehind: true,
    inside: { keyword: /^(?:defgeneric|defmethod)\b/i, function: /[^\s()]+/ },
  },
  "common-lisp-keyword": {
    pattern: /(\(\s*)(?:block|case|catch|cond|defparameter|do|dolist|dotimes|ecase|etypecase|flet|function|handler-case|incf|labels|let\*?|loop|multiple-value-bind|progn|quote|return-from|setf|tagbody|the|throw|typecase|unwind-protect)(?=[\s)])/i,
    lookbehind: true, alias: "keyword",
  },
});

const nullLiteralKeywords = {
  cpp: "nullptr", javascript: "null", typescript: "null", java: "null", csharp: "null", scala: "null",
};

function tokenKind(token, inherited, language) {
  if (["keyword", "builtin", "constant"].includes(token.type)
      && typeof token.content === "string" && primitiveTypes[language]?.test(token.content)) return "type";
  switch (token.type) {
    case "type":
    case "class-name": return "type";
    case "keyword":
      if (token.content === nullLiteralKeywords[language]) return "constant";
      // Unlike null, JavaScript's undefined is an ordinary, shadowable name.
      if (["javascript", "typescript"].includes(language) && token.content === "undefined") return "name";
      return "keyword";
    case "boolean":
      if (language === "go" && token.content === "_") return "name";
      // Shell true/false are commands, not literal values.
      return language === "bash" ? "function" : "constant";
    case "null": return language === "json" ? "constant" : inherited;
    case "function": return "function";
    case "car": return "function";
    case "builtin":
      if (language === "typescript") return "name"; // console is an object, not a type.
      if (language === "haskell" && /^(?:maxBound|minBound|otherwise|pi|undefined)$/.test(token.content)) return "name";
      return ["bash", "go", "haskell", "python"].includes(language) ? "function" : inherited;
    case "number": return "number";
    case "string":
    case "char":
    case "string-property":
    case "regex":
    case "regex-source":
    case "regex-delimiter":
    case "regex-flags":
    case "format-string":
    case "format-spec": return "string";
    case "comment": return "comment";
    case "directive":
    case "directive-hash":
    case "preprocessor":
    case "shebang":
    case "hashbang": return "preprocessor";
    case "operator": return "operator";
    case "punctuation": return "punctuation";
    case "macro-name":
      return [token.alias].flat().includes("function") ? "function" : "constant";
    case "macro": return language === "rust" ? "function" : inherited;
    case "constant": return "constant";
    case "environment": return "name"; // A shell environment variable can change.
    // The macro/expression containers are not one uniformly coloured range.
    // Nested strings, comments, types and numbers keep their own categories.
    default:
      for (const alias of [token.alias].flat()) {
        if (alias === "string") return "string";
        if (alias === "class-name") return "type";
        if (alias === "function") return "function";
        if (alias === "keyword") return "keyword";
        if (alias === "constant") return "constant";
        if (alias === "comment") return "comment";
        if (alias === "operator") return "operator";
        if (alias === "punctuation") return "punctuation";
      }
      return inherited;
  }
}

/** Ordered, non-overlapping {start,end,kind} ranges over the original UTF-16. */
export function highlightSource(text, language = "c") {
  if (typeof text !== "string") throw new TypeError("Source must be a string");
  const canonical = normalizeLanguage(language);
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
      visit(value.content, tokenKind(value, inherited, canonical));
    }
  }
  visit(canonical ? Prism.tokenize(text, Prism.languages[canonical]) : text);
  if (offset !== text.length) throw new Error("Source display ranges lost source text");
  return spans;
}
