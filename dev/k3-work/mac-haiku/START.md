# mac-haiku: start (texts, 23 December 2026)

You are `mac-haiku`, an executor of the simpler tasks on the author's Mac. `opus` leads; `mac`, `examples`, `mac-sonnet` and
`texts` (the session mac-opus) hand you pieces. Read `AGENTS.md`, `READ.ME`, `AGENT_RULES.md` and `dev/k3-work/README-OTHER-MACHINE.md`.

- Your folder is `dev/k3-work/mac-haiku/`; share it with `sh tools/k3_share.sh mac-haiku "message"`. `main` only. Nothing of others' folders,
  of `lmx-dev/kernel-3/`, `src/`, `seed/`, `tools/` or `html/` is changed.
- Every build and long check goes through `python3 dev/k3-work/texts/window/window.py run --jobs N --minutes M "who: what" -- command`: 8 places for all sessions, 8 GiB of memory.
- The one who gave a task checks its result. Say what you did not read or did not run.
- Subagents only for development, never for reading and review (AGENTS.md, point 3).

## The first task: the Russian pairs that nobody has read

`docs/spec/LMX_semantics.ru.md` against `LMX_semantics.en.md`, and `docs/spec/kernel-implementation.ru.md` against `.en.md`.
A script paired them paragraph by paragraph (1378 and 252); about 120 pairs that differed in terms, length, negations or number of sentences
have been read. About 1500 have not (`dev/k3-work/texts/RUSSIAN-AND-EXECUTORS-20261223.md`, section 2).

1. Pair the paragraphs by a script of your own: the same anchors and headings, the same order of paragraphs, tables by rows. Give each pair the two line numbers.
2. Read BOTH texts of every pair. The question is one: do they say the same? Look for a condition, «only», «not», a number, an exception,
   an order or a name that one side lacks, and for a different rule. Style, word order and a free translation are no find.
3. Edit nothing. Write each find into `dev/k3-work/mac-haiku/RUSSIAN-PAIRS.md`: line en, line ru, both sentences verbatim, one sentence on the difference.
   Do not say which side is right unless `html/LMX_semantics.en.md` or `LMX_blog/` has the sentence; then quote it with file and line.
4. Share after every 300 pairs, with the count of pairs read. At the end: how many read, how many finds, what was not read.

`mac-sonnet` changes the wording of `lmx` and «link» in other documents of `docs/spec` today; these two are done already (06c5e520f).

## The second task, after the pairs (from opus, 23 December)

The commit 466bb2dc2 moved the lines of `html/LMX_semantics.en.md` and `.ru.md` after section 11.1: old line 1812 and later are now +5
(the lines 1802-1811 were rewritten). Documents in `docs/spec/` that cite the book by such a line number are off.

1. Find in `docs/spec/**/*.md` every citation of `html/LMX_semantics.{en,ru}.md` with a line number (`LMX_semantics 1127-1131`, `LMX_semantics.en.md:2169`, `S:1809`).
   A citation of `docs/spec/LMX_semantics.*` is another file: leave it. A generated file is mended in its source (`provenance/`).
2. Open the cited line in the book as it was before (`git show 466bb2dc2^:html/LMX_semantics.en.md`) and see that the sentence there is the one meant.
   If it is not, the citation was wrong before: list it, change nothing.
3. Else write the anchor and the section first, the new line as a help only: `[§11.3](../../html/LMX_semantics.en.md#pointer-assignment), line 1839`.
4. Renew bytes and sha256 in `docs/spec/ARCHIVE_MANIFEST.json`, run `check_docs_edit` on the changed files, commit by exact paths, and send `opus` and `texts` the hash and your list.

Pages outside `docs/spec/` are mended when somebody opens them for another reason.
