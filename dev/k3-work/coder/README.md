# coder: the folder of the new order (the author, 20 December 2026)

Only the files I change, under their paths, and `BASE` with the commit of `main` they start from (AGENT_RULES.md#agent-folders; the first line is the full name of the commit, as tools/k3_work.sh reads it).
A run takes its small copy of it: `sh tools/k3_work.sh run coder /tmp/k3-work-coder --wsl` — the commit of `BASE` (lmx-dev/kernel-3,
lmx-dev/bootstrap, tools/lmx_dev) with these files over it, about 10 MB, in the VM; two agents in one tree:
`sh tools/k3_work.sh run sonnet+coder /tmp/k3-work-both --wsl`. Then, in the VM:
`sh /tmp/k3-work-*/tools/lmx_dev/generations_wsl.sh /tmp/k3-work-*`.

## Two parts (the lead, 12:35–12:45)

- **`part1/` — what goes to main now, apart**: the one method that reads a text, the tool through it, U2 and U4, the generations tool and
  the natives driver. Its own README.md names the files, their state and the one thing for the merge with Sonnet's chain. A run of it
  alone: `sh tools/k3_work.sh run coder/part1 /tmp/k3-work-part1 --wsl`.
- **The top level — part one and the Printer piece over it (WIP)**: `sys.toLmx` writes the language (the base grammar, one rule for each
  kind of cell), the tool's product is two files (the C and `lmx.lmx`), the start of a program is `sys.fromLmx` of the text beside it
  (`kernel/stub.lm2`), and the proof that fromLmx(toLmx(root)) = root is a test in tests/, called by its own program. `l1_graph.lm2` and
  `unit.lm2` here are part one's (one sentence of a comment differs: which routes call the one method today).

`BASE` = 23be43bbb (main of 12:17; main's kernel, bootstrap and tools are the same at 954f0dd62, 12:40).

| the file at the top level | what it holds beyond part one | state |
| --- | --- | --- |
| `kernel-3/kernel/tool.lm2` | THE TOOL OF 12:10, to be made anew: part one's tool with the second file only. It holds the writing of `lmx.lmx` (what `sys.toLmx` writes of the graph that was translated), the check of the pair (`LMX_TOOL_CHECK_TEXT`) and the two helpers `alike` and `digest`. By the lead's word the check and the two helpers leave it: the proof is a test in tests/ | WIP; the tool for main is part1's |
| `kernel-3/kernel/stub.lm2` | `start` reads the text beside the program (its name with the ending `.lmx`) by the one method, and the root it gives is the graph of the Thread — every program, the tool among them; `main` gives start argc and argv only; where the text cannot be read the program does not start and says why | written 12:10; it goes to main after the Printer |
| `kernel-3/tests/alike_probe.lm2`, `kernel-3/tests/tree_probe.lm2` | two probes of 11:00: two texts root by root; the tree with and without the Builder. They call `alike` and `digest` in the tool of 12:10 | to be made anew on the tool of the Printer piece: the helpers go to tests/ |
| `kernel-3/kernel/l1_graph.lm2`, `kernel-3/kernel/unit.lm2`, `tools/…` | part one's files | part1/README.md |

`kernel-3/kernel/translator.lm2` is no longer here: the tool compiles by the operator `sys.compile`, as on main.

## THE DESIGN OF THE START (the author, 20 December, by the lead — it replaces the one of an hour before)

«да, в introduction в html заявлено что граф сериализуется и восстанавливается, toLmx fromLmx описаны в документации подробно»;
«Не надо никакие настройки нигде хранить -- Live Graph сохраняется toLmx и из него же восстанавливается … мы его реализуем
_в точности как написано_». So (html/LMX_semantics.en.md, 15.3.3 and 15.3.4):

1. The text beside the C is what `sys.toLmx(@root)` writes of the graph that was translated, not the source bytes.
2. The start of every program, the tool too, is `sys.fromLmx(text)`: the Reader and the Builder. No length, no hash, no check
   in the start, no number to `main`: it gives the start argc and argv only. A text that cannot be read: the program does not
   start and says why.
3. What the test of the pair finds — `fromLmx(toLmx(root))` not equal to `root` — is a defect of toLmx: the first ones go
   to the lead (html 15.3.3: field order, shared references, names, typed values, comments, group boundaries).
4. No settings beside the graph: the seam of the operator's route reads no environment (U4; `LMX_FLAT_START` stays the
   shadow's test's, which is the one reader of it in kernel/unit.lm2).
5. The binding of compiled methods to their Structures (html 15.3.4) is the next piece, not this one.

THE PRINTER (the lead, 12:35): `sys.toLmx` writes the language, the base grammar only, in its simplest spelling, by one rule for each
kind of cell. An operation of two operands `(a sign b)`, always in brackets; no priorities; one operand with its sign adjoined (`@x`,
`-x`, `p@`); a path `a\b\c`, an index `a[i]`, a call `f(a, b)`, a conditional by its one structure; a TYPE where the Reader reads one;
a head with a body: `if:` with its condition on the line, any other Structure as `name:` and its fields below; names by the exact-name
rule of html 15.3.3; comments as the Structures they are. No Mix. A kind of cell that has no spelling in the base grammar goes to the
lead. THE PROOF: `fromLmx(toLmx(root)) = root`, first on the corpus of reader_check, then on the kernel's graph. CARE: the texts of single
records that the walk and the old lowerer take from the Printer (`Lower\arena_slot_to_lmx\item`) stay byte-equal.

ONE THING TO SAY: `sys.fromLmx` on main reads by the PARSER SERVICE (kernel/sys.lm2: `ParserService\arena_text_count\read`), which
no bare program has; the start and the tests call the one method under it (`L1Graph\arena_bytes_count_refusal\read`: Reader,
Builder, and the refusal to say why). To move the operator itself is the switch that waits for Haiku's two writer forms; the lead
decides whether it goes into this commit.

## What these files NEED from other folders

- Nothing. (Until 12:00 the seam read Sonnet's `graph_places` of WalkState; it reads no field of the walk now.)
- **Haiku changes `kernel-3/kernel/l1_graph.lm2` too** (his X1, in his folder): the same file as my one method. A three-way merge
  from BASE: my change is the two groups `arena_bytes_count` and `arena_bytes_count_refusal` near the head of the file.
- **Sonnet has `kernel-3/kernel/unit.lm2` in his folder**: `sonnet+coder` in one tree lays mine over his; the three-way is the lead's.
- **The cost of a start** is one reading of the text beside the program: the Reader's speed is on the road of every run now (the
  lead: helper profiles it). To measure when the start reads back: the start of the tool and the start of a small native.

## The runs so far

- **12:51, part one alone (BASE 23be43bbb + part1/; /tmp/k3-work-part1): THE GENERATIONS ARE IN FLIGHT at 13:00.** Part one is
  shared as bca5eb56d and the lead merged it into his joined tree (d3f058588). The five light checks passed before the run (the
  kernel's reader, the bootstrap's parser, the call paths and the scope probe with main's thirteen and five, a head with nothing of its
  own 0). The run is detached in the VM (its parent is the VM's own init: it lives without my session): the log
  `/tmp/k3-coder-part1-generations.log`, the out `/tmp/k3-work-part1/build/generations/` (`verdict.txt`). At 13:00: generation 1
  translated (182 s, 601 MiB) and built (0 warnings), the run of generation 1's tool began at 12:54:45; three runs of other agents
  share the VM — expect the end near 13:25. **WHEN IT ENDS (the session that reads it first):** read the end of the log and
  `verdict.txt`; write the verdict here and in part1/README.md; share (`generations equal: …` or `red: …`); tell the lead; then
  delete `/tmp/k3-work-part1` and the Windows checkout `%TEMP%\lmx_coder_assemble\k3-part1`.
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
- 12:02, the small checkout with the start by bytes and hash (the order of 11:55, replaced at 12:05): the tool THE SAME, 308,601
  cells; generation 2 did not start (the name of the text beside the program kept only its folder — repaired).

## THE PRINTER PIECE — the study at 13:00 (written so that a restart of the session loses nothing)

- **The corpus of reader_check** (kernel-3/tests): `parser-set-reference.txt` — 1,100 cases, `== <index> <path bytes> <expected
  bytes> <mode>`, then the path and the expected dump (the SOURCE is not in the file: it is `tests/parser/current/<path>.lmx`);
  `reader-own-reference.txt` — 120 cases with the source and the expected inline; `reader-numbers-reference.txt` — 139 cases;
  `parser-stream-reference.txt` — 172 cases, the head holds no byte counts (my splitter does not take it yet). The dump:
  `structure fields=N`, `frame head="H" body=structure fields=N`, `atom "T"`, `comment "T"` (`tests/graph_dump.lm2`).
- **The plan (not shown to the lead yet):** a new writer, and `sys.toLmx` goes to it: one rule for each kind of cell, by the lead's
  rules above. The old `Printer\…` primitives stay as they are (285 uses of `Printer\arena_place\field`, 231 of
  `Printer\arena_name_word\equals`, …) and `Lower\arena_slot_to_lmx\item` stays byte-equal. The proof is a program in tests/: read
  the source by the one method → R1; T1 = toLmx(R1); read T1 → R2; compare R1 and R2 cell for cell and print the first differences
  by path; `alike` and `digest` live there, not in the tool. First the corpus, then the kernel's sources, then the generations.
- **To learn by experiment** (a generation-2 binary on a probe, `tools/lmx_dev/natives_by_tool_wsl.sh`): how the tree of the Reader
  holds a path, an index, a call, an operation of two operands, a sign of one operand, a typed block, a conditional; where the
  single-element wrapper is taken away (the Reader or the Builder); what the comparison keeps (the graph keeps no formatting; whether
  a place — line, column — is part of what R1 and R2 must share is for the test to say).
- **Owed:** the verdict of `check-docs-edit` on part1/tools/lmx_dev/USAGE.md (UNKNOWN: my reading of its output crashed; re-run from
  the shared checkout with the raw output).
