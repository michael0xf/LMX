# TEXT-CYCLE C — the `p0_roundtrip.py` tool: mechanics, printer, receipt status

Helper (C/G/H worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan `next_core_tasks_v3.md` #source-roundtrip-after-parser-20261129 (:483–501; the criterion :481);
`docs/spec/LMX_semantics.ru.md` #source-codec (:2667–2675), #from-lmx-contract (:2676–2680);
`docs/spec/kernel-implementation.ru.md` #codec (:1121–1143). Sibling: TEXT-CYCLE-D.md (the tree print itself).

## 1. What the tool does

| факт | файл:строка | чем проверено |
|---|---|---|
| The tool is «Round trip of the P0 print: source → P0 → print → P0 (→ print), for a parser corpus», «Working tool of coder (2026-11-27). Read-only for the corpus; writes only under OUT_DIR» | `steps/handoff/coder-20261129/coder-tools-20261129/p0_roundtrip.py:1–2` | Read |
| Usage: `p0_roundtrip.py GRAPH_EXE CORPUS_DIR OUT_DIR` | `p0_roundtrip.py:3`, `:20` | Read |
| Corpus selection: `sorted(n for n in os.listdir(corpus) if n.endswith(".lmx"))` — the `.lmx` names of ONE directory, flat, non-recursive | `p0_roundtrip.py:23` | Read |
| Per file it runs the parser three ways: `GRAPH_EXE 0 entry 0 -- p0 SRC` (print1), `-- p0 PRINT1` (print2), `-- p0 SRC nodes` and `-- p0 PRINT1 nodes` (node records of both) | `p0_roundtrip.py:10–12`, `:28`, `:38`, `:42–43` | Read |
| Comparisons: byte equality `src == print1`, `print1 == print2`, `nodes(src) == nodes(print1)` | `p0_roundtrip.py:40–44` | Read |
| Classification per file: `REFUSED` (rc1 ≠ 0) / `REPARSE_REFUSED` (rc2 ≠ 0) / `PRINT_DIFFERS` (print1 ≠ print2) / `NODES_DIFFER` / `SRC_DIFFERS` / `ROUNDTRIP_OK` | `p0_roundtrip.py:30–57` | Read |
| Receipts written under OUT_DIR only: `print1/<case>.txt` and one `roundtrip.tsv` (columns `case class rc1 rc2 src_eq_print1 print1_eq_print2 nodes_eq rc_nodes sha err1 err2`); stdout gets `CASES N` and one line per class | `p0_roundtrip.py:21`, `:35–37`, `:59–68` | Read |

So the tool's "text cycle" is: source → the parser's own P0 print → re-parse of that print → its print, plus a
node-record equality between the first parse and the re-parse. It is the instrument for the criterion's
«производственные расписки `исходник → P0 → печать → P0`» (plan :481), not for the norm's `toLmx`/`fromLmx` graph
cycle — the tool never builds a graph and never calls `toLmx`; «норма молчит» about which print the P0 receipt uses,
and this tool uses the parser's own dump print (§2).

## 2. Which printer it uses

| факт | файл:строка | чем проверено |
|---|---|---|
| `p0 FILE [lower-types] [flags|nodes|boundaries|bounds]` is dispatched at `lm_graph_main`; the words after the file are parsed by `lm_graph_p0_command`, each at most once, anything else = usage error | `selfbuild/src/l2src/l2_graph_tool.lm2:4951–4952` (dispatch), `:4360` (`fn: lm_graph_p0_command`), `:4378` (`nodes`) | Read |
| Mode 0 (no word) = «the parser's own, byte for byte»: `lm_graph_p0_file` prints `lm_p0_dump_alloc(doc)` to stdout | `l2_graph_tool.lm2:3186` (comment), `:3187` (`fn: lm_graph_p0_file`), `:3224–3226` (mode 0 branch) | Read |
| Mode 2 (`nodes`) = the node-record tree of `lm_graph_nodes_node` (kind class, head/body/fields, marks) | `l2_graph_tool.lm2:4377–4380` (mode := 2), `:3150–3184` (`lm_graph_nodes_node`) | Read |
| The dump is the P0 TREE diagnostic (`structure fields=N` / `frame head="…" body=…` / `atom "…"`), not LMX source text | `selfbuild/src/l2src/p0_parser.lm2:8686–8706` (`lm_p0_dump_alloc`), dump writer `lm_p0_dump_node` `:8644` | Read; smoke below |
| Windows probe artifact: the console print is CRLF (C text mode) and the self-check line `l2_eternal_driver: N checks, M roots` lands on STDOUT; on the Linux producers that line goes to stderr (the same-tree tool filters it there) | observed on the probe run; contrast `steps/handoff/coder-20261129/coder-tools-20261129/p0_same_tree.py:17` (strips `l2_eternal_driver` from stderr) | Run, `2>/dev/null` vs `2>&1 >/dev/null` |

## 3. Smoke sample (5 files, the Windows probe; the whole corpus NOT run per the task)

Probe binary: `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`
(1 867 749 bytes, mtime 4 Dec 2026 13:42 — the newest Windows `graph_trans-prod.exe` in `build2`,
the accepted stage of commit 47f6f8a11 «665 of 665 verdicts equal coder-ptrfix01 by name»).
Corpus: a 5-file copy of `tests/parser/current` sources in a temp dir (the tool is flat-dir).
Run: `python -I steps/handoff/coder-20261129/coder-tools-20261129/p0_roundtrip.py <EXE> <CORPUS> <OUT>`.

Result: `CASES 5 / REFUSED 2 / REPARSE_REFUSED 3` — full receipt saved at
`dev/pointer_forms/helper/p2911/probes/textcycle-c/roundtrip.tsv` (+ `print1/`):

| case | class | rc1 | rc2 | nodes | err |
|---|---|---|---|---|---|
| call_line_bracket_in_string.lmx | REPARSE_REFUSED | 0 | 1 | 0/1 | `P0 parse error 18 at 2:14: missing separator before quoted token` |
| call_line_string_with_paren.lmx | REPARSE_REFUSED | 0 | 1 | 0/1 | `P0 parse error 18 at 2:14: missing separator before quoted token` |
| empty_vertical_body.lmx | REPARSE_REFUSED | 0 | 1 | 0/1 | `P0 parse error 18 at 2:14: missing separator before quoted token` |
| group_two_level_drop_refused.lmx | REFUSED | 1 | — | — | `P0 parse error 13 at 5:5: source level decrease must be one step unless a tail cutter is used` |
| parenthesis_fence_trailing_text_refused.lmx | REFUSED | 1 | — | — | `P0 parse error 26 at 4:5: dash delimiter line must contain only the dash fence, whitespace, or a line comment` |

Mechanics observed: the two genuine refusal sources classify REFUSED as designed; every accepted source produces a
print1 that P0 refuses to re-read. print1 of `empty_vertical_body` is
`structure fields=1` / `  frame head="receiver" body=structure fields=0` (+ CRLF, + the `l2_eternal_driver` line on
stdout); error 18 fires at line 2 col 14 — the quote of `"receiver"` directly after `head=`. The tree dump is not LMX
text, so on this build the chain never reaches `PRINT_DIFFERS`/`NODES_DIFFER`/`SRC_DIFFERS`/`ROUNDTRIP_OK` for
accepted inputs, and the `nodes` equality leg fails for the same reason (the re-parse refuses). This is the tool's
mechanics on the current producer, not a recorded corpus result — see §4. It also means the «P0 → печать → P0»
receipt needs either a printer whose output is re-readable or a comparison of the printed forms as trees; the norm
does not name the print for this receipt («норма молчит»), and the graph-level cycle of the norm
(`toLmx` → `fromLmx`, plan :489–496) is a different, unimplemented path.

## 4. Receipt status — NO recorded results of this tool exist

| факт | файл:строка/путь | чем проверено |
|---|---|---|
| The class markers `ROUNDTRIP_OK/PRINT_DIFFERS/NODES_DIFFER/REPARSE_REFUSED` occur in the repo ONLY inside `p0_roundtrip.py` itself | `steps/handoff/coder-20261129/coder-tools-20261129/p0_roundtrip.py` | grep over `steps/`, `dev/pointer_forms/` (marker grep), plus `build2/coder-grammar-20261127`, `build2/opus-lw`, `build2/coder-probes` (no `roundtrip.tsv`, no `print1/` at depth ≤ 3) |
| The only `roundtrip.tsv` under `steps/` is a DIFFERENT instrument (columns `pass value seen data_sha256 graph_sha256` — the local-link graph probe), 4 lines | `steps/witnesses/opus-2912-local-link-20261203/roundtrip.tsv` | Read |
| The helper's own stage inventory records for the criterion item 5: «P0-расписки корпуса: 665 расписок широкого прогона 3 дек.» and, for the production `исходник → P0 → печать → P0` receipts, «записи нет» | `dev/pointer_forms/helper/p2911/GRAMMAR-STAGE-STATUS.md:28` | Read |
| The «665 расписок» are wide-set VERDICT receipts (362 of 665 matched the reference), not roundtrip receipts | `steps/witnesses/expression-grouping-20261203/README.md:126` | Read |
| Closest existing corpus receipt: `p0_same_tree.py` — the P0 trees of 4 769 files under five roots read by two Graph producers, word for word, 94 697 readings, 0 differences (29 Nov); same-tree, not round-trip | `steps/handoff/coder-20261129/coder-tools-20261129/p0_same_tree.py` (header), `steps/current.md:281–283` | Read |

Conclusion for C: the tool is present and its mechanics are as in §1–§2; the corpus receipt it exists to produce has
never been recorded on this machine (no `roundtrip.tsv` of its shape anywhere in `steps/` or the inspected `build2/`
tool trees), and the grammar-stage inventory already says so. The 5-file smoke (§3) is the only execution on record
here, run on the Windows probe `coder-ptrfix01`.
