import { LMXParseError, pythonRepr } from "./model.mjs";

export const OPEN = new Map([["(", ")"], ["[", "]"], ["{", "}"]]);
export const CLOSE = new Map([...OPEN].map(([opening, closing]) => [closing, opening]));

export function balanced(tokens, { incomplete = false } = {}) {
  const opened = [];
  for (const token of tokens) {
    if (OPEN.has(token.text)) opened.push(token);
    else if (CLOSE.has(token.text)) {
      if (!opened.length || opened.at(-1).text !== CLOSE.get(token.text)) {
        throw new LMXParseError(`unmatched closing ${pythonRepr(token.text)}`, token);
      }
      opened.pop();
    }
  }
  if (opened.length && !incomplete) {
    throw new LMXParseError(`missing ${pythonRepr(OPEN.get(opened.at(-1).text))}`, opened.at(-1));
  }
  return opened;
}

/** Split one bounded region, preserving empty positions and all nested tokens. */
export function splitTopLevel(tokens, separators = new Set([";"])) {
  balanced(tokens);
  const pieces = [[]];
  let depth = 0;
  for (const token of tokens) {
    if (depth === 0 && separators.has(token.text)) {
      pieces.push([]);
      continue;
    }
    pieces.at(-1).push(token);
    if (OPEN.has(token.text)) depth += 1;
    else if (CLOSE.has(token.text)) depth -= 1;
  }
  return pieces;
}
