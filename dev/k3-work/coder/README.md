# coder: the folder of the new order (the author, 20 December 2026)

Only the files I change, under their paths, and `BASE` with the commit of `main` they start from (AGENT_RULES.md#agent-folders; the first line is the full name of the commit, as tools/k3_work.sh reads it).
A run takes its small copy of it: `sh tools/k3_work.sh run coder /tmp/k3-work-coder --wsl` — the commit of `BASE` (lmx-dev/kernel-3,
lmx-dev/bootstrap, tools/lmx_dev) with these files over it, about 10 MB, in the VM; two agents in one tree:
`sh tools/k3_work.sh run sonnet+coder /tmp/k3-work-both --wsl`. Then, in the VM:
`sh /tmp/k3-work-*/tools/lmx_dev/generations_wsl.sh /tmp/k3-work-*`.

## What is here, and in which state (20 December 2026, 12:10)

`BASE` = 23be43bbb (main of 12:17; f408b24b2 before: main changed one comment line of stub.lm2 in between).

| the file | what it changes against main | state |
| --- | --- | --- |
| `kernel-3/kernel/l1_graph.lm2` | ONE method reads a text for the translator: the Reader, then the Builder (`L1Graph\arena_bytes_count_refusal\read`); a refused document is left to the caller | generations equal on a tree with it (eac81b92…1127) |
| `kernel-3/kernel/tool.lm2` | the recipe and the sources read by the one method (until now the Reader alone: the tree of the walk was no other route's tree); THE PRODUCT IS TWO FILES: the C and `lmx.lmx`, what `sys.toLmx` writes of the graph that was translated; the check (LMX_TOOL_CHECK_TEXT): the file read back, its bytes against what was written, the text read again by the one method (what `sys.fromLmx` is), the root compared with the root the tool read — THE PROOF OF THE PAIR fromLmx(toLmx(root)) = root, cell for cell; the hash of the root before the translation and after it | written 12:10; its run is the next. Before this (the text was the bytes the tool read): the tool said THE SAME, 311,596 cells; generations equal |
| `kernel-3/kernel/stub.lm2` | `start` reads the text beside the program (the program's name with the ending `.lmx`) by the one method, and the root it gives is the graph of the Thread — EVERY program, the tool among them; `main` gives start argc and argv only; where the text cannot be read the program does not start and says why | written 12:10; its run is the next |
| `kernel-3/kernel/unit.lm2` | the seam, 29 lines against main: U4 (no start out of the environment on the operator's route) and U2 (a diagnostic that cannot be made is «could not work») | the four light checks |
| `kernel-3/tests/alike_probe.lm2`, `kernel-3/tests/tree_probe.lm2` | two probes: two texts root by root; the tree with and without the Builder | run by generation 2, 20 December |
| `tools/k3_work.sh` | the small checkout of a run | tried on Windows and in the VM (9.8 MB); the lead has it in `tools/` |
| `tools/lmx_dev/generations_wsl.sh` | the texts of the program compared; the check of the roots; the commit of a small checkout from its `.k3-work`; the bound of a run by `LMX_GENERATIONS_BOUND` (1800) | — |
| `tools/lmx_dev/natives_by_tool_wsl.sh` | the driver of proof 5, moved here from dev/k3-actors/coder/first-native | — |
| `tools/lmx_dev/USAGE.md` | the generation section: the texts, the switches | check-docs-edit: 8 pass |
| `dev/k3-actors/coder/README.md`, `dev/k3-actors/coder/probes/body_check.py` | the record of the task to 11:30; a probe of the text | — |

`kernel-3/kernel/translator.lm2` is no longer here: the tool compiles by the operator `sys.compile`, as on main.

## THE DESIGN OF THE START (the author, 20 December, by the lead — it replaces the one of an hour before)

«да, в introduction в html заявлено что граф сериализуется и восстанавливается, toLmx fromLmx описаны в документации подробно»;
«Не надо никакие настройки нигде хранить -- Live Graph сохраняется toLmx и из него же восстанавливается … мы его реализуем
_в точности как написано_». So (html/LMX_semantics.en.md, 15.3.3 and 15.3.4):

1. The text beside the C is what `sys.toLmx(@root)` writes of the graph that was translated, not the source bytes.
2. The start of every program, the tool too, is `sys.fromLmx(text)`: the Reader and the Builder. No length, no hash, no check
   in the start, no number to `main`: it gives the start argc and argv only. A text that cannot be read: the program does not
   start and says why.
3. What the check of the tool finds — `fromLmx(toLmx(root))` not equal to `root` — is a defect of toLmx: the first ones go
   to the lead (html 15.3.3: field order, shared references, names, typed values, comments, group boundaries).
4. No settings beside the graph: the seam of the operator's route reads no environment (U4; `LMX_FLAT_START` stays the
   shadow's test's, which is the one reader of it in kernel/unit.lm2).
5. The binding of compiled methods to their Structures (html 15.3.4) is the next piece, not this one.

ONE THING TO SAY: `sys.fromLmx` on main reads by the PARSER SERVICE (kernel/sys.lm2: `ParserService\arena_text_count\read`), which
no bare program has; the start and the check call the one method under it (`L1Graph\arena_bytes_count_refusal\read`: Reader,
Builder, and the refusal to say why). To move the operator itself is the switch that waits for Haiku's two writer forms
(l1_unit answers 67 with it today); the lead decides whether it goes into this commit.

## What these files NEED from other folders

- Nothing. (Until 12:00 the seam read Sonnet's `graph_places` of WalkState; it reads no field of the walk now.)
- **Haiku changes `kernel-3/kernel/l1_graph.lm2` too** (his X1, in his folder): the same file as my one method. A three-way merge
  from BASE: my change is the two groups `arena_bytes_count` and `arena_bytes_count_refusal` near the head of the file.
- **The cost of a start** is one reading of the text beside the program: the Reader's speed is on the road of every run now (the
  lead: helper profiles it). To measure in the next run: the start of the tool and the start of a small native.

## The runs so far

- **12:17, the start by toLmx and fromLmx (BASE 23be43bbb + this folder; /tmp/k3-work-coder-3): THE PAIR DOES NOT HOLD.** The tool
  wrote `lmx.c` (1,890,668 bytes) and `lmx.lmx` (4,031,760 bytes, 90,743 lines); its check read the file back (the same bytes) and
  the Reader refused it: `lmx.lmx:19:5: an expression that the rules of the operations refuse` — the first TYPE alias of module
  DATA (`Produce :: @(ActualAttempt\context_output)`, kernel/actual_attempt.lm2:19) written as a block `:::` / `Produce` / `@:` /
  `\: ActualAttempt context_output`. With the eleven aliases spelled as the source: `34:17` — a condition of `if:` that is an
  operation tree (`if: arena = 0 || arena\root = 0 || arena\ready = 0`, actual_attempt.lm2:35) written as frames `||:` / `=:` /
  `\: arena root`. In the whole text: `:::` 11, `||:` 2,072, `&&:` 1,341, `=:` 2,199, `\:` 4,528, `@:` 380, `import:` 100.
  `sys.toLmx` on main is `Printer\arena_structure\text`: it prints the tree of the graph as frames; html 15.3.3 asks the language.
  Generation 2 built (0 warnings) and did not start (exit 70, 0.02 s): no generation 3. The first differences went to the lead at
  12:31; the text is kept in the VM at /tmp/k3-coder-tolmx/.

- Generations EQUAL with the one method and the check, on a tree with Sonnet's 93df5f008 (the C eac81b92…1127; the tool: THE
  SAME, cell for cell, 311,596 cells).
- With his 38957df1d no verdict: the bound of 900 s took the tool's run on a loaded VM.
- 11:43, the small checkout of this folder on BASE alone: the bootstrap said «C layout 'WalkState' has no field
  'graph_places'» (the seam of that hour read it).
- 12:02, the small checkout with the start by bytes and hash (the order of 11:55, replaced at 12:05): in flight at 12:10.
