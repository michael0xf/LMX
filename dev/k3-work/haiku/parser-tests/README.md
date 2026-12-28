# Parser samples and judges for the fence of `#` (haiku, 28 December 2026)

Status at 17:10 on 28 December 2026: STOPPED by the author's order, through opus. All runs of haiku are ended, nothing of mine is in
the WSL room. This file says what is done, what is not verified, and what is left.

The raw file comment is written with `#` instead of `*` (grammar 2.7). The expected results come first, from the author's order:
AUTHOR-ORDER-GREEK-HASH-STYLE-20261228.md, lines 133 and 140 (the html book still says asterisks until the 231 commit). A pure
column-zero line of 3 to 80 `#` opens a raw comment, and an equally long pure line closes it. A line of one or two `#`, of more than 80,
an indented one, or one with text after the `#` signs is no fence and is read by the general rules of the sign `#`. So a line of 81
signs gives "unexpected character in field list" (code 6). The samples 871–873 expect `REFUSED 6` (confirmed by opus).

## Done (in main)

1. Samples `tests/parser/**`: 15 files written with `#` (33 lines; `convert_parser_samples.py` with the `apply_fence` rule). Main, 3eacc9635.
2. References: `parser-set-reference.txt` (871–873 `REFUSED 6 1:1`, short form, header length 14), `parser-stream-reference.txt`
   (`refused_raw_text` and `refused_raw_long` `REFUSED 6 1:1 unexpected character in field list`, length 49), `reader-own-reference.txt`,
   `hostile_texts.lm2` (`"### a" 6`), `parser_random.lm2` (`#` family). Main, 3eacc9635.
3. Reader, `lmx-dev/kernel-3/kernel/reader.lm2` in this folder (main, 0fbc93d07): in `fenced_line` (lines 586–594) the length refusal 23
   and the refusal 27 are taken out for `#`: neither can be reached, because `raw_fence_at` accepts only 3 to 80 signs and `fenced_line`
   is entered for `#` only through it. The branches for `=` stay (23 for a block string over 80, 29 for text beside an `=` fence).
   Against the gen5 reader the file differs in 6 lines.
4. The tool that holds the reader change: gen6 = the fast check (`tools/lmx_dev/fast_check_wsl.sh haiku-gen6`, `FAST_GO=1` through the WSL
   room) of the gen5 tree with this reader. GENERATIONS EQUAL, 48 kernel methods take the graph, generation-3 tool sha256
   `4979d92374ccbcbbb89c0cb6de570a4ff59a6a7ab1016717d4a3336e9fbd27a3`.
5. Judges on that tool (`judge_run4.sh`, run of 16:36): atoms_in_graph PASS, hostile_texts PASS, parser_random PASS, parser_set PASS,
   parser_stream PASS, printer PASS, reader_check PASS, writer_marks PASS.

## Not verified (withdrawn or open)

- The eight PASS of item 5 ran on the gen6 kernel tree with the test files laid over it. That tree is NOT a full checkout: it has no
  `docs/`, no `third_party/` and no root files. They have to be confirmed on the full checkout. Not done.
- Earlier statements in this file that the reader change was tested by the judges were wrong: the judges of that time ran on the gen5
  binary (sha256 `d5934da9…`), which does not contain the edit.
- Earlier statements that `pair` was red on the released 230 tool, and that the per-case refusals of 230 and gen5 are identical, were
  measured on the same incomplete tree. They are withdrawn: they are not evidence.
- The tool that holds the change refuses the kernel of be5e0b91d ("every method is walked", exit 11): the star comments of that kernel are
  operators for gen6. So the old kernel and the fence kernel cannot be judged by one tool.

## Pair: what is known

- Base: a clean `git archive be5e0b91d` (full checkout), the released 230 tool, the test `pair` alone: PASS (42 s).
- The pair test compiles and reads the kernel-3 kernel of the checkout it is given (its module list reads `lmx-dev/kernel-3/kernel/`).
  So the kernel files of the fence tree matter for it, not only the tool.
- The fence change in the kernel and the corpus change are separate. The corpus is `pair-corpus.txt`; its conversion
  (`convert_pair_corpus.py`, the `apply_fence` rule source by source: 1813 sources, 24 fences, 50 lines changed) is in this folder and NOT
  in main. The list `pair-refused.lm2` is not changed.

## Left (not done; stopped by the author's order)

a. The bisect of which kernel files turn `pair` red: be5e0b91d full checkout, the 230 tool, the kernel files of the gen6 tree laid over it
   by group (reader; scan; printer; the others: arrays, exchange, interpreter, layout, message, thread_mail, turn, walk, control,
   interpreter_debug). The script is `dev/k3-work/haiku/probes2/bisect_pair.sh`; it was started and stopped, no result.
b. The judges on the full checkout (item 5 to confirm).
c. The pair list and corpus decision, after (a).
d. The book text (opus's commit with 231): AUTHOR-ORDER-GREEK-HASH-STYLE-20261228.md :133 and :140. Finder confirmed: no code 23 for raw
   comments anywhere in the book; `#abc` and `#)` are errors without a code.
e. Disk: `/tmp/k3-haiku-hunt` (15 GB) and my older `k3-coder-haiku-*`, `k3-coder-fast-haiku-*` folders are not removed (the plan is in WSL
   `/tmp/k3-haiku-cleanup-plan.txt`). The small result tables of the hunt are kept in `dev/k3-work/haiku/hunt-227/` (main, 8952ad3d0).
f. The request of coder (`useroperator_01_binary.lm2`): answered. REFUSED, exit 11, "return: takes one value; several are written as a
   group", line 5 of the program.

## Files in this folder

- `tests/parser/**` (15 samples), `convert_parser_samples.py`, `apply_parser_refs.py`.
- `lmx-dev/kernel-3/tests/`: `parser-set-reference.txt`, `parser-stream-reference.txt`, `reader-own-reference.txt`, `hostile_texts.lm2`,
  `parser_random.lm2`, and `pair-corpus.txt` (not shared yet).
- `lmx-dev/kernel-3/kernel/reader.lm2` (item 3).
- `judge_run3.sh` (the gen5 binary, history), `judge_run4.sh` (the gen6 tool; see the caveat of item 5), `convert_pair_corpus.py`.
- `BASE` (the commits the files come from).

## Not in this folder

- The probes and the bisect scripts: `dev/k3-work/haiku/probes2/` (mine).
- The result tables of the 227 hunt: `dev/k3-work/haiku/hunt-227/` (main).
