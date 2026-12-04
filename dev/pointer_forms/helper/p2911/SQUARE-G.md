# SQUARE-G: the empty line vs a redundant `---` before it

Request ID: CODER-HELPER-S3-SQUARE-20261204-S3. Helper, 4 Dec 2026. Read-only + probe runs; no code edited.

## 1. Norm expectations first

| # | Norm | Source |
| --- | --- | --- |
| 1 | Plan item 2 of the square slice orders exactly this comparison: "Отдельно сравнить варианты с пустой строкой и с избыточным `---` перед ней." | [next_core_tasks_v3.md :454](../../next_core_tasks_v3.md) |
| 2 | A one-level drop closes the previous block without a closing word; "Пустая физическая строка даёт полное закрытие на виртуальном уровне −1, поэтому на этой границе не нужен дополнительный видимый отсекатель." | [LMX_grammar.ru.md, «Закрытие блоков»](../../docs/spec/LMX_grammar.ru.md) |
| 3 | The empty line outside protected payload = a closing fence `---` at virtual level −1: completes all open short and vertical forms regardless of indent; repeated, leading and root-level empty lines are idempotent; "Событие не создаёт поле, анонимную Structure, call, исполняемую инструкцию, return или значение"; the next line is checked from the reset root context | LMX_grammar.ru.md, blank-line paragraph |
| 4 | BLANK_LINE: repeated boundaries idempotent, "не синтезирует разделитель", and "Исходные диапазоны фиксируют фактическую границу, а не `---`, вставленный в текст" | LMX_grammar.ru.md, BLANK_LINE paragraph |
| 5 | The bracket wrapper adds no separator of its own: "Пустая строка не синтезирует разделитель." | [BRACKET_SUBPARSER.ru.md §7](../../../docs/spec/BRACKET_SUBPARSER.ru.md) |

**Derived expectation.** At a boundary where the plan expects an empty line (after a vertical body, before the next
root statement), an explicit `---` immediately before the empty line is redundant: §2 says that boundary needs no
visible cutter at all, the fence closes only what the drop closes anyway, and both completion events are idempotent
and create no node. The two spellings must give the **same tree**. If the fence instead materialized its own
anonymous section and captured the following statement, the trees would differ — that is what the probe decides.

## 2. Probes

Byte-identical except the one fence line. `probes/square/cases/sg_empty.lmx`:

```
fn: f
    [3]int: v [1 2 3]
    x: v[1]

int: y 2
```

`probes/square/cases/sg_dashes.lmx`:

```
fn: f
    [3]int: v [1 2 3]
    x: v[1]
---

int: y 2
```

| Fact | File | Verified by |
| --- | --- | --- |
| Probe 1 (empty line at the boundary) | `dev/pointer_forms/helper/p2911/probes/square/cases/sg_empty.lmx` | Written this run; LF endings |
| Probe 2 (redundant `---` at column 0 before the same empty line) | `dev/pointer_forms/helper/p2911/probes/square/cases/sg_dashes.lmx` | Written this run |

Run: `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe -- p0 FILE`
(the `--` separates the harness from the tool arguments; without it the arguments do not reach the dispatch —
observed: the bare invocation prints usage and runs the driver checks). Trees saved:

| Fact | File | Verified by |
| --- | --- | --- |
| Tree of probe 1 | `dev/pointer_forms/helper/p2911/square-cases/sg-p0-sg_empty.txt` | p0 run of 4 Dec 2026 |
| Tree of probe 2 | `dev/pointer_forms/helper/p2911/square-cases/sg-p0-sg_dashes.txt` | p0 run of 4 Dec 2026 |
| `diff` of the two files is empty | — | `diff` |

The trailing `FAIL [R0's program] …` / `l2_eternal_driver: 1 failed of 41` lines are this binary's own p0-mode
driver state and are input-independent: the same line appears for the untouched control case
`sa_decl_no_init.lmx`. They are not caused by the probes.

## 3. The two trees side by side (identical; left = sg_empty, right = sg_dashes)

```
structure fields=2                                   structure fields=2
  frame head="fn" body=structure fields=2              frame head="fn" body=structure fields=2
    atom "f"                                             atom "f"
    structure fields=2                                   structure fields=2
      frame head="[3]int" body=structure fields=2          frame head="[3]int" body=structure fields=2
        atom "v"                                             atom "v"
        Square structure fields=3                            Square structure fields=3
          atom "1"                                             atom "1"
          atom "2"                                             atom "2"
          atom "3"                                             atom "3"
      frame head="x" body=structure fields=4               frame head="x" body=structure fields=4
        atom "v"                                             atom "v"
        atom "["                                             atom "["
        atom "1"                                             atom "1"
        atom "]"                                             atom "]"
  frame head="int" body=structure fields=2             frame head="int" body=structure fields=2
    atom "y"                                             atom "y"
    atom "2"                                             atom "2"
```

## 4. Verdict

**The two spellings give the same tree** — `diff` of the saved p0 outputs is empty. Where they could have differed
and do not:

1. No fence node, no anonymous Structure, no extra field at the root: the root keeps exactly `fields=2`
   (`fn`, `int`) in both trees — the completion events stayed invisible, as the blank-line paragraph requires.
2. `int: y 2` did not become a child of a section opened by the fence: in `sg_dashes.lmx` the root-level `---`
   closed `fn` (the one-level drop that needs no cutter at all) and `y` attaches to the root exactly as in
   `sg_empty.lmx`.
3. The body of `f` is byte-for-byte the same structure in both, including the square VALUE `[1 2 3]` and the
   index head `v[1]` — the redundant fence neither split nor re-attached anything inside the closed body.

So at this boundary the `---` is redundant exactly as the plan's wording suggests, and the observation matches the
norm (§1 rows 2–4): one boundary, one completion, idempotent, no node.

**Open (норма молчит).** The p0 print carries no source ranges, so this probe proves structure identity only.
Norm row 4 says ranges fix the actual boundary rather than the inserted `---`, but range identity of the two
spellings is not observable through `p0` and stays unchecked here; a range-carrying dump or the round-trip check
of plan item 5 would close it. Also single-spot: the probes cover the boundary the plan names (a vertical body
closed before the next root statement); other spots where an empty line can stand were not probed in this task.
