/** Actual repository examples shared by Prism display tests; never executed. */
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

const project = fileURLToPath(new URL("../../", import.meta.url));
const require = createRequire(import.meta.url);
const md = require("../../html/vendor/markdown-it.min.js")();
const sha256 = value => createHash("sha256").update(value).digest("hex");

export const primaryComparison = "docs/spec/patterns/01_iterator_comparison.en.md";
export const comparisonCases = [
  {
    "language": "bash",
    "path": "docs/spec/patterns/examples/README.ru.md",
    "fenceIndex": 0,
    "label": "sh"
  },
  {
    "language": "c",
    "path": "html/operators/ui--text.en.md",
    "fenceIndex": 32,
    "label": "c"
  },
  {
    "language": "cpp",
    "path": "docs/spec/patterns/01_iterator_comparison.en.md",
    "fenceIndex": 3,
    "label": "cpp"
  },
  {
    "language": "csharp",
    "path": "docs/spec/patterns/01_iterator_comparison.en.md",
    "fenceIndex": 4,
    "label": "csharp"
  },
  {
    "language": "ebnf",
    "path": "docs/spec/LMX_grammar.en.md",
    "label": "ebnf"
  },
  {
    "language": "erlang",
    "path": "docs/spec/patterns/06_async_and_messages/088_structured_concurrency_comparision.en.md",
    "fenceIndex": 2,
    "label": "erlang"
  },
  {
    "language": "go",
    "path": "docs/spec/patterns/01_iterator_comparison.en.md",
    "fenceIndex": 6,
    "label": "go"
  },
  {
    "language": "haskell",
    "path": "docs/spec/patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.en.md",
    "fenceIndex": 1,
    "label": "haskell"
  },
  {
    "language": "java",
    "path": "docs/spec/patterns/01_iterator_comparison.en.md",
    "fenceIndex": 2,
    "label": "java"
  },
  {
    "language": "javascript",
    "path": "docs/spec/patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.en.md",
    "fenceIndex": 4,
    "label": "javascript"
  },
  {
    "language": "json",
    "path": "docs/spec/patterns/examples/SBCL_comparison/S04_comparision.md",
    "fenceIndex": 0,
    "label": "json"
  },
  {
    "language": "julia",
    "path": "docs/spec/patterns/examples/julia_comparison/J26_comparision.md",
    "fenceIndex": 3,
    "label": "julia"
  },
  {
    "language": "lisp",
    "path": "docs/spec/patterns/examples/SBCL_comparison/S22_comparision.md",
    "fenceIndex": 3,
    "label": "common-lisp"
  },
  {
    "language": "perl",
    "path": "docs/spec/patterns/examples/perl_comparison/library_comparisons/PI04_comparision.md",
    "fenceIndex": 1,
    "label": "perl"
  },
  {
    "language": "python",
    "path": "docs/spec/patterns/01_iterator_comparison.en.md",
    "fenceIndex": 1,
    "label": "python"
  },
  {
    "language": "rust",
    "path": "docs/spec/patterns/01_iterator_comparison.en.md",
    "fenceIndex": 7,
    "label": "rust"
  },
  {
    "language": "scala",
    "path": "docs/spec/patterns/09_functional_computation/098_execute_around_implementation_comparision.en.md",
    "fenceIndex": 2,
    "label": "scala"
  },
  {
    "language": "typescript",
    "path": "docs/spec/patterns/01_iterator_comparison.en.md",
    "fenceIndex": 5,
    "label": "typescript"
  }
];
export const aliasCases = [
  {
    "language": "lisp",
    "path": "docs/spec/patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md",
    "fenceIndex": 1,
    "label": "lisp"
  },
  {
    "language": "bash",
    "path": "docs/spec/C_ABI_TYPES_2026-11-29.md",
    "fenceIndex": 0,
    "label": "bash"
  }
];
export const rawLanguageCases = [
  {
    "language": "python",
    "path": "docs/spec/patterns/03_domain_and_persistence/examples/python/016_repository.py"
  },
  {
    "language": "csharp",
    "path": "docs/spec/patterns/01_ui_and_navigation/examples/csharp/001_mvc.cs"
  },
  {
    "language": "javascript",
    "path": "docs/spec/patterns/11_state_and_simulation_patterns/examples/javascript/107_dirty_flag.mjs"
  },
  {
    "language": "julia",
    "path": "docs/spec/patterns/examples/julia_comparison/source/julia/J01.jl"
  }
];

export function loadComparisonCase(definition) {
  const bytes = readFileSync(resolve(project, definition.path));
  const fences = md.parse(bytes.toString("utf8"), {}).filter(token => token.type === "fence");
  // Grammar examples can be inserted before the formal productions.
  const fenceIndex = definition.fenceIndex ?? fences.findIndex(
    item => item.info.trim().split(/\s+/)[0] === definition.label
  );
  const token = fences[fenceIndex];
  assert.ok(token, "Missing comparison fence: " + definition.path + " #" + (definition.fenceIndex ?? definition.label));
  assert.equal(token.info.trim().split(/\s+/)[0], definition.label, "Comparison fence label changed");
  return { ...definition, fenceIndex, text: token.content, openingLine: token.map[0] + 1,
    fileSha256: sha256(bytes), sourceSha256: sha256(token.content) };
}
