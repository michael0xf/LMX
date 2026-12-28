# Parser samples and judges for the fence of `#` (haiku, 28 December 2026)

The raw file comment is written with `#` instead of `*` (grammar 2.7). This share holds what the parser judges need for that rule:
the samples under `tests/parser`, the references and programs of the judges, and the one reader change. The base of the files is in
`BASE`. Everything here is laid over the gen5 tree (kernel 231 with the fence and the printer); the acceptance table is main's.

## The files, under their paths

- `tests/parser/**` — 15 samples that carried a line of asterisks at column zero (pure fences of 3..80 signs, lines of 81 and more,
  a fence followed by text, `*****# comment`, `*** title`). Each sign-run becomes a run of `#` of the same length. `convert_parser_samples.py`
  makes them: `apply_fence.py` (haiku's script in dev/k3-work/haiku/fence) on the copies for the pure fences and the star words longer than
  the fence inside them, then the runs at column zero. 33 lines in 15 files; none is left.
- `lmx-dev/kernel-3/tests/parser-set-reference.txt` — records 871, 872, 873 (the invalid raw comments: 81 signs, `### text`, a fence
  with text after it) now expect `REFUSED 6 1:1`. Code 6 is the reader's code for an unexpected character (reader lines 1708, 1914, 1931,
  message "unexpected character in field list"). Before: 23, 27, 27. The comparison of refusals ignores the message (parser_set.lm2
  lines 230–235), so the short form is the expectation; the headers carry the expected length, 14 bytes.
- `lmx-dev/kernel-3/tests/parser-stream-reference.txt` — the 17 source lines with asterisks written with `#` (lengths unchanged);
  `refused_raw_text` and `refused_raw_long` now expect `REFUSED 6 1:1 unexpected character in field list` with the expected length 49
  in their headers (the stream compares the whole printed text). Before: 27 and 23 with the old messages.
- `lmx-dev/kernel-3/tests/reader-own-reference.txt` — 7 source lines written with `#`; the comment kept in `raw_in_block_kept` is
  `### c` (its body `#### c` keeps one sign less, as the rule says).
- `lmx-dev/kernel-3/tests/hostile_texts.lm2` — the two checks with stars: `"###\na" 24` (an unclosed fence, reader code 24) and
  `"### a" 6` (see the decision below).
- `lmx-dev/kernel-3/tests/parser_random.lm2` — the random raw family writes its fences and body words with `#` (code 35) in place of
  `*` (code 42), lines 722, 729, 732, 739; comments at 712–713.
- `lmx-dev/kernel-3/kernel/reader.lm2` — the refusal 27 of `fenced_line` taken out (see below); seven lines differ from the gen5 reader.

## Why the refusal 27 has no path

`fenced_line` has one caller (reader line 1521 of gen5). For a `#` line it is entered only when `raw_fence_at` is non-zero. `raw_fence_at`
is non-zero exactly when `fence_line(state first own count '#')` is non-zero, with `count` the run of signs from `first` and `own` the
physical line end. `fenced_line` tests `fence_line(state first line_end count sign) = 0` with the same `count` and the same line end, so
the test is false and the refusal 27 is not reached. The same argument makes the count check (23) unreached for `#`; that check is shared
with the block string (`=`), so it stays. The judges confirm it: no `#` sample now gets 27 (the stream's `refused_raw_text` gets 6).
The message of 27 spoke of the star fence, which no longer exists.

## Decision: code 6 for `### a`

The note of 28 December gave `"### a" 9`. 9 is the translator's exit for the same error in the acceptance rows; the reader's own code for an
unexpected character is 6 (the three parser-set records and the stream reference carry it). `hostile_texts` compares reader codes, so it
takes 6. Opus to confirm.

## Judges on the gen5 tool

Tool: gen5 `b/3`, sha256 `d5934da9f6b6c47b49f83da15392fbeb725a880cb7844a5c56eda9e5a80226b4`. The tree: gen5 with this folder laid over it, the
tests and the acceptance table of main. Run of 15:28 (`judge_run3.sh`, through the WSL room, 8 rows):

atoms_in_graph PASS · hostile_texts PASS · parser_random PASS · parser_set PASS · parser_stream PASS · printer PASS · reader_check PASS ·
writer_marks PASS.

The runs before it failed for three reasons that were mine and are fixed here: the words of a refusal were added where the comparison
ignores them; the expected lengths in the headers were not updated with the text; the generator of `parser_random` still wrote stars.

## Not in this folder

- The probes of the reference arrays and of `sys.fromLmx` for the coder: in `dev/k3-work/haiku/probes2/` (mine); their results went to
  coder in messages.
- The throws controls: `dev/k3-work/haiku/probes2/programs/probe2_throws_*.lm2`.
