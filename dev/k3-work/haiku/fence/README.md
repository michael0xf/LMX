# The fence of `#` for kernel 231 (haiku, 28 December 2026)

The raw file comment is written with `#` instead of `*` (the author's order of 28 December, grammar 2.7, section 2 of
dev/k3-actors/fable/AUTHOR-ORDER-GREEK-HASH-STYLE-20261228.md). A pure column-zero line of N signs `#` (3 <= N <= 80), spaces or
tabs after them, opens a raw block; an equally long pure line closes it; a `#` word of M > N signs inside is read with one sign less,
so the writer writes one sign more. An ordinary `#` comment is unchanged. `***` is no fence any more.

## The scripts, in their order, with their arguments

Run them all with `sh run_all.sh [--apply] TREE` (TREE is a checkout root; dry run by default), or one by one, in this order:

1. `python3 -I -B apply_fence_kernel4.py [--apply] TREE` — edits `TREE/lmx-dev/kernel-3/kernel/reader.lm2` and `scan.lm2`. One predicate,
   `Reader\state_first_to_int\raw_fence_at`, says whether a line is a pure fence line of `#`. `look` gives such a line its own kind,
   `Reader\shape\raw_comment` (4); an ordinary comment keeps `Reader\shape\comment` (3). 14 edits in the reader, 2 in the scanner.
2. `python3 -I -B apply_printer_fence.py [--apply] TREE` — edits `TREE/lmx-dev/kernel-3/kernel/printer.lm2`: six sign places (the opening
   and closing fence, the word rule, the length test). The decision whether a comment is written as a block asks no sign and stays.
3. `python3 -I -B apply_fence.py [--apply] PATH...` — the `.lm2` and `.lmx` files of the folders given (a `.md` file by its path only):
   fences and star words longer than the fence go to `#`; a file with a `#` word longer than the fence inside an old fence is refused.
   run_all gives it `TREE/lmx-dev/kernel-3/tests`; the scope for 231 is the list of folders with raw comment sources, which run_all does not
   take.
4. `python3 -I -B convert_draft.py [--apply] DRAFT.json` — Astra's parser draft: the nine samples with a raw sign are written with `#`,
   and a `revision` key says what changed. Dry run by default; Opus applies the draft's change with the 231 share.
5. `python3 -I -B apply_js_fence.py [--apply] TREE` — the JavaScript reader `TREE/lmx-dev/js-parser/lexer.mjs` and its tests
   (highlight.test.mjs, parser.test.mjs).

## Where the rows' programs are

- The programs are the 13 files of `rows/`; the acceptance rows are `rows-gen5.tsv` (eleven rows).
- `rows_run.sh` copies the gen5 tree to a scratch tree, puts the programs into `lmx-dev/kernel-3/programs/fence/` of that copy and appends
  the rows to the copy's `tools/lmx_dev/acceptance_cases.tsv`; the rows name `../programs/fence/<name>.lmx` (relative to
  `lmx-dev/kernel-3/tests`). The main tree is not touched.

## The numbers of gen5 and the hash

- Hash of this folder on main: commit e70ed764b (22 files of `dev/k3-work/haiku/fence`).
- Tool b/3 of the gen5 tree (kernel 231 with the fence and the printer): `GENERATIONS EQUAL`, product 3 = product 4. Their C: 7645118 bytes,
  sha256 `079e503fbfe994d334a46a37dd46856f5a5fba91e980adefa4c95fe4d3eec467`; their text: 6664543 bytes, sha256
  `09fc5e2f973fbd66584f91b15db1797eeeb1515f7977f197b14c498b7b854192`. Product 2 writes the same text; the tool printed that product 1
  and product 2 differ in 2 lines of the C (the change alters what the translator writes). Kernel methods that take the graph: 48.
- Rows (rows-gen5.tsv) on the same tool: 11 of 11 PASS (run of 14:11).
- JavaScript: 89 tests, 87 pass; the 2 that fail are red on the base be5e0b91d too, before this change: «the shipped JPEG lm3 example
  passes the source-only syntax frontend» and tests\viewer.test.mjs.

## What is checked

- Kernel (reader and scanner): the native syntax check (MCP check_file, phase syntax) accepts both patched files; the check copies
  are not kept in the repository.
- Printer: the native syntax check accepts the patched file (the same; its check copy is not kept).
- JavaScript: `node --test tests/*.test.mjs` in lmx-dev/js-parser: 89 tests, 87 pass, 2 fail. The same 2 fail on the base be5e0b91d
  (not ours): «the shipped JPEG lm3 example passes the source-only syntax frontend» and the file tests\viewer.test.mjs.
- Generations (the translation of the kernel by its own tool, 230 as the first generation): the base is GENERATIONS EQUAL with
  a peak of 674 MB. The first two patches (v2, v3) grew without bound (the comment place took the rest of the file, opus 28 December);
  the shape version: see the status below.
- Checker build and runs of the reader (checks): 158 sample files by the released checker (the service's pinned binary) and by the
  patched one: the differences are the nine `#` samples (released refuses, patched accepts) and the six old `***` texts (released
  accepts, patched refuses: out of date from 231).

## Rows on the tool of kernel 231 (rows/, rows-gen5.tsv: eleven rows; run by rows_run.sh on the gen5 tool)

- rt_printer_hash.lmx: the round trip of a raw comment inside a group: the text is written, read, written again; the two texts are the
  same bytes; the first text holds the fence line `###` and a longer word of six signs. Expected 0.
- memory_many_comments.lmx: 4000 ordinary comments and no fence: the translation stays inside the memory of before (674 MB). Expected 0.
- fence_end_no_newline.lmx: a fence at the very end of a file, without a newline. Expected 0.
- fence3_ok.lmx, fence80_ok.lmx: the shortest (3) and the longest (80) fence. Expected 0.
- hash_space_comment.lmx: a line comment `# …` with a space after the sign, with `###` words inside. Expected 0.
- hash81_comment, hash_text_comment, hash_two_comment, hash_indented_comment: a `#` glued to the next sign (`##`, `### text`, an
  indented `###`, 81 signs). The book says these are errors, not comments: `#abc` and `#)` "are errors" (grammar, comments). The
  released reader refuses them too. Expected refused:9 with the words `unexpected character` (the acceptance judges a refusal only by
  its exit number and its words; a plain `refused` is no expectation and was never judged). In the first table they were expected as
  comments: that was wrong.
- hash3_unclosed.lmx: an unclosed fence: refused. Expected refused:9 with the words `unterminated raw comment`.
- The two reader checks star3_old_fence and star_alone are not translation rows (no entry): they are not in the table.

## Status (28 December 2026, 14:12)

- Kernel (apply_fence_kernel4.py: scanner and reader) and printer (apply_printer_fence.py): the generations of the tree with both are
  GENERATIONS EQUAL on the gen5 tool (product 3 = product 4). The earlier growth without bound came from the place of ordinary comments
  (they took the raw branch and copied the rest of the file); the kind `Reader\shape\raw_comment` ends that.
- Rows (rows-gen5.tsv, eleven rows) on the gen5 tool: 11 of 11 PASS (run of 14:11). The round trip `rt_printer_hash` passed after two
  fixes of my own program: a text literal declared `@KernelLmx` (the translator wrote it as a C string and TCC refused it; that form is
  mine and wrong) and `Literal` (not declared by the 231 layout); the source is now `[]char`, read by `sys.fromLmx` as the kernel's test
  document_long_suffix does.
- The five refusal rows are judged by the exit number and the words (`refused:9 ...`); the plain word `refused` is no expectation and was
  never judged.
- JavaScript (apply_js_fence.py): 89 tests, 87 pass, 2 fail (the two of the base, not ours).
- Checker on the 158 sample files: the classes are in dev/k3-work/haiku/parser-samples (published).
- Not ours, for opus: the translator wrote a C string into a `KernelLmx *` instead of refusing a literal of the wrong type; `Literal` is
  not declared by the 231 layout (the test array_address_translate uses it).
- The Commander has no such place by the search (finder); the site's highlighter is lmx-dev/js-parser (done here).
