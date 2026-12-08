/*! LMX | (c) 2026 Mikhail Kravchenko | MIT License */
/** Shared display-language routing. This module contains no parser or grammar. */
export const languageAliases = Object.freeze({
  c: ["c", "h", "c99", "inc", "inl"],
  cpp: ["cpp", "c++", "cc", "cxx", "hh", "hpp", "h++", "hxx"],
  csharp: ["csharp", "c#", "cs", "dotnet"],
  java: ["java"],
  python: ["python", "py", "py3"],
  javascript: ["javascript", "js", "mjs", "cjs"],
  typescript: ["typescript", "ts", "mts", "cts"],
  go: ["go"],
  rust: ["rust", "rs"],
  haskell: ["haskell", "hs"],
  scala: ["scala", "sc"],
  erlang: ["erlang", "erl", "hrl"],
  json: ["json", "webmanifest"],
  lisp: ["lisp", "common-lisp", "commonlisp", "cl", "lsp", "elisp", "emacs", "emacs-lisp"],
  perl: ["perl", "pl", "pm"],
  julia: ["julia", "jl"],
  bash: ["bash", "sh", "shell"],
  ebnf: ["ebnf"],
});

const aliases = new Map();
for (const [language, labels] of Object.entries(languageAliases)) {
  Object.freeze(labels);
  for (const label of labels) {
    if (aliases.has(label)) throw new Error("Ambiguous display-language label: " + label);
    aliases.set(label, language);
  }
}

/** Canonical Prism component ID, or null. No content-based language guessing. */
export function normalizeLanguage(language) {
  return typeof language === "string"
    ? aliases.get(language.trim().toLowerCase().replace(/^\./, "")) || null : null;
}

export function isPrismLanguage(language) {
  return normalizeLanguage(language) !== null;
}

export function isCLanguage(language) {
  const canonical = normalizeLanguage(language);
  return canonical === "c" || canonical === "cpp";
}
