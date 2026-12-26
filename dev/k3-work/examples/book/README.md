# The blocks of the book that had no row (opus, 26 December; finder's list 63f9c2eca1)

`make.py` takes each block word for word from its page into `programs/` with a method `Probe` that returns what the TEXT tells; `run.py` asks both roads with the checker of `astra-web/books`. Over 221 (18faae8e54), macOS.

- `ACCEPTANCE-ROWS.tsv` (20): the programs whose answer is the text's on both roads, asked as programs (`../programs/`, mac-opus: a file of `tests/` is kernel code and does not see the root's declarations); their files in `lmx-dev/kernel-3/programs/` (the root `Probe` renamed to the case). Checked by `run.py`; not yet run by the acceptance harness.
- `ACCEPTANCE-ROWS-PENDING.tsv`: `basic:64/162/179` (their answers were cut from a log, asked again) and `interpreter_book.lm2`, the same blocks asked of the interpreter.
- Red, for 223 (both roads' words in the report to opus): guide:1561 `Demo`, guide:433 `10 * Producer\make()`, guide:783 `sumPtr(b := 3, a := 2)` (the interpreter gives 55), semantics:1446 `CoordinateProbe`.
- Left out: `print` (guide:413), `call(code := @C)` (guide:512), `send:` (guide:1699), `language.en.md:18` (mac-opus's), `archive.en.md:27` (no package `archive` here), `math.en.md:6410` (mac-numbers's).
- Answers of finder's list that the text does not tell: guide:323 is 1 (not 46080), math:6410 is 8 (not 512).
