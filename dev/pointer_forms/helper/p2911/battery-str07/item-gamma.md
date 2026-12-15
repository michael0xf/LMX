# battery-str07, item gamma — the imported corpus diagnostics

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13, task (γ). Helper, 4 Dec 2026.
Read-only runs of ready WSL binaries; no build, no lock.

## The four failing fixtures (parser-suite-str07b.out FAIL lines 127-130)

| receipt | fixture |
| --- | --- |
| ps-str07b/126 | tests/parser/imported/01-old-worked/tests/brace_mark_string_payload.lmx |
| ps-str07b/127 | tests/parser/imported/02-lingvamyxa/tests/l1/p0_mix_string_boundary.lmx |
| ps-str07b/128 | tests/parser/imported/01-old-worked/tests/t0.lmx |
| ps-str07b/129 | tests/parser/imported/01-old-worked/tests/test4.lmx |

test3.lmx does NOT fail on str07b (its row pins `exit: 1` + `diagnostic 13@26:3` and the
run answers exactly that; report row `…test3.lmx  1  1  13@26:3  1`). It is excluded.

Binaries: old = /opt/apps/LMX/build2/opus-lw/stage-linux-s5-05/opus-linux-s5-05-graph02/graph_trans-prod.exe,
new = /opt/apps/LMX/build2/opus-lw/stage-linux-str07/opus-linux-str07-graph02/graph_trans-prod.exe.
Invocation `graph_trans-prod.exe 0 entry 0 -- p0 FILE`; fixtures copied to /home/mtk/bat/gam/.
Runs saved to /home/mtk/bat/gam/old/*.tree and /home/mtk/bat/gam/new/*.tree.

## The expectation the suite compares against

The runner is the L2 program tools/suite.lm2 (`parser_suite`, parser_case —
/opt/apps/LMX/dev/linux_bootstrap/sonnet/astra_port/tools/suite.lm2:1782). Per case it runs
`p0 FILE`, cuts the stdout at `\nl2_eternal_driver:` (parser_output, :1662) and compares
byte-exact with `stdout_exact` or `stdout_file`; the file of `stdout_file` is read RELATIVE TO
THE REPO ARGUMENT (parser_text_check, :1681, `suite_path(repo, expected)`). A missing file
answers -1 and the case FAILs regardless of the tree.

The battery ran with repo = the snapshot /opt/apps/LMX/build2/opus-lw/str06-battery/repo
(its expectations.json holds exactly the 556 scanned paths). The four rows (snapshot
expectations.json :755-777) pin:

```
"exit": 0,
"authority": "The saved P0 string-mark correction; the imported input remains unchanged.",
"stdout_file": "tests/parser/previous-l1/goldens/<name>.stdout"
```

Carriers: tests/parser/previous-l1/goldens/{brace_mark_string_payload,
l1_p0_mix_string_boundary,t0,test4}.stdout (274 / 776 / 3591 / 3364 bytes).

## Root cause of the FAILs: the snapshot lacks the carrier directory

`str06-battery/repo/tests/parser/` contains only `current/` and `imported/` — there is NO
`previous-l1/` in the snapshot. The runner cannot read the pinned files, `parser_text_check`
answers -1, all four FAIL. The other 13 red rows of str07b are the pending N-reader pins of
the current corpus (quotes_81_*, quotes_nul, quotes_field_and_nested, t236_*, prefix_type_*,
resume_escaped_crlf — authorities "No production P0 run yet"), a separate, known redness.

## Per fixture

### 1. brace_mark_string_payload.lmx

Source: `text: "keep {mark} inside string"` (one double quote each side).

Old tree (s5-05, 9 lines) and new tree (str07, 9 lines) are identical (`diff` empty); the
receipt ps-str07b/126 is identical to the new run; each equals the golden after the
driver-line cut (`head -c 274 | cmp` — MATCH on old, new and receipt):

```
      atom ""keep {mark} inside string""
        MIX at 6 structure fields=1
          atom "mark"
```

Expectation: previous-l1/goldens/brace_mark_string_payload.stdout (274 bytes), authority
"The saved P0 string-mark correction; the imported input remains unchanged."
Grammar: the string is ONE double quote — N = 1 < 3, so it is not a raw series.
Verdict: the NEW tree follows the grammar — YES (and it equals the old tree and the
recorded expectation byte-for-byte).

### 2. p0_mix_string_boundary.lmx

Four string rows. Old (21 lines) == new (21 lines) == receipt 127; each equals the golden
after the cut (`head -c 776 | cmp` — MATCH on old, new, receipt). The pinned rows:

```
      atom ""broken { stays in string""                  # bare { inside: no MIX, text whole
      atom ""keep {mark: nested} exact""
        MIX at 6 structure fields=1                      # balanced braces: mark pinned as a child
          frame head="mark" body=structure fields=1
            atom "nested"
      atom ""keep {text: \"}\" tail} exact""             # escaped close: no MIX
      atom ""keep {unclosed exact""                      # unclosed brace: no MIX
```

Expectation: previous-l1/goldens/l1_p0_mix_string_boundary.stdout (776 bytes), same
authority line. Grammar: every row uses single double quotes — ordinary literals.
Verdict: YES.

### 3. t0.lmx

Old (105 lines) == new (105 lines) == receipt 128; equals the golden after the cut
(`head -c 3591 | cmp` — MATCH on old, new, receipt). The only MIX-inside-string rows:

```
            atom ""This part is {color: red} marked {end} document data over ordinary Structures.""
              MIX at 14 structure fields=1
                frame head="color" body=structure fields=1
                  atom "red"
              MIX at 34 structure fields=1
                atom "end"
```

Everything else of t0 (marks outside strings, backtick atoms, the `---` margins, the
tail cutter `end: harvest`) matches the golden on both builds.
Expectation: previous-l1/goldens/t0.stdout (3591 bytes), same authority line. Grammar:
the note string is an ordinary literal (single double quotes); its braces are pinned by
the string-mark correction as MIX children, the atom text stays whole.
Verdict: YES.

### 4. test4.lmx

Old (102 lines) == new (102 lines) == receipt 129; equals the golden after the cut
(`head -c 3364 | cmp` — MATCH on old, new, receipt). Rows:

```
          atom ""This part is {red} marked {end} document data over ordinary Structures.""
            MIX at 14 structure fields=1
              atom "red"
            MIX at 27 structure fields=1
              atom "end"
```

The rows region holds ordinary string atoms (`"north field"` …, printed
`atom ""north field""`) with the `{gray}`/`{cyan}` marks as MIX children of the rows —
as pinned. Expectation: previous-l1/goldens/test4.stdout (3364 bytes), same authority
line. Grammar: ordinary literals throughout; no N ≥ 3 series in the file.
Verdict: YES.

## The grammar lines that decide the point

docs/spec/LMX_grammar.ru.md:

- :151 — «Строки в двойных кавычках и символьные константы в одинарных следуют ANSI
  C/C99, включая широкие формы `L"..."`, `L'...'`, escape-последовательности и склейку
  обратной косой черты с немедленно следующим физическим переносом.» — what all four
  fixtures use.
- :191 — «Текст ограничивается сериями из N одинаковых двойных (`"`) или одинарных
  (`'`) кавычек, где 3 ≤ N ≤ 80. Вся открывающая серия задаёт N; ровно столько же
  кавычек того же вида закрывают текст.» — the raw series; N ≥ 3, so a two-quote series
  is NOT a raw string, and a single pair is an ordinary literal.
- EBNF :1020-1023 — `raw_quoted_literal ::= quote_run(Q, N) raw_quoted_content(Q, N) quote_run(Q, N)`
  `where Q is DOUBLE_QUOTE or SINGLE_QUOTE and 3 <= N <= 80`.
- EBNF :1057-1058 — `ordinary_string_literal ::= ? an ordinary C99 double-quoted literal,
  including its optional L prefix and escapes ?`.
- EBNF :1070 — `// Raw quote runs are recognized as complete runs, before ordinary quotes.`

The strings patch's N-reader (series 3..80) therefore cannot reach any string of these
four fixtures: each written string carries exactly one quote on each side. The observed
trees agree: s5-05 and str07 produce the identical tree, byte-equal to the recorded
carrier.

## Verdict

The NEW tree follows the grammar for all four: YES.
«Миграция импортированного корпуса по правилу» — confirmed; but the second half of the
formula does not apply: NO expectation needs updating with an anchor. The pins
(expectations.json :755-777, authorities "The saved P0 string-mark correction; the
imported input remains unchanged") already hold on BOTH builds. Expected outcome of the
suite rows: PASS. Observed: FAIL. Applicable rule: the runner reads `stdout_file`
relative to its repo argument; the observed failure is the battery snapshot missing
`tests/parser/previous-l1/` — an infrastructure gap of the battery run, not a parse
divergence and not a norm question. Repair: carry `tests/parser/previous-l1/` into
`str06-battery/repo` (or run the suite with repo = the checkout). Re-running the suite
after that should turn the four rows green with no other change.
