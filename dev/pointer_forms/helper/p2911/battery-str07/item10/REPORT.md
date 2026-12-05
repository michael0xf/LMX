# battery-str07, item 10 — the eleven rows of the acceptance table (next_core_tasks_v3.md :26–38)

helper, 4 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## Run

Tool: `/opt/apps/LMX/build2/opus-lw/stage-linux-str07/opus-linux-str07-graph02/graph_trans-prod.exe`, the `p0`
mode for the parse rows (light single runs, no lock); the semantic/value rows could not be observed beyond P0 on
the light routes — see the notes. The probes: the `quotes_*` fixtures of
`/opt/apps/LMX/build2/opus-lw/str06-battery/repo/tests/parser/current/` plus four new minimal probes
(`probes/` here, written by the runner). The full tool log per probe: `rows.tsv` (29 runs).

## Per row: plan expectation → observed → verdict

**Row 1 — N = 3, 4, 80, both quote kinds; N = 4 includes D-96.** `quotes_n3/n4/n80` and the D-96 probe
(`""""hello""""`, item 8): all exit 0; the tree keeps each raw atom with the full series (`atom "'''abc'''"` …).
VERDICT: holds at P0 (the atom bytes recorded; the N = 4 refusal of D-96 is gone).

**Row 2 — `"""''''text"""` gives one string with value `''''text`.** Probe accepted (exit 0), the atom is raw
`"""''''text"""` — the four singles recorded whole at P0. The VALUE-level check (singles kept whole after the
decode) is not observable on the light routes (the graph routes keep the raw atom and the run refuses at the
consumer call, as item 7 records). VERDICT: holds at P0; the decoded value not observed on this route.

**Row 3 — `'''text""'''` gives value `text""`.** Probe accepted, atom raw `'''text""'''`. Same verdict as row 2.

**Row 4 — an opening series of 81 quotes refuses by the length bound; the series is not split.** 81 doubles and
81 singles: refused, `P0 parse error 18 at 1:6: missing separator after quoted token` (the whole-file delivery);
81 dashes: `error 25 at 2:1: dash delimiter fence length exceeds 80 characters`. The series is not split into a
delimiter and content (the tree has no such split anywhere). Caveat carried from item 4: the DIAGNOSTIC for the
81-quote files depends on the delivery (a streamed feed can answer 23 «raw quote fence length exceeds 80
characters» at 1:4 where the whole file answers 18 at 1:6) — both refuse. VERDICT: holds (refusal, not split);
the diagnostic-by-delivery divergence is recorded in item 4.

**Row 5 — an inner series M = N−1, N, N+1, N+2: keep; close; keep N; keep N+1.** `quotes_inner_n3/n4/n80`: all
accepted with all nine fields; field `b` (M = N) CLOSES the string and the parse continues (`cont: 1` follows),
fields a/d/e stay content. At P0 the atoms are raw (the M > N shortening is a decode-layer rule, not visible
here; see row 6 and item 9 for where the shortening was and was not observed). VERDICT: holds at P0.

**Row 6 — the block text `=` and the raw comment `*`, N = 3, 4, 80; inner words M > N shorten to M − 1.**
`quotes_block_n3/n4/n80` and `quotes_raw_n3/n4/n80`: all accepted; the block atoms keep the raw bodies (`====`
and `=====` stay raw at P0, by design). The M − 1 shortening of the block text is NOT OBSERVED on the L1 route:
item 9 (same battery) emitted `lmx_graph_word(l2_g, "====", 4U)` — the raw word with its raw length — and the
run prints it raw. The raw comment content is consumed at P0 and is not present in the tree (`p0
quotes_raw_n3.lmx` prints only the fields `a: 1`, `b: 2`; the `boundaries` mode records 0 rows), so the
preserved-comment check of the plan is not observable on this route. VERDICT: acceptance holds for both forms at
N = 3, 4, 80; the M − 1 shortening of the block text is ABSENT on the L1 route (item 9), and the preserved
comment content is not observable at P0.

**Row 7 — the level marker of `-`: length 3–80, closing per the trailer rules.** `quotes_dash_lengths` (markers
`---`, `----` and an 80-dash marker inside `D`): accepted; the tree holds `Point`, `Mid`, `Tail` under `D` — the
markers closed the levels. 81 dashes refused (row 4). VERDICT: holds.

**Row 8 — code 0, backslash, empty lines and indents.** `quotes_nul` accepted, the atom holds the NUL (the print
stops at it); `quotes_backslash` accepted with the raw `a\b\c` (no escaping); the blank-line probe (`"""a␊␊b"""`)
accepted, the atom keeps the blank line; outer levels unchanged in all three. VERDICT: holds at P0.

**Row 9 — a portion of input breaks inside a long opener/closer (incl. N = 80) or inside a long inner series;
the result matches the whole input; the break after the 3rd sign does not complete the count.** Covered by item
4 of this battery (same tool): for `quotes_n80` and every streaming fixture, `bytes` (a cut at EVERY byte,
including all breaks inside the series), `offsets:3,4,80` and `each:` agree with the whole parse
(equal = readings); the break after the 3rd SIGN of a long series verified equal (`each:offsets:6` on the
81-file). The one divergence family: the 81-length refusal diagnostic differs by delivery (item 4). VERDICT:
holds; the diagnostic divergence is item 4's.

**Row 10 — separate plain literals with delimiters vs without: separate elements without gluing; a refusal
without the required delimiter.** `x: "a" "b"` → TWO separate atoms `"a"`, `"b"` — no gluing (holds). BUT
[Amended per coder (4 Dec): the row-10 case is TWO literals without a separator, not the single pair. Coder probes (dev/pointer_forms/coder/p2911/probes/str_adjacent*.lmx): `x: "a""b"` refuses 18 «missing separator after quoted token» on str07 AND on HEAD; `x: "a" "b"` gives two elements without joining; `x: "abc"` is ONE legal literal (both tools identical). The row HOLDS — the refusal of adjacent literals is in place; the single pair is not its case.]

[The earlier probe note, superseded: `x: "abc"` (a single pair — no 3–80 delimiter) is ACCEPTED as one atom `abc` (exit 0), where the row expects a
refusal («без требуемого разделителя — отказ»): the str07 parser still accepts the python-like single-pair
string form. VERDICT: DIVERGENCE, recorded AS-IS for the lead — the plan row expects a refusal and the parser
accepts the two-quote form.

**Row 11 — an unclosed string refuses; a string among fields and in a nested form parses on after a correct
close.** `quotes_unclosed_double/single/n80_refused`: refused (`error 4: unterminated python-like string
literal`); `quotes_field_and_nested`: accepted — the strings inside the nested `D` (`x`, `y`) and the field `z`
are recorded and the structure continues. VERDICT: holds.

## Summary

9 of 11 rows hold on linux-str07 at the level observable with light runs (P0 plus the streaming and graph-check
routes). The divergences, AS-IS: row 6 — the block-text M − 1 shortening absent on the L1 route (item 9), the
preserved raw-comment content not observable at P0; row 10 — holds (amended: the adjacent-literals case refuses 18 on both builds; the single pair is one legal literal)
expects a refusal; plus the item 4 diagnostic-by-delivery family on the 81-quote refusals (row 4/9 caveat).
