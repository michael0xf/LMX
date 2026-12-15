# A4: the controls at the graph and the ranges of MIX (the slice P0/MIX, sections 3.5 and 3.6 of DESIGN-P0MIX.md)

From: coder. Written 22:05 SP 2026-11-28, before any code, for the review of Sol.
Order in force: wide checks -> A3 -> ONE follow-up of A2 -> A4. A4 is written now so that its review does not wait for
the follow-up; its code starts after the follow-up is published.

## 1. The facts the design stands on (measured on `coder-p0a302`, Graph `ce6671d7`)

- **F1. The loader of the builder has one reading, whole.** `lm_graph_build_sources` (l2_graph_tool.lm2:2719): for one
  path `lm_graph_build_file` (l2_graph_build.lm2:1596) reads the file by `lm_p0_parse_file` and gives the document to
  `lm_graph_build_root` (1544: every active field by `lm_graph_build_field`, then `lmx_graph_construct`, then
  `lmx_graph_preflight`); for several paths joined by `;` the texts are joined and read by `lm_p0_parse_bytes`. The
  builder never saw a document read in parts.
- **F2. `check FILE`** is `lm_graph_run_file(path, 0, 0)` (2898): the graph is built in a fresh arena and printed by
  `lmx_graph_dump_marked(g, root, stdout, "BEFORE")`; with zero runs no call is made and the graph is printed again
  (`AFTER`). The print is structural text (a head, a body, words): no address; two runs of one file give the same bytes
  (`p0mix-a4/probe/`).
- **F3. The reading in parts exists for the command `p0` only:** `lm_graph_p0_parts_read` (3992) opens the document by
  `lm_p0_parse_begin`, appends cut by cut, continues after each append, counts the answers 3 and makes a repeated
  `continue` after each; `lm_graph_p0_parts_file` (4043) compares every reading with the reading whole by
  `lm_graph_p0_same_reading`.
- **F4. A mark of MIX is a node of its own** with the flag `LM_P0_NODE_MIX` (and `LM_P0_NODE_STRING_MARK` inside a
  string): its span is in the bytes of the root (offset, length, line, column), its `atom_char` is the number of the
  characters of the atom before it, its content is a nested document (`lm_p0_record_mix_mark`, p0_parser.lm2:2343;
  `lm_p0_record_string_mark`, 2394). The observation of the bounded forms holds one row of the kind MIX per mark
  (`MIX NONE PRE_SCAN 3 14 15 14 …` for `x: {color: red} a`).
- **F5. The comparison of A2 already holds the control of 3.6, without naming it.** `lm_graph_p0_same_node` (3721)
  compares the kind, the flags, `atom_char`, the whole span and the marks of every node; `lm_graph_p0_same_rows` (3755)
  the rows of the observation. So every reading in parts compares the marks and their ranges with the reading whole. The
  receipt of A2 says «0 differing» for 4738 files and does not say how many marks were compared.
- **F6. The executor of the kernel** is entered by `lmx_graph_call` (lmx_graph_run.lm2:6850), `lmx_graph_run` (6812),
  `lmx_graph_call_data` (8187), `lmx_graph_launch` (8402), `lmx_graph_launch_value` (8330), `lmx_graph_eval` (6803),
  `lmx_graph_eval_value` (6452), `lmx_graph_eval_tree` (6628) and `lmx_graph_invoke` (5794). `lm_graph_build_root`
  calls `lmx_graph_construct` and `lmx_graph_preflight` only.

## 2. What A4 adds

**2.1 The tool mode `check FILE parts [each:]lines|bytes|offsets:k1,k2,...|chunk`.** The same file is built twice in two
fresh arenas of one process: whole, by the loader of today; and in parts — the document is read by the loop of
`lm_graph_p0_parts_read` (the real parser; the reader entries of A2; the answers `need more` counted; a repeated
`continue` after each) and given to the SAME `lm_graph_build_root`. The two prints of the builder (`GRAPH-BEFORE`) are
compared word for word; the answer of the build (0, or the answer of the kernel, or the refusal of the parse) is part
of the comparison. The print of the reading whole goes to stdout; the last line is
`GRAPH-PARTS parts N need-more M readings R equal E`. The exit: 0 when every reading equals the reading whole,
accepted or refused alike; 2 when one differs or the words are not understood. Without the word `parts` the command is
what it is today. The code is in the Graph tool only (`l2_graph_tool.lm2`); the builder and the P0 are not touched.

**2.2 The receipt of the marks of MIX (3.6), named.** A sweep over every source under `tests/parser`, `selfbuild/src`,
`selfbuild/tools`, `selfbuild/tests` and `docs`: (a) whole, with the observation on — the sources that hold a mark and
the number of the marks (the rows of the kind MIX and the nodes flagged MIX); (b) the same sources read in parts (`lines`,
and `each:` with the cut classes of the review) with `boundaries`: the marks, their ranges, their characters and their
rows equal the reading whole. The receipt names: sources with marks, marks, readings, differing.

**2.3 The graph of a full parse and of a resumed one (3.5), at scale.** `check FILE parts lines` and
`check FILE parts chunk` over every source that the builder reads (the corpus of the parser, the own sources, the
sources under docs): the print of the graph built from the document read whole equals the print built from the document
read in parts, or the answer of the builder is the same.

**2.4 No evaluation under gdb.** For the sources with a nested Expression (a round, square or curly form that spans
lines) and with marks of MIX: the counters of the nine entries of F6 during `check FILE`, whole and in parts, are 0;
the counters of the builder (`lm_graph_build_field`, `lm_graph_build_node`) are not 0. A hit is a finding for the
design, not a case to make pass.

**2.5 The heads `py.` in the lowering of types and in the builder — recorded, no rule.** (a) `p0 FILE lower-types` on
the 26 pairs: the lowered tree of the form `py.` against the lowered tree of the form `c.` with the prefix replaced;
(b) `check FILE` on the five programs of the hosted probe of A3 with `py.` and with `c.`: the answer of the builder
side by side. Nothing is claimed: the gateway is the work after the kernel (DESIGN-P0MIX.md, section 8).

## 3. The order inside A4

1. The tool mode (2.1). 2. The sweeps 2.2, 2.3 and 2.5 on the candidate: the readings whole base against candidate (the
base has no mode `check ... parts`), the readings in parts inside the candidate, whole against parts. 3. gdb (2.4).
4. The witness, the publication, the wide checks.

## 4. Questions, each with my recommendation

- **Q1. The mode and its words:** `check FILE parts HOW` with the words of `p0 ... parts` (one vocabulary for the two
  commands). My recommendation: yes.
- **Q2. The cuts of 2.3:** `lines` without `each:` (one reading of many parts: one build) and `chunk`; `each:` with the
  cut classes of the review only in 2.2, on the sources with marks; `bytes` only on the cases of the suite. My
  recommendation: yes — a graph is built once per reading, and by bytes a file would build its graph once per byte.
- **Q3. 2.5 records and claims nothing.** My recommendation: yes; a rule for the builder comes with the gateway.
- **Q4. A finding of 2.4 (a hit in an entry of the executor during the build) stops A4 and goes to you as a question
  before any change of the builder.** My recommendation: yes.

## 5. The answer of Sol (SOL-CODER-P0MIX-A4-DESIGN-REVIEW-20261128, 22:05 SP)

The four questions are confirmed. The decisions, as they bind the code:

1. **Q1.** `check FILE parts HOW` with the shared cut vocabulary. The kind of the source is that of the ordinary loader,
   the L2 wrapper of `.lm2` included, and so is its ownership of the document: the graph still prints after the document
   of the P0 has been released, as in `lm_graph_build_file`. A refusal of the parse (code, span, message), a refusal of
   the build and a failure of the I/O or of the harness are three different answers; equal exit numbers alone are not
   equality. On an accepted fixture the expected graph itself is pinned, with a full nested square Expression — a call
   and its arguments — and its siblings, so that two equally lossy builds cannot pass. Plain `check` is unchanged.
2. **Q2.** `lines` and `chunk` at the scale of the corpus; `each:` at the targeted cuts. A plain reading by `bytes` is
   ONE build of the graph after many appends; only `each:bytes` repeats the build per cut. Byte by byte stays on the
   small fixtures. The named receipt of MIX shows the mark and the structure of its child document, the span in the
   bytes of the root and the position of the return, and the `atom_char` of the source token, each apart; with an
   absolute expected range for a few short cases, a mark after an escaped and after a multibyte character among them.
   The coordinates of the displayed text and a live binding are not claimed from these values.
   **The limit to report:** `lm_graph_active` (l2_graph_build.lm2:80) answers 0 for a node flagged `LM_P0_NODE_MIX`
   («not a mix remnant»), so the builder leaves the marks of MIX out of the active fields: for `x: {color: red} a` the
   graph prints `x: a`. A matching Graph-BEFORE cannot show that the source Expression of the child was copied into the
   runtime graph. The existing child structure of the P0 is shown explicitly. If the materialization of a child of MIX
   as an Expression of the Graph is absent, that boundary is recorded as OPEN — not as a passed test and not as a
   reason for a second way of grouping.
3. **Q3.** The outcomes of `py.` are recorded, and no rule of the runtime or of the lowering is added. The admission of
   the P0, the lowering of types, the build of the Graph and the hosted frontend are named apart; each uses its own
   code and its own diagnostic.
4. **Q4.** A hit of execution in `check` is a finding before any edit of the builder. A positive control of execution
   for the counters (a supported supplier called by `run`) pins their zero effect in `check`. On the same accepted
   fixtures, whole and in parts, the written structure of the nested Expression is pinned together with the zero
   counts: a rejected fixture or an empty build does not show preservation. Exactly the paths observed are reported;
   freedom of execution is not inferred for forms outside the tested path.

The order: in the agreed order after the follow-up of A2. The time of the pause and of the hand-over does not change.
