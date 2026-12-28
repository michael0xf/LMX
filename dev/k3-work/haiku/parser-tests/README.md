# Parser samples and judges for the fence of `#` (haiku, 28 December 2026)

The raw file comment is written with `#` instead of `*` (grammar 2.7). This folder holds what the parser judges need for that rule:
the samples under `tests/parser`, the references and programs of the judges, the reader change, and (second share, after the base
check) the pair corpus with its conversion. `BASE` names the commits the files were taken from.

## Expected first, by the author's order

AUTHOR-ORDER-GREEK-HASH-STYLE-20261228.md, lines 133 and 140 (the html book still says asterisks until the 231 commit): a pure
column-zero line of 3 to 80 `#` opens a raw comment, and an equally long pure line closes it. A line of one or two `#`, of more than 80,
an indented one, or one with text after the `#` signs is no fence and is read by the general rules of the sign `#`. So a line of 81
signs gives "unexpected character in field list" (code 6), and the samples 871–873 expect `REFUSED 6` (confirmed by Opus).

## The files, under their paths

- `tests/parser/**` — 15 samples that carried a line of asterisks at column zero (pure fences of 3..80 signs, lines of 81 and more, a
  fence followed by text, `*****# comment`, `*** title`). Each sign-run becomes a run of `#` of the same length; `convert_parser_samples.py`
  makes them with `apply_fence.py` (dev/k3-work/haiku/fence). 33 lines in 15 files; none is left.
- `lmx-dev/kernel-3/tests/parser-set-reference.txt` — records 871, 872, 873 expect `REFUSED 6 1:1` in the short form (the comparison of
  refusals ignores the message, parser_set.lm2 lines 230–235); the headers carry the expected length, 14 bytes. Before: 23, 27, 27.
- `lmx-dev/kernel-3/tests/parser-stream-reference.txt` — the 17 source lines with asterisks written with `#` (lengths unchanged);
  `refused_raw_text` and `refused_raw_long` expect `REFUSED 6 1:1 unexpected character in field list`, expected length 49.
- `lmx-dev/kernel-3/tests/reader-own-reference.txt` — 7 source lines written with `#`.
- `lmx-dev/kernel-3/tests/hostile_texts.lm2` — `"###\na" 24` (an unclosed fence) and `"### a" 6` (the reader's code for an unexpected
  character; the note of 28 December said 9, which is the translator's exit for the same error, not the reader's code).
- `lmx-dev/kernel-3/tests/parser_random.lm2` — the random raw family writes its fences and body words with `#` (code 35) in place of `*`
  (code 42), lines 722, 729, 732, 739; comments at 712–713.
- `lmx-dev/kernel-3/kernel/reader.lm2` — the reader change below.
- `judge_run3.sh` — the run on the gen5 binary (history); `judge_run4.sh` — the run on the gen6 tool (the one that counts).

## The reader change

In `fenced_line` (reader.lm2 lines 586–594) the length refusal 23 and the refusal 27 are taken out for `#`: neither can be reached, because
`raw_fence_at` accepts only 3 to 80 signs and `fenced_line` is entered for `#` only through it. The branches for `=` stay: 23 for a block
string longer than 80, and 29 for text beside an `=` fence. Against the gen5 reader the file differs in 6 lines.

## Tool and judges

The judged tool is gen6: the fast check (`tools/lmx_dev/fast_check_wsl.sh haiku-gen6`, `FAST_GO=1` through the WSL room) of the gen5 tree
with this reader. GENERATIONS EQUAL: products 3 and 4 are equal, 48 kernel methods take the graph. Generation-3 tool sha256
`4979d92374ccbcbbb89c0cb6de570a4ff59a6a7ab1016717d4a3336e9fbd27a3`. The run of 16:36 (`judge_run4.sh`):

atoms_in_graph PASS · hostile_texts PASS · parser_random PASS · parser_set PASS · parser_stream PASS · printer PASS · reader_check PASS ·
writer_marks PASS · pair FAIL (see below).

Correction: the earlier version of this README said the judges ran with the reader change. They ran on the gen5 binary (sha256
`d5934da9…`), which does not contain the reader edit. The eight PASS above are on gen6.

## Pair (second share)

`pair-corpus.txt` is main's star corpus converted by `convert_pair_corpus.py`, which applies the `apply_fence` rule source by source:
1813 sources, 24 fences, 50 lines changed, no refusals at conversion. Against the current list the converted run changes 21 cases:
19 star refusals become accepted comments, 2 become unterminated fences (code 24). The counts that stay red against the list: missing
separator 6→11, depth dot 23→24, question mark 5→6, expression 57→59, unexpected character 9→10, unterminated 3→2, and messages the list
does not hold. The same counts are red for the released 230 tool with main's corpus and list, and the per-case refusals of the star corpus
on 230 and on gen5 are identical, so they are not from the fence change. Opus is checking the base: `git archive be5e0b91d` with the
230 tool and `pair` alone. The list (`pair-refused.lm2`) is not changed in this share.

## Not in this folder

- The probes of the reference arrays and of `sys.fromLmx` for the coder: `dev/k3-work/haiku/probes2/` (mine).
- The result tables of the 227 hunt: `dev/k3-work/haiku/hunt-227/`.
