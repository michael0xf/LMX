# LMX_semantics.en.md against the author's texts: scope, values, names, types, construction (texts, 23 December 2026)

Portion 3: `docs/spec/LMX_semantics.en.md` (`O`), lines 52-780. Read, long paragraphs to their first 1300 characters; nothing of this list is edited.
`S` is `html/LMX_semantics.en.md`, `B` is `LMX_blog/`. Other places were found by search in `docs/spec`, English side.

## 1. Contradicts him

| # | Ours, with all the places found | His |
| --- | --- | --- |
| 1 | The name belongs to the slot. O:171 «Replacing a stored pointer changes a slot's content, not its name.»; O:434 «It preserves the selected structure's name and previous `parent`.» | S:2039 «There is no separate slot name to preserve or register.»; S:2242, 2282. O:444, 2920, 3160 already follow him |
| 2 | O:596 «an active DATA Array remains shared by calls under the retained-DATA rule» | S:1843 «The call owns its input place.»; S:1429. The retained-DATA rule stands in no text of his I found |
| 3 | An input left out may be filled only by `context`. O:606 «[autofill](#binding-autofill) may fill it only with receiving `context` permission»; O:1570, O:1687 | S:3517 «A value from an active frame for the same lexical declaration.» stands before; S:3540 «A value in an already reached place of the active lexical DATA or CODE owner needs no `context` modifier.» O:2156 already follows him |

## 2. A ban, a permission or a mechanism he never gave

| # | Ours | Note |
| --- | --- | --- |
| 4 | O:694 «In an argument position, `@: 6535` can supply a finished typed value.» | Of the same kind as `int: 5455…`, which you ruled out. Not found in his texts |
| 5 | O:510 «A more specific type always satisfies a more general type. The converse does not hold.» | Not found in his texts. S:1322 checks the fields that Consumer uses, S:1326-1328 likewise. Lower confidence: it may be a summary, not a rule |
| 6 | A blank line acts at «virtual level −1». O:735; our LMX_grammar.en:677, 1222; kernel-implementation.en:167 | S:298 «resets the level to 0, as `---` does at level 0»; his grammar:598. The effect is the same; the level −1 is ours |

## 3. Describes what is no longer there

| # | Ours | Today |
| --- | --- | --- |
| 7 | O:131 «the generated C of the kernel also holds the translated LMX code that builds its graph» | Since b974118bc the binary reads `lmx.lmx` at its start (`seed/README.md`) |
| 8 | O:450 the lexical reference is passed «as mandatory parameter `Lmx *node`» | S:3381 «Native entry addresses and generated C function signatures are determined by actual calls». I found no such parameter in the kernel's sources |

## A question for `opus`: the tool that repeats a graph

CORE:94-97 and 810-815 and kernel-implementation.en:152 say that the kernel's own start is built by the class of the graph tool. Since b974118bc it reads its text, as every
program does. The author's order for the tool (B `2026-12-20-kernel-graph-built-by-commands`) stands, and `graph_tool.lm2` is in the kernel. What should these places say: that the
tool exists and the kernel's start does not use it today? I have not touched them.

## Next portion

O:2583-3190.
