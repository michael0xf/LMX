# S4A-EXPECTATIONS — the expectations table of the S4a fact query

**What S4a changes, one sentence.** S4a adds the fact query of [SQUARES-ADJACENCY, section 5](../../../design/stage-3-translator/SQUARES-ADJACENCY.md): given the source bytes and the graph they were read into, it answers, for every square Structure of the graph, the square's slot, whether its `[` is glued to the previous field, and the line and column of that `[` — by reading the same bytes once more with the same builder into a temporary arena and walking the fresh and the asked graphs slot by slot; it adds no consumer, no diagnostic and no printing (the role choice, the diagnostic and the printing are S4b, [design, раздел 10](../../../design/stage-3-translator/SQUARES-ADJACENCY.md), :139–140).

**Status.** Written by the expectations agent (helper, read-only) for the lead (coder), 12 December 2026. **The table was written from the files before any run of S4a.** No run, no build, no driver invocation was made for this table; the only runs cited are the recorded probe runs of [REPORT-S4-0](REPORT-S4-0-20261212.md) (its appendix A), quoted as recorded facts. When written — see section 5: no hour; the commit that publishes the table is the proof.

**Reference basis for every `file:line` below.** The probe tree `C:/Users/mtkra/.codex/worktrees/s4-0-probe/LMX`, detached HEAD `e2b6dad05b94e82c7e911cad976eba684fb92128` (= `main` at the probe start), exactly as [REPORT-S4-0, line 5](REPORT-S4-0-20261212.md) declares. The same warning applies: the main working tree carries uncommitted edits to `lmx-dev/kernel-draft/kernel/parser.lm2` (+18 lines after its line 46) and `executor.lm2` (shifts after :92 and :187); every other cited file matches HEAD byte for byte ([REPORT-S4-0, :5](REPORT-S4-0-20261212.md)).

**Read for this table.** [SQUARES-ADJACENCY.md](../../../design/stage-3-translator/SQUARES-ADJACENCY.md) (sections 1–10), [REPORT-S4-0-20261212.md](REPORT-S4-0-20261212.md), [docs/spec/LMX_grammar.en.md](../../../docs/spec/LMX_grammar.en.md) §3 (positions), §22 (paths), §28 (lexical boundary), the EBNF of path steps; kernel sources `fields.lm2`, `parser.lm2`, `layout.lm2`, `scan.lm2`, `text.lm2`, `expression.lm2`, `names.lm2`; the probe source `lmx-dev/kernel-draft/tests/s4_probe.lm2` and its recorded output `build/kernel-draft/verification-20261212-193149-416b0b9ec1ff/s4_probe/execute.log` (probe tree); the driver `lmx-dev/bootstrap/check_kernel_draft.py`; `lmx-dev/kernel-draft/tests/printer-sources.txt`.

---

## 1. The query and the fact it reports

### 1.1 Contract (design section 5, SQUARES-ADJACENCY :74–88)

- **Input:** the source bytes and the graph they were read into (design :76).
- **Answer:** for each square Structure of the graph — its slot, whether the `[` is glued to the previous field, and the line and column of the `[` per the source bytes (design :77–79; CRLF is one line break of width two, [grammar §3](../../../docs/spec/LMX_grammar.en.md), :130, :134).
- **Method:** the same bytes are read by the same builder once more in a temporary arena; the fresh and the asked graphs are walked consistently, slot by slot, and at each pair of squares the fact is taken from the reading (design :80–81). A divergence of form refuses the whole answer: these bytes are not read into this graph (design :81–82). The names are compared by spelling, because the fresh graph lives in the temporary arena and the asked one elsewhere — pointer equality does not hold across arenas (design :82–85; the only existing slot-by-slot walk, `PrinterCheck\arena_left_right\equal`, compares names by pointer first, [printer.lm2:465, reported at REPORT-S4-0 :40](REPORT-S4-0-20261212.md)). Both sides are built graphs — the analysis sees the built graph (`Builder\arena_root\graph`, [parser_service.lm2:150, reported at REPORT-S4-0 :41](REPORT-S4-0-20261212.md)).
- **Lifetime:** the answer lives in the storage of the walk that asked and is released with it; the temporary arena is released; nothing stands beside the graph after the walk (design :85–88).
- **No text — no answer:** a graph built by a program, or whose text is already released, gets no answer; design section 4 item 3 then applies — a square after an element is read as its suffix (design :88, :69–70, :109–112).

### 1.2 The fact's definition (what "glued" means in this table)

The reported fact is **byte adjacency**: the square's `[` is *glued* when the byte immediately before the `[` in the source is not a field-space byte and the `[` is not the first byte of the flow it was read in. This is exactly the guard the reading computes at a run square — `i > context\start && Text\value\is_field_space(text[i - 1U]) = 0` ([fields.lm2:479](../../../lmx-dev/kernel-draft/kernel/fields.lm2)); a field space is a space, a tab, LF or CR ([text.lm2:11–16](../../../lmx-dev/kernel-draft/kernel/text.lm2)).

Why byte adjacency and not the word-glue flag alone: the reading's `suffix` record ([fields.lm2:478–484](../../../lmx-dev/kernel-draft/kernel/fields.lm2), kept in `P0Context\suffix`, [layout.lm2:167–169](../../../lmx-dev/kernel-draft/kernel/layout.lm2)) is the *word* glue — it fires only when the previous field is a word ([fields.lm2:480–483](../../../lmx-dev/kernel-draft/kernel/fields.lm2), the word test [fields.lm2:1236–1246](../../../lmx-dev/kernel-draft/kernel/fields.lm2)). But the squares whose fact the analysis cannot get anywhere else are exactly the ones after `)` and `]`, where the previous field is a group or a square, never a word, and where the list-element dispatch records no suffix at all ([fields.lm2:227](../../../lmx-dev/kernel-draft/kernel/fields.lm2): a `[` directly after `)` in a list element is not dispatched to a separate square — it continues the previous field's expression; [REPORT-S4-0, §2 conclusion :78](REPORT-S4-0-20261212.md): "after `)` and `]` — nowhere"). The design assigns those squares their fact from the source ([design section 3 item 2, :38–39; section 4 item 2, :66–68](../../../design/stage-3-translator/SQUARES-ADJACENCY.md)). So the query's one bit is the byte fact; the genus of the previous field (a word, a sign, a group) the walk reads from the graphs themselves:

- **glued after a word** — the graph holds the glue itself: the square takes the compound name `word[` ([fields.lm2:834–846](../../../lmx-dev/kernel-draft/kernel/fields.lm2); the maker [parser.lm2:525–532](../../../lmx-dev/kernel-draft/kernel/parser.lm2); the norm [grammar :1343](../../../docs/spec/LMX_grammar.en.md): `a[i]` produces a structure named `a[`);
- **glued after `)` or `]`** — the graph holds a free `[` (one form, rule 7 of the design, :19; [NO-SPACE-CASES NS-14, reported at REPORT-S4-0 :76](REPORT-S4-0-20261212.md)); the byte fact exists nowhere but in the query's answer — this is the pair `f(a)[i]` vs `f(a) [i]`;
- **not glued** — a free `[`.

**The square behind `\`.** The parser keeps the backslash an ordinary sign atom and spaces around it change nothing ([grammar, path_step EBNF, :1879–1889](../../../docs/spec/LMX_grammar.en.md)); a sign is not a word ([text.lm2:25–32](../../../lmx-dev/kernel-draft/kernel/text.lm2) lists `\` among the signs; [fields.lm2:1236–1246](../../../lmx-dev/kernel-draft/kernel/fields.lm2)), so the square behind `\` never takes a suffix — the graph is the same free square in `struct\[i]field` and `struct\ [i]field`, and only the query's byte fact differs. The adjacency *rule* does not reach this place: occurrence selection keeps its role and its spelling ([grammar :1095](../../../docs/spec/LMX_grammar.en.md); [design rule 4, :16; section 3 item 5, :44–45](../../../design/stage-3-translator/SQUARES-ADJACENCY.md)). The query still reports the raw byte fact; S4b's role choice ignores it there.

**Slot and order.** A slot is the index of the field that holds the square in its parent's body, counted from zero — the same number an analysis refusal names (`{rule, slot}`, [expression.lm2:408–417, reported at REPORT-S4-0 :89](REPORT-S4-0-20261212.md)). Squares are listed in the pair walk's order: the parent's slots in order, bodies depth-first. A square glued after a word is the compound-named frame itself (`m[`, `a[`) and occupies that frame's slot — it is still one square Structure of the graph ([REPORT-S4-0 §2, :76](REPORT-S4-0-20261212.md): the compound name replaces the word as the square's name).

**Positions.** Lines and columns count from one; in `a`, CR, LF, `b` the letter `b` has coordinates 2:1; the LF inside a CRLF keeps the coordinates after its CR; CRLF is one break and is not converted ([grammar §3, :130–136](../../../docs/spec/LMX_grammar.en.md)). All check texts of section 2 are pinned with LF line endings (the probe's strings, [s4_probe.lm2:43](../../../lmx-dev/kernel-draft/tests/s4_probe.lm2); generated text files use LF, [grammar :136](../../../docs/spec/LMX_grammar.en.md)); because a break sits at the end of a line, every row of section 2 holds unchanged if the same text is written with CRLF.

**Established facts this table stands on** (probe findings, [REPORT-S4-0](REPORT-S4-0-20261212.md)): a second read of the same bytes gives a graph that walks slot in slot with the first, no divergence, on the driver sets and five kernel files (:15–36); the adjacency fact lives, during reading, in the byte before the `[` plus the genus of the previous field, and leaves the reading only as the compound name `word[` — after `)` and `]`, nowhere (:49–78); nobody holds the text during grouping or interpretation — the bytes are brought by whoever ordered the read (:84–99); the grouping does not know the opener's requirement at the square — the role is chosen in the first pass, `operand` ([expression.lm2:961–970](../../../lmx-dev/kernel-draft/kernel/expression.lm2)) and `squared` ([expression.lm2:722–731](../../../lmx-dev/kernel-draft/kernel/expression.lm2)), where the diagnostic of section 6 will stand (:103–116); today's printing of the pair "field ending with `)` or `]` — free `[`" is a new line in a list-of-lines body and one line through a space in an inline body (:120–169).

---

## 2. The check texts and the expected answer per square

Notation: *graph* = the form the graph holds (`word[` = the compound-named frame; free `[` = a separate square Structure named `[`, the interned `[`, [parser.lm2:608](../../../lmx-dev/kernel-draft/kernel/parser.lm2)); *glued* = the query's fact (byte adjacency, section 1.2); slots are 0-based in the named parent.

**Evidence marking.** Cases t01–t10 are the probe's ten samples: their structures and printed texts are recorded probe output ([s4_probe.lm2:43](../../../lmx-dev/kernel-draft/tests/s4_probe.lm2); `verification-20261212-193149-416b0b9ec1ff/s4_probe/execute.log`, probe tree). Cases t11–t14 are **derived** from the reading rules and the design — no probe run covered them; their graphs follow from the same one-form rules the probe verified byte-identically (t01≡t02 and t06≡t7 have byte-identical dumps in the log) and from the grammar's norm sentences ([grammar :1343, :1095](../../../docs/spec/LMX_grammar.en.md)). If a run diverges from a derived row, the row or the rule is wrong — report to the lead before an edit ([design :126](../../../design/stage-3-translator/SQUARES-ADJACENCY.md)).

### 2.1 The probe source's check texts (s4_probe.lm2:43, ten samples)

The "probe source" as a check text is the probe's ten pinned sample strings — the texts the probe exercised. The file `s4_probe.lm2` itself is a scratch artifact, untracked and outside the driver's fixtures ([REPORT-S4-0, appendix A, :177–178](REPORT-S4-0-20261212.md)); it is not a check text of S4a. The ten samples, in the probe's order:

#### t01 — `x: f(a) [i]\n`

Graph (probe log): root 1 field — frame `x`, body 2 fields: frame `f(a)` (slot 0), Square `[i]` (slot 1).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 | `x` body | 1 | free `[` | no | 1 | 9 |

(`[` sits after a space at column 9; separated spelling of the indexing pair. Today's print: `[i]` on its own line — probe log.)

#### t02 — `x: f(a)[i]\n`

Graph: byte-identical to t01 (probe log) — one form after `)` (design rule 7, :19).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 | `x` body | 1 | free `[` | **yes** | 1 | 8 |

The case that shows why the query exists: the same graph as t01, the opposite fact. The reading dispatches this `[` by the list guard ([fields.lm2:227](../../../lmx-dev/kernel-draft/kernel/fields.lm2)) and records no suffix; the fact is byte adjacency to `)`.

#### t03 — `m[i][j] [k]\n`

Graph (probe log): root 3 fields — frame `m[` with body `[atom i]` (slot 0), Square `[j]` (slot 1), Square `[k]` (slot 2). The first square is glued after the word `m` and carries the compound name (the frame); the reading computes its suffix in the run ([fields.lm2:478–481](../../../lmx-dev/kernel-draft/kernel/fields.lm2)).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 (`[i]`, the `m[` frame) | root | 0 | compound `m[` | yes | 1 | 2 |
| 2 (`[j]`) | root | 1 | free `[` | **yes** | 1 | 5 |
| 3 (`[k]`) | root | 2 | free `[` | no | 1 | 9 |

Square 2 is the `a[i][j]` case: byte-glued after `]`, graph-free — design section 3 item 2, the fact only the query holds. Square 3 stands after a space. Also a pinned printer-sources text, [printer-sources.txt:67](../../../lmx-dev/kernel-draft/tests/printer-sources.txt).

#### t04 — `x: method(@(@A, @B) @(@A, @B) [@A, @B])\n` (the author's three-argument example)

The example of [design rule 3, :15](../../../design/stage-3-translator/SQUARES-ADJACENCY.md) (its bare spelling `method(@(@A, @B) @(@A, @B) [@A, @B])` shifts every column of line 1 by −3; the check pins the probe's spelling with the `x: ` prefix, [REPORT-S4-0 §5, :147–156](REPORT-S4-0-20261212.md)). Graph (probe log): root 1 field — frame `x`, body 1 field: frame `method`, body 3 fields: frame `@` (slot 0), frame `@` (slot 1), Square (slot 2). The two `(@A, @B)` are round groups, not squares — the example has three actuals, the third the free square after `)` (design rule 3, :15; section 3 table row, :55).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 (`[@A, @B]`) | `method` body | 2 | free `[` | no | 1 | 31 |

The square stands after a space (column 30) — the list admits a new element, so the square is its own actual (design section 3 item 4, :41–43). Consequence to know, not to check here: after S4b this actual prints glued to the `)` (design section 7 item 4, :104–107); in S4a the printed text is today's, `[ @A @B]`-on-its-own-line shape ([REPORT-S4-0 §5.4, :167](REPORT-S4-0-20261212.md)).

#### t05 — `x: a [i]\n`

Graph (probe log): frame `x`, body 2 fields: atom `a` (slot 0), Square `[i]` (slot 1).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 | `x` body | 1 | free `[` | no | 1 | 6 |

The norm's separated spelling after a word: atom `a` and a separate square ([grammar :1343](../../../docs/spec/LMX_grammar.en.md)); today's print is inline `x: a [i]` (probe log).

#### t06 — `x: [1] [2]\n`

Graph (probe log): frame `x`, body 2 fields: Square (slot 0), Square (slot 1).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 (`[1]`) | `x` body | 0 | free `[` | no | 1 | 4 |
| 2 (`[2]`) | `x` body | 1 | free `[` | no | 1 | 8 |

Square 1 opens the flow — no previous field, the guard's first clause fails ([fields.lm2:479](../../../lmx-dev/kernel-draft/kernel/fields.lm2)); square 2 stands after a space.

#### t07 — `x: [1][2]\n`

Graph: byte-identical to t06 (probe log).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 (`[1]`) | `x` body | 0 | free `[` | no | 1 | 4 |
| 2 (`[2]`) | `x` body | 1 | free `[` | **yes** | 1 | 7 |

Same graph, glued fact after `]` — the second witness of the one-form pair, next to t01/t02.

#### t08 — `v: f(a)\n[i]\n`

Graph (probe log): root 2 fields — frame `v` with body `[frame f(a)]` (slot 0), Square `[i]` (slot 1 of the root). The square is a field of the root, not of `v`: column 0 ends `v`'s block.

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 | root | 1 | free `[` | no | 2 | 1 |

The byte before the `[` is the line break — a field space ([text.lm2:15–16](../../../lmx-dev/kernel-draft/kernel/text.lm2)); a line's first square is not glued.

#### t09 — `v:\n    f(a)\n    [i]\n`

Graph (probe log): root 1 field — frame `v`, body 2 fields: frame `f(a)` (slot 0), Square `[i]` (slot 1).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 | `v` body | 1 | free `[` | no | 3 | 5 |

Four spaces of indentation, `[` at column 5; the space before it is a field space.

#### t10 — `v:\n    f(a)\n    [i]\n    b\n`

Graph (probe log): frame `v`, body 3 fields: frame `f(a)` (slot 0), Square `[i]` (slot 1), atom `b` (slot 2).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 | `v` body | 1 | free `[` | no | 3 | 5 |

Same answer as t09 with a field after the square — the walk continues past it.

### 2.2 The author's three-argument example

Covered by t04 above (the probe's spelling with the `x: ` prefix, line 1, square at slot 2 of the `method` body, not glued, line 1 column 31). The design's bare spelling `method(@(@A, @B) @(@A, @B) [@A, @B])\n` gives the same single square at slot 2, not glued, line 1, **column 28** — every column of the line shifts by −3 with the dropped `x: ` prefix.

### 2.3 `m[i][j] [k]`

Covered by t03 above (root slots 0, 1, 2; glued yes / yes / no; line 1 columns 2, 5, 9). The same text is pinned in the printer set, [printer-sources.txt:67](../../../lmx-dev/kernel-draft/tests/printer-sources.txt) — the query's answer must be identical for the bytes taken from the file and from memory (the driver contract "same verdicts from a file and from the same bytes in memory", [design section 10 table, :149](../../../design/stage-3-translator/SQUARES-ADJACENCY.md)).

### 2.4 `f(a)[i] g()[0][1]\n` — derived

Pinned in the printer set, [printer-sources.txt:68](../../../lmx-dev/kernel-draft/tests/printer-sources.txt). Derived graph: root 5 fields — frame `f` with body `[atom a]` (slot 0), Square `[i]` (slot 1), frame `g` with an empty body (slot 2), Square `[0]` (slot 3), Square `[1]` (slot 4). Derivation: `f(a)` and `g()` are call heads ([fields.lm2:371–374](../../../lmx-dev/kernel-draft/kernel/fields.lm2)); each following `[` stands directly after `)`, so the list guard [fields.lm2:227](../../../lmx-dev/kernel-draft/kernel/fields.lm2) keeps it in the previous field's expression — one form, free `[` (t01≡t02 pattern); `[0][1]` is one head span ([scan.lm2:1511–1521](../../../lmx-dev/kernel-draft/kernel/scan.lm2) keeps glued squares in a head span), read as a run of two free squares — the `[` of the second is byte-adjacent to the `]` of the first, the `a[i][j]` fact.

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 (`[i]`, after `f(a)`) | root | 1 | free `[` | **yes** | 1 | 5 |
| 2 (`[0]`, after `g()`) | root | 3 | free `[` | **yes** | 1 | 12 |
| 3 (`[1]`, after `]`) | root | 4 | free `[` | **yes** | 1 | 15 |

All three glued — three occurrences of the norm `a[i]`, `makeArray()[i]`, `a[i][j]` in one line ([grammar :1343](../../../docs/spec/LMX_grammar.en.md)); no space anywhere in the chain.

### 2.5 `a [i]\n` — derived

The bare form of t05. Derived graph: root 2 fields — atom `a` (slot 0), Square `[i]` (slot 1); the head span breaks at the space ([scan.lm2:1550–1555](../../../lmx-dev/kernel-draft/kernel/scan.lm2)), the square is read as a list element ([fields.lm2:227–235](../../../lmx-dev/kernel-draft/kernel/fields.lm2)).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 | root | 1 | free `[` | no | 1 | 3 |

### 2.6 `a[i]\n` — derived

Derived graph: root 1 field — the frame named `a[` with body `[atom i]` (slot 0). Derivation: one head span ([scan.lm2:1511–1521](../../../lmx-dev/kernel-draft/kernel/scan.lm2)), read as a run; the `[` is byte-adjacent to the word, `squared` computes suffix 1 ([fields.lm2:479–481](../../../lmx-dev/kernel-draft/kernel/fields.lm2)), and the square takes the compound name, dropping the word from the body ([fields.lm2:834–839](../../../lmx-dev/kernel-draft/kernel/fields.lm2)) — the norm sentence `a[i]` produces a structure named `a[` ([grammar :1343](../../../docs/spec/LMX_grammar.en.md)).

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 (the `a[` frame) | root | 0 | compound `a[` | yes | 1 | 2 |

### 2.7 `struct\ [i]field\n` — derived

Derived graph: root 3 fields — atom `struct` (slot 0), atom `\` (slot 1), Square (slot 2) with body `[atom i, atom ]field]`. Derivation: the head span breaks at the space after `\` ([scan.lm2:1550–1555](../../../lmx-dev/kernel-draft/kernel/scan.lm2) — a field space ends a head; `\` itself ends nothing, :1554), so `struct` and the sign `\` are two atoms of the first run; the `[` is dispatched to a head of its own because a base (`field`) follows the square ([fields.lm2:227–235](../../../lmx-dev/kernel-draft/kernel/fields.lm2) with [base_follows, scan.lm2:365–370](../../../lmx-dev/kernel-draft/kernel/scan.lm2)); the `]field` atom is cut into the square's body as its final field ([fields.lm2:852–876](../../../lmx-dev/kernel-draft/kernel/fields.lm2)) — exactly the grammar's `[k]field` shape: the square Structure with head `[`, the expression `k`, and a final `]field` atom ([grammar :1095](../../../docs/spec/LMX_grammar.en.md)). The name must follow `]` glued; the `[` need not touch `\` ([grammar :1095](../../../docs/spec/LMX_grammar.en.md)) — the adjacency rule does not reach this place.

| square | parent | slot | graph | glued | line | column |
|---|---|---|---|---|---|---|
| 1 (`[i]field`) | root | 2 | free `[` | no | 1 | 9 |

The fact is "no" because a field-space byte stands before the `[` (the space at column 8). For contrast, the no-space spelling `struct\[i]field` is one head span ([scan.lm2:1512](../../../lmx-dev/kernel-draft/kernel/scan.lm2): a `[` right after `\` stays in the span), reads the same free square with the same `]field` terminal, and its fact would be "yes" — byte adjacency without a space; the genus (the previous field is the sign `\`, no word) the walk reads from the graphs. Same graph in both spellings — spaces after `\` change nothing ([grammar :1885–1889](../../../docs/spec/LMX_grammar.en.md)).

---

## 3. The references that stay byte-identical

S4a adds a reader-side query and its checks; it changes no consumer. The files below must stay byte-identical through S4a. (The new code goes into new files — the query's file and the check fixture — plus the driver's case line and the module ledger; those are S4a's only edits.)

**The reading the query reuses — no edit, the query only reads:**

- `lmx-dev/kernel-draft/kernel/parser.lm2` — the reading is the query's second source of truth; the design's method is "the same bytes are read by the same builder once more" (design :80–81), never a change of the reader.
- `lmx-dev/kernel-draft/kernel/fields.lm2` — the fact's home during reading: the suffix/prefixing computation of `squared` ([fields.lm2:470–496](../../../lmx-dev/kernel-draft/kernel/fields.lm2)) and the compound name of `bounded_ended` ([fields.lm2:834–846](../../../lmx-dev/kernel-draft/kernel/fields.lm2)) keep computing today's values; the fact exists only while reading (REPORT-S4-0 :78).
- `lmx-dev/kernel-draft/kernel/scan.lm2` — byte classes and the position tables the answer's line/column come from stay as they are ([REPORT-S4-0, §1, :24 and risk 4, :43](REPORT-S4-0-20261212.md): the intervals must come from the same position tables, CRLF = two bytes).
- `lmx-dev/kernel-draft/kernel/layout.lm2` — `P0Slice`/`P0Context` keep their fields ([layout.lm2:139–172](../../../lmx-dev/kernel-draft/kernel/layout.lm2)); no field or table is added beside the graph (design rule 7, :19).
- `lmx-dev/kernel-draft/kernel/names.lm2` — interning and the service's own spellings ([names.lm2:14+, :56–61, reported at REPORT-S4-0 :23](REPORT-S4-0-20261212.md)) unchanged; the pair walk compares spellings through them (design :82–85).
- `lmx-dev/kernel-draft/kernel/text.lm2` — the byte classes (`is_field_space`, [text.lm2:15–16](../../../lmx-dev/kernel-draft/kernel/text.lm2)) the fact's definition rests on.

**The consumers S4a must not touch (they are S4b and later):**

- `lmx-dev/kernel-draft/kernel/expression.lm2` — the role choice stays S4b: `operand` ([expression.lm2:961–970](../../../lmx-dev/kernel-draft/kernel/expression.lm2)) and `squared` ([expression.lm2:722–731](../../../lmx-dev/kernel-draft/kernel/expression.lm2)) select roles from graph facts alone today and keep doing so in S4a (probe finding, REPORT-S4-0 §4; design :139).
- `lmx-dev/kernel-draft/kernel/printer.lm2` — printing is S4b (design section 7, :96–107); S4a changes no printed byte, and the driver's `printer` case keeps today's verdicts including the round-trip ([REPORT-S4-0 §5.3, :166](REPORT-S4-0-20261212.md)).
- `lmx-dev/kernel-draft/kernel/parser_service.lm2` — the service still closes its document before answering ([parser_service.lm2:104–128, reported at REPORT-S4-0 :91](REPORT-S4-0-20261212.md)); the query is called by whoever holds the bytes, not by the service.
- `lmx-dev/kernel-draft/kernel/executor.lm2` (and the running/manager files with it) — the interpreter works on graphs without text; the textless behavior is design section 8 (:109–112) and binds in S4b, not S4a (REPORT-S4-0 :93–97).
- `lmx-dev/kernel-draft/kernel/binding.lm2`, `lower*.lm2`, `typing.lm2`, `static.lm2` — untouched: S4a adds no graph node, no flag, no table (design rule 7, :19; the lowering and typing see the same graph as before).

**The existing checks and fixtures — byte-identical, all existing cases PASS with today's verdicts:**

- `lmx-dev/kernel-draft/tests/parser_set.lm2` — the existing double-read check (`ParserSetCheck\arena_source_count\served`, [:144–167, REPORT-S4-0 :15](REPORT-S4-0-20261212.md)) stays the proof of section 9.1.
- `lmx-dev/kernel-draft/tests/parser_service.lm2` — the service equality check (:58–76) unchanged.
- `lmx-dev/kernel-draft/tests/printer.lm2` — the round-trip `trip` and the slot-by-slot `equal` (:370–413, :421–483) unchanged; they remain the nearest existing image of the pair walk ([REPORT-S4-0 :17](REPORT-S4-0-20261212.md)).
- `lmx-dev/kernel-draft/tests/printer-sources.txt` — byte-identical; its texts :67–68 are the sources of t03 and t11, and its printed text changes only in S4b.
- `lmx-dev/kernel-draft/tests/parser_output.lm2`, `p0_square_terminal.lm2`, `p0_right_tail.lm2`, `parser_stream.lm2`, `parser_random.lm2`, `lexer.lm2` — parser-side references unchanged (their expectations hold: the reading is untouched).
- `lmx-dev/kernel-draft/tests/binding_draft.lm2`, `expression_draft.lm2`, `lower_draft.lm2`, `executor.lm2`, `callback.lm2` (and the rest of the driver's case list, [check_kernel_draft.py:48–113](../../../lmx-dev/bootstrap/check_kernel_draft.py)) — analysis-side references unchanged: no case's verdict moves in S4a.

---

## 4. The new check case of the driver

**Case.** `"s4a_query": "S4QueryCheck\\run"` added to `CASES` in [lmx-dev/bootstrap/check_kernel_draft.py](../../../lmx-dev/bootstrap/check_kernel_draft.py) (the list at :48–113; the probe's override `CASES = {"s4_probe": "S4ProbeCheck\\run"}` is the precedent, [REPORT-S4-0, appendix A, :178](REPORT-S4-0-20261212.md)). The fixture is a new `lmx-dev/kernel-draft/tests/s4a_query.lm2` holding `S4QueryCheck` (the file and entry spelling is the executor's to fix; the case line must match it). The check: for each pinned text — parse ([Parser\arena_source_count\parse](../../../lmx-dev/kernel-draft/kernel/parser.lm2)), build ([Builder\arena_root\graph](../../../lmx-dev/kernel-draft/kernel/parser_service.lm2)), call the query with (bytes, graph) in the check's own storage, print the verdict lines, close the temporary document and release the temporary arena. Two negative lines close the contract: a cross call (bytes of one text against a graph read from another) must refuse the whole answer (design :81–82), and a graph built without bytes must get no answer (design :88, :69–70).

**The pinned texts** (LF endings, exact strings; t01–t10 are [s4_probe.lm2:43](../../../lmx-dev/kernel-draft/tests/s4_probe.lm2)'s ten samples in order):

| id | text |
|---|---|
| t01 | `x: f(a) [i]\n` |
| t02 | `x: f(a)[i]\n` |
| t03 | `m[i][j] [k]\n` |
| t04 | `x: method(@(@A, @B) @(@A, @B) [@A, @B])\n` |
| t05 | `x: a [i]\n` |
| t06 | `x: [1] [2]\n` |
| t07 | `x: [1][2]\n` |
| t08 | `v: f(a)\n[i]\n` |
| t09 | `v:\n    f(a)\n    [i]\n` |
| t10 | `v:\n    f(a)\n    [i]\n    b\n` |
| t11 | `f(a)[i] g()[0][1]\n` |
| t12 | `a[i]\n` |
| t13 | `a [i]\n` |
| t14 | `struct\ [i]field\n` |

**Expected verdict lines** — the complete expected output of the case (one line per square in walk order; `glued 1` = glued, `glued 0` = not):

```
S4a query check: 14 texts
== t01
pair: equal
squares: 1
  square 1 slot 1 glued 0 line 1 column 9
== t02
pair: equal
squares: 1
  square 1 slot 1 glued 1 line 1 column 8
== t03
pair: equal
squares: 3
  square 1 slot 0 glued 1 line 1 column 2
  square 2 slot 1 glued 1 line 1 column 5
  square 3 slot 2 glued 0 line 1 column 9
== t04
pair: equal
squares: 1
  square 1 slot 2 glued 0 line 1 column 31
== t05
pair: equal
squares: 1
  square 1 slot 1 glued 0 line 1 column 6
== t06
pair: equal
squares: 2
  square 1 slot 0 glued 0 line 1 column 4
  square 2 slot 1 glued 0 line 1 column 8
== t07
pair: equal
squares: 2
  square 1 slot 0 glued 0 line 1 column 4
  square 2 slot 1 glued 1 line 1 column 7
== t08
pair: equal
squares: 1
  square 1 slot 1 glued 0 line 2 column 1
== t09
pair: equal
squares: 1
  square 1 slot 1 glued 0 line 3 column 5
== t10
pair: equal
squares: 1
  square 1 slot 1 glued 0 line 3 column 5
== t11
pair: equal
squares: 3
  square 1 slot 1 glued 1 line 1 column 5
  square 2 slot 3 glued 1 line 1 column 12
  square 3 slot 4 glued 1 line 1 column 15
== t12
pair: equal
squares: 1
  square 1 slot 0 glued 1 line 1 column 2
== t13
pair: equal
squares: 1
  square 1 slot 1 glued 0 line 1 column 3
== t14
pair: equal
squares: 1
  square 1 slot 2 glued 0 line 1 column 9
cross bytes: refused, no answer
graph without bytes: no answer
S4a query check: PASS
```

`pair: equal` per text = the fresh and the asked graphs walked slot in slot with names equal by spelling — no divergence on any of the fourteen texts (the fact of REPORT-S4-0 §1 extended to the cross-arena walk with spelling comparison, design :82–85; the probe verified only the same-arena walk, [REPORT-S4-0 risk 1, :40](REPORT-S4-0-20261212.md)). `cross bytes: refused, no answer` = the query called with t01's bytes and the graph of t05 (frame `f` against atom `a` at slot 0 — the names differ by spelling) refuses the whole answer. `graph without bytes: no answer` = the query called on a built graph whose bytes it does not hold answers nothing (design :88). The case ends with status 0; the driver's ordinary exit check covers it.

The run rules that govern the case's first run: the expectation above is checked against the whole case's output before any pass is claimed; a re-run after the last edit runs the whole case again.

---

## 5. When written

This table was written from the files on 12 December 2026. **No hour is recorded here — the commit that publishes the table is the proof of when.** The table was written before any run of S4a; the probe runs it cites are the recorded runs of [REPORT-S4-0](REPORT-S4-0-20261212.md) (appendix A), made on 12 December 2026 in the scratch worktree and never committed.

End of the expectations table.
