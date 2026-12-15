#!/usr/bin/env node
import { readFileSync } from "node:fs";
import { lex, sourceComments, parseSource, parseExpression, parseStream, stringify, LMXParseError } from "./index.mjs";

const HELP = `Usage: node lmx-dev/js-parser/cli.mjs [--mode MODE] [--compact] [FILE|-]

MODE: source (default), tokens, expression, stream, comments
Read UTF-8 source from FILE or stdin and print JSON. Integer literal values
are exact decimal strings. No LMX code is executed.
Exit codes: 0 success, 1 parse error, 2 command/input error.
`;

function options(args) {
  const result = { mode: "source", compact: false, input: "-", help: false };
  let inputSeen = false;
  for (let index = 0; index < args.length; index += 1) {
    const arg = args[index];
    if (arg === "--help" || arg === "-h") result.help = true;
    else if (arg === "--compact") result.compact = true;
    else if (arg === "--mode") {
      result.mode = args[++index];
      if (!["source", "tokens", "expression", "stream", "comments"].includes(result.mode)) {
        throw new Error("--mode must be source, tokens, expression, stream or comments");
      }
    } else if (arg.startsWith("-") && arg !== "-") {
      throw new Error(`unknown option: ${arg}`);
    } else {
      if (inputSeen) throw new Error("pass one source file, or - for stdin");
      result.input = arg;
      inputSeen = true;
    }
  }
  return result;
}

try {
  const config = options(process.argv.slice(2));
  if (config.help) process.stdout.write(HELP);
  else {
    const source = config.input === "-" ? "<stdin>" : config.input;
    const bytes = readFileSync(config.input === "-" ? 0 : config.input);
    let text;
    try {
      // Retain a BOM as source text; reject broken UTF-8 rather than replacing it.
      text = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(bytes);
    } catch {
      throw new Error(`${source}: invalid UTF-8 source`);
    }
    const result = config.mode === "source" ? parseSource(text, source)
      : config.mode === "tokens" ? lex(text, source)
      : config.mode === "comments" ? sourceComments(text, source)
      : config.mode === "stream" ? parseStream(lex(text, source), { sourceText: text })
      : parseExpression(lex(text, source), { sourceText: text });
    process.stdout.write(stringify(result, config.compact ? 0 : 2) + "\n");
  }
} catch (error) {
  process.stderr.write((error instanceof LMXParseError ? String(error) : error.message) + "\n");
  process.exitCode = error instanceof LMXParseError ? 1 : 2;
}
