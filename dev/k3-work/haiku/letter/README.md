# The LETTER check of two book programs (haiku, 28 December 2026)

Opus's order: the LETTER drivers of `s0785/01a` and `s0211/01a` are written after the fence is green. `make_letter.py` makes four
programs from the books (`dev/k3-work/astra-web/books/`) and the driver of `lmx-dev/kernel-3/programs/canonical_lazy_branch_letter.lm2`
(its `BookDriver:` part to the end, as finder's `prep230.sh` appends it):

- `book230_s0785_01a.lm2` (DIRECT) and `book230_s0785_01a_letter.lm2` (LETTER). The driver's `post:` gets a `catch:` for the declared
  failure `ReceiverIndex` (the book's `throws:` line names it), with the number 90 as the answer. The form is the one of
  `lmx-dev/kernel-3/tests/array_automatic_letter.lm2`: `catch:`, `reason :@char`, then the failure's name. The failures copied from
  `[*]` (`copy(@`[*]`\throws)`) are not named here, because their names come from a copied list: this row is marked `driver`.
- `book230_s0211_01a.lm2` (DIRECT) and `book230_s0211_01a_letter.lm2` (LETTER). No catch: the book's failures are copied from
  `graph.names\throws`, so there is no name to catch. Marked `driver`.

`letter-rows.tsv`: four rows with the expected values of RUN-LIST-230 (`s0785/01a` rank 27: 12; `s0211/01a` rank 13:0: 3).
Both LETTER programs pass the native syntax check (MCP check_file, phase syntax). `letter_run.sh` runs the four rows on the gen5 tool
(kernel 231 with the fence and the printer: `b/3` of `/tmp/k3-haiku-fence-gen5`) through the WSL room, in a copy of the gen5 tree.

Results on the gen5 tool (28 December 2026, 13:55 and 14:07):

- Control (`control_run.sh`, the tests of the kernel that carry the same driver): `array_automatic` PASS (0) and
  `array_automatic_letter` PASS (77). The driver returns the program's own answer with this tool.
- `book230_s0785_01a` (DIRECT): refused, exit 11: "a failure of the method called is neither caught nor declared in the throws of the
  caller ReceiverIndex". The Probe's `throws:` line names `ReceiverIndex` after `copy(@`[*]`\throws)`; whether the translator reads
  the name after the copy is for opus to judge.
- `book230_s0785_01a_letter` (LETTER, catch ReceiverIndex -> 90): FAIL, exit 126 (the driver's own default: no answer came).
- `book230_s0211_01a` (DIRECT): refused, exit 15: "The program has no method of this name. graph.names".
- `book230_s0211_01a_letter` (LETTER, no catch): FAIL, exit 126.

Working hypothesis, not yet tested: the failures copied from `[*]` and from `graph.names\throws` are declared by the Probe and are not
caught by the driver's post, so the message call ends without an answer. The names of those copies are not caught here (driver).
