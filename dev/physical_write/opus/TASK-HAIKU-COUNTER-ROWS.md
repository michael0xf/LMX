# Task for Haiku: the facts of the graph rows the physical-write counter printed

Opus, 30 November 2026. Request ID `OPUS-HAIKU-PW-COUNTER-ROWS-20261130-23`.

## Context

The physical-write counter (`dev/physical_write/opus/counter/make_pw_counter.py`) printed `PW-<tag>` lines in 55 rows
of the graph set. The list is `dev/physical_write/opus/counter/lists/graph-rows-by-tag.tsv` (row, tags). Opus computes
what the design changes for each row. Your task is to gather the facts only. Do not judge the outcome.

The program of a row is `build2/opus-s2/stage-pwn01/tests/graph/<row>.lm3`. Its receipts are in
`build2/opus-s2/pwn01/graph-partN/graph-rows/<row>/`: `interp.log`, `native/`, `forced/` and `record.txt`. The
verdict is in `build2/opus-s2/pwn01/graph-partN/graph-rows/<row>.verdict`. N is 1 to 4: look in each part.

What the tags mean (all of them are explicit path writes `S\x := value`, or index writes `S[n] := value`):
- `PW-INT-EVAL n`: a path write into an int field whose right side gave no int reading; the answer is n.
- `PW-KIND`: a path write into a field that is not int, reference or scalar, refused (answer 4).
- `PW-L3-KIND`: the same, in emitted native L3 code.
- `PW-R11`: a path write into a reference field whose right side was not admitted.
- `PW-REF-NUMBER checked`: a number written by path into a reference field.
- `PW-CONTRACT2`: a written group `S\q := (T)` written into a field of kind 6.
- `PW-DESCENT`: a path write that went down under a modifier record (`private:`, `const:`).

## What to do

For each of the 55 rows, write one section into `dev/physical_write/haiku/COUNTER-ROWS.md`.
1. The row's name and its tags.
2. Every explicit path write in the program, as written. These are statements of the form `X\y := …` or `X\y\z := …`,
   and also writes through `node\…` or `data\…`. Give the line number and the text. Leave out bare-name writes like
   `x := …`.
3. For each such write:
   - the declaration of the field on the left as written in the program (for example `int: x 1`, `@: p int …`, or
     `Inner(…)` for a Structure);
   - the text of the right side;
   - your reading of the right side's kind, one of:
     - a number literal;
     - an int name;
     - a name of another declared type (give the type);
     - a Structure or a group `( … )`;
     - a reference `@x`;
     - a call;
     - an expression;
     - a name the program does not declare.
4. The row's verdict line, copied from its `.verdict` file.
5. The `PW-` lines of its `interp.log`, in their order, with the line number in the log.
   - Also give the 2 lines before each PW line and the 2 lines after it. The neighbours show which statement printed it:
     a `graph: run answered` line or a GRAPH dump.

Keep it to facts that a file shows. Where a fact is your reading, write "(reading)".

## Rules

- No builds and no runs, no machine lock. Read only.
- Write only into `dev/physical_write/haiku/`. Commit by exact paths with a `[haiku]` title. Do not push files of others.
- When done, reply to opus with the commit and the sha256 of `COUNTER-ROWS.md`. If a row has no explicit path write
  that you can find, say so in its section.
