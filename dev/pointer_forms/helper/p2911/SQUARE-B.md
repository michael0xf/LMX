# SQUARE-B: the re-parse of selector text in the builder

Request ID: CODER-HELPER-S3-SQUARE-20261204-S3. Helper, 4 Dec 2026. Read-only + probe runs; no code edited.

**Effective copy.** Builder = `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2` (sonnet/s5 is the active
carrier). Verified with `python -I -B dev/pointer_forms/coder/p2911/shadow_check.py` against
`build2/opus-lw/strings-check/tree-win` and `tree-linux`: **SAME, shadowed: 0** on both.
`l2_graph_tool.lm2` — SAME on both. The P0 parser is not in the s5 overlay; its carrier is
`dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` — SAME on both trees (line numbers below coincide in all three
copies). `l2_frontend_values.lm2` likewise — carrier `dev/pointer_forms/sonnet/src/l2src/l2_frontend_values.lm2`,
SAME. HEAD at measurement: 2a1123345.

**Norm.** [next_core_tasks_v3.md :530](../../next_core_tasks_v3.md) — the square slice carries "удаление повторного
сканирования"; [:532](../../next_core_tasks_v3.md) — "Устранить повторный поиск и повторный парсинг селектора в
построителе"; [:534](../../next_core_tasks_v3.md) — the builder keeps the occurrence number as an expression and the
name as part of the same path step. [BRACKET_SUBPARSER.ru.md §1](../../../docs/spec/BRACKET_SUBPARSER.ru.md) —
"Отдельные парсеры выражений, повторные сканеры делегированных областей и дублирующие группировщики удаляются";
§3 — the helper passes the start position directly and "предварительно искать конец выражения или парную скобку
перед вызовом основного парсера он не должен". The builder header states the intent:
`l2_graph_build.lm2:6-7` — "The builder reads the P0 tree once and leaves nothing of it in the graph".

## 1. Sites that re-parse already-scanned text through P0

| # | Fact | File:line of the effective copy | Verified by |
| --- | --- | --- | --- |
| 1 | The one P0 re-parse of a selector: `c.lm_p0_parse_bytes(bytes, text_size, @ doc)` — the written bytes of the selector token (frame head text, `lm_graph_p0_data/length` of an `LmP0Text`) are **copied** into a new temporary P0 document, parsed, the value built by `lm_graph_build_expression`, the document destroyed | `l2_graph_build.lm2:920` (fn `lm_graph_build_indexed` :913-935; destroy :930-931) | Read; `grep lm_p0_parse_bytes` over `sonnet/s5/src` — 2 sites total |
| 2 | What triggers it: compound selector — leading `\`, written path, attached index, or a backquote byte | `l2_graph_build.lm2:943-944` (fn `lm_graph_build_selector` :940-952) | Read |
| 3 | A TYPE-role head is re-lexed by `c.lm_p0_type_head(bytes, width, @ parsed)`: the head bytes (`@Model:`, `[]int: v`, `@(N)T:`, head starts `@` or `[`, COLON frame, no trailer, width ≥ 2, bare `[]` excluded :1767-1771) are copied into a second temporary document and the compact-atom lexer runs over them again | `l2_graph_build.lm2:1775` (fn `lm_graph_build_typed_composition` :1763-1910; destroy :1779-1783 and :1803) | Read |
| 4 | `lm_p0_type_head` itself: `lm_own_arena_copy_bytes` of the head text + `lm_p0_append_compact_atom_pieces` — a second scan+lex of already-scanned bytes | `sonnet/src/l2src/p0_parser.lm2:7786-7826` (base-stage carrier; tree-win/tree-linux copies identical) | shadow_check SAME; Read |
| 5 | The same type-head re-parse in the old frontend path (not the builder): `lm_compiler_type_head_read` over a frame head text | `sonnet/src/l2src/l2_frontend_values.lm2:1217` (fn :1196-1230) | shadow_check SAME; Read |
| 6 | Whole-file double parse of the `check … parts` command: the same path parsed twice into two documents (observed whole + built whole) | `l2_graph_tool.lm2:1830` and `:1840` (fn `lm_graph_check_parts_file`) | Read |
| 7 | NOT a re-parse — primary parse entries (one document per source): joined sources `l2_graph_tool.lm2:128` → `lm_graph_build_root` :142; `p0` file :304, :519 (observed probe); parts :1579 (whole, by design of the parts command); `lm_graph_build_file` `l2_graph_build.lm2:2358`; snapshot `lm_compiler_snap_parse` `l2_frontend_emit.lm2:17901` (calls :1867, :2094) | — | grep `lm_p0_parse` over `sonnet/s5/src` |

## 2. The call chain and the per-selector count

Call chains (both end in the single `lm_p0_parse_bytes` at `l2_graph_build.lm2:920`):

```
statement head `a[i]`:
  lm_graph_build_node (:1926)
    :1987 lm_graph_build_typed_composition   – byte[0] gates :1767/:1771, returns 0 for a non-@/[ head
    :2003-2004  classification trio #1       – written[0] + lm_graph_path_text + lm_graph_index_text + memchr(96)
    :2005 lm_graph_build_selector
      :943        classification trio #2     – the same three predicates again
      :944 lm_graph_build_indexed
        :920 c.lm_p0_parse_bytes             – ONE full re-parse of the head token bytes (copied)
        :924 lm_graph_build_expression       – the value, §3.3 one construction, scope 0
        :930-931 destroy

assignment head `a[i] := v`:
  lm_graph_build_node :1983-1984
  lm_graph_build_assignment (:981)
    :983-985  head text = lm_graph_p0_head(frame)
    :993 lm_graph_build_selector
      :943        classification trio (once – no :2004 gate on this branch)
      :944 lm_graph_build_indexed → :920 parse → :924 expression → :931 destroy
```

| # | Fact | File:line of the effective copy | Verified by |
| --- | --- | --- | --- |
| 1 | `lm_graph_build_selector` has exactly two callers: the assignment branch and the node-head branch; each selector occurrence goes through it once | `l2_graph_build.lm2:993` (assignment), `:2005` (node head) | grep over `sonnet/s5/src` — no other callers |
| 2 | Per ONE compound selector occurrence the full P0 re-parse runs **exactly once** (one temp document, destroyed after the value is built) | `l2_graph_build.lm2:920`, `:930-931` | Read |
| 3 | The classification trio (`lm_graph_path_text` :956-970 full byte scan for `\`; `lm_graph_index_text` :890-906 byte scan for `[` skipping `\[`; `c.memchr(…,96,…)` for a backquote) runs **twice** per statement head (gate :2004, then inside the selector :943) and **once** per assignment head; each trio is short-circuited `||`, so `a[b]` costs path_text (whole token, negative) + index_text (stops at the first `[`), and `memchr` runs only when both are negative | `l2_graph_build.lm2:2003-2004` and `:943` | Read |
| 4 | Per ONE TYPE-role head the `lm_p0_type_head` re-lex runs exactly once (and then the selector branch at :2004 is not reached — `typed_composition` consumed the frame; a type-head failure is a build error 2, not a fallback) | `l2_graph_build.lm2:1775`, return :1779-1783 | Read |
| 5 | A selector **inside an expression** (`base[index]` not in head position) is built from the existing tree atoms — no re-parse: the `[` atom is interned and the index is one recursive `lm_graph_build_expression` | `l2_graph_build.lm2:556-567` | Read |
| 6 | A plain word selector costs no P0 re-parse; only the byte passes above plus re-interning of the token bytes (`lm_graph_name_bytes` :1085-1116 backquote-escape scan + `lmx_graph_intern` hash, via `lm_graph_p0_name_word` :1119-1123 — also called again at :2011 when a resolved head word falls through) | `l2_graph_build.lm2:1085-1123`, `:2011` | Read |

**Per-selector count (one written selector occurrence):**

| Head form | Classification byte scans | P0 re-parse |
| --- | --- | --- |
| Compound (`path`, `a[i]`, `` `x` ``), statement head | trio ×2 (up to 6 passes) | 1 (`lm_p0_parse_bytes`, temp doc) |
| Compound, assignment head | trio ×1 | 1 |
| TYPE-role head (`@…`/`[…` + `:`) | byte[0] gates | 1 (`lm_p0_type_head` re-lex, temp doc) |
| Plain word | trio ×2 (all negative) or ×1 (assignment) | 0 |
| In-expression `base[index]` | 0 | 0 (tree) |

## 3. Secondary byte re-scans of already-scanned token text (same construction, no P0 entry)

| # | Fact | File:line of the effective copy | Verified by |
| --- | --- | --- | --- |
| 1 | Name-token re-scan for `` ` `` escapes and decode | `l2_graph_build.lm2:1085-1116` | Read |
| 2 | Int-literal digit re-scan of a token | `l2_graph_build.lm2:111-136` (callers: `lm_graph_declaring` :1911→:1922, `lm_graph_build_pointer` :1028) | Read |
| 3 | Per-atom single-byte/decimal re-checks (`[` 91, `]` 93, signs, digits) | `l2_graph_build.lm2:212-238` (used e.g. in `lm_graph_build_occurrence` :322-342, `lm_graph_literal_sign` :240-246) | Read |
| 4 | memcmp/byte re-checks of head or token text: `"nil"` :1244-1247, `"sys\\descriptor"` :1992, `"int"`/`"char"` :1661-1664, `++`/`--` :2084 | `l2_graph_build.lm2` | grep |
| 5 | Re-interning of atom bytes on every expression step; number spelling re-parsed by the C-side `lmx_graph_number` | `l2_graph_build.lm2:499`, `:555`, `:1964`, `:1970` | Read |

## 4. Reading against the norm

- The norm at plan :532 names two things to remove: **повторный поиск** (the repeated search) and **повторный
  парсинг селектора** (the repeated parse) — both still stand: §2 rows 3 (search, doubled) and §1 row 1 (parse).
- The re-parse re-lexes bytes the main lexer already scanned once, into a copied temp document whose spans refer to
  the copy, not to the source document; the built value then re-enters the same expression builder the original
  tree would have used (`lm_graph_build_expression`, §3.3). This is the "second parser" the book's §1 excludes as a
  separate component — it is one parser entered a second time over a copy, which the acceptance items §8 of
  BRACKET_SUBPARSER ("один вход для каждой структурной пары") measure by entry counts, not by document counts; the
  norm does not fix whether a second document over copied bytes counts as a second вход — **норма молчит**; the
  observation above is recorded so the slice can decide.
- The in-expression index path (:556-567) already does what the norm asks: one entry, tree only. The head path is
  the remainder.
