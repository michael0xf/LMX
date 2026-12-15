/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
// A narrow Markdown extension: only plain details/summary pairs become HTML.
// Their contents still use the normal Markdown parser with raw HTML disabled.
const installed = new WeakSet();
const contextKey = Symbol("lmxDetailsContext");
const rejectedKey = Symbol("lmxDetailsRejected");

function lineText(state, line) {
  return state.src.slice(state.bMarks[line] + state.tShift[line], state.eMarks[line]);
}

function summaryAt(state, startLine, endLine) {
  let line = startLine;
  while (line < endLine && state.isEmpty(line)) line++;
  if (line >= endLine || state.sCount[line] < state.blkIndent
      || state.sCount[line] - state.blkIndent >= 4) return null;
  const firstLine = line;
  let text = lineText(state, line);
  if (!text.startsWith("<summary>")) return null;
  text = text.slice("<summary>".length);
  const parts = [];
  for (; line < endLine; line++) {
    if (!state.isEmpty(line) && state.sCount[line] < state.blkIndent) return null;
    const close = text.indexOf("</summary>");
    if (close >= 0) {
      if (text.slice(close + "</summary>".length).trim()) return null;
      parts.push(text.slice(0, close));
      return { content: parts.join("\n").trim(), map: [firstLine, line + 1] };
    }
    if (text.includes("<details>") || text.includes("</details>")) return null;
    parts.push(text);
    if (line + 1 < endLine) text = lineText(state, line + 1);
  }
  return null;
}

export function installDetailsBlocks(parser) {
  if (installed.has(parser)) return;
  installed.add(parser);
  const terminates = { alt: ["paragraph", "reference", "blockquote", "list"] };

  parser.block.ruler.before("html_block", "lmx_details_end", (state, startLine, endLine, silent) => {
    const context = state[contextKey];
    if (!context || state.sCount[startLine] - context.indent >= 4
        || lineText(state, startLine).trimEnd() !== "</details>") return false;
    // Let a closing delimiter end a lazy list paragraph, then let the outer
    // block parser consume it. A delimiter inside a quote or code stays text.
    if (silent) return true;
    if (state.blkIndent !== context.indent || state.level !== context.level
        || state.parentType !== "lmx_details") return false;
    context.close = startLine;
    state.line = endLine;
    return true;
  }, terminates);

  parser.block.ruler.before("html_block", "lmx_details", (state, startLine, endLine, silent) => {
    if (state.sCount[startLine] - state.blkIndent >= 4
        || lineText(state, startLine).trimEnd() !== "<details>"
        || state[rejectedKey]?.has(state.bMarks[startLine])) return false;
    const summary = summaryAt(state, startLine + 1, endLine);
    if (!summary) return false;
    if (silent) return true;

    const previous = {
      context: state[contextKey], parentType: state.parentType,
      level: state.level, line: state.line, tight: state.tight,
      tokenCount: state.tokens.length,
    };
    const opening = state.push("details_open", "details", 1);
    opening.map = [startLine, 0];
    const summaryOpen = state.push("summary_open", "summary", 1);
    summaryOpen.map = summary.map;
    const inline = state.push("inline", "", 0);
    inline.content = summary.content;
    inline.map = summary.map;
    inline.children = [];
    state.push("summary_close", "summary", -1);

    const context = { indent: state.blkIndent, level: state.level, close: null };
    state[contextKey] = context;
    state.parentType = "lmx_details";
    // Reuse block parsing rather than scan raw lines: fences, nested lists and
    // nested details decide where their own contents end before a close is read.
    state.md.block.tokenize(state, summary.map[1], endLine);
    state[contextKey] = previous.context;
    state.parentType = previous.parentType;
    state.tight = previous.tight;

    if (context.close === null) {
      state.tokens.length = previous.tokenCount;
      state.level = previous.level;
      state.line = previous.line;
      (state[rejectedKey] ||= new Set()).add(state.bMarks[startLine]);
      return false;
    }
    state.push("details_close", "details", -1);
    state.line = context.close + 1;
    opening.map[1] = state.line;
    return true;
  }, terminates);
}
