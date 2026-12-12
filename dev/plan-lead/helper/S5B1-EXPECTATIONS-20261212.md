# S5B1-EXPECTATIONS — every reference line the slice S5b-1 touches (12 December 2026)

S5b-1 is the selection of a member by an expression number (К55 item 1, `LMX_blog/q/coder-self-answers-20261212.md:541-545`).
The decision К55 (the section `#k55-expression-occurrence-slice`, :519-600) rules the device: the number of an
occurrence is evaluated ONCE per statement, before the statement that holds the occurrence, into a temporary place
(item 2, :546-553) — a branch not taken evaluates nothing (zero calls), every occurrence is evaluated at each
execution of its own statement, two occurrences are two evaluations, and operands written earlier than the
occurrence that can have action are evaluated first, left to right; the positions of S5b-1 are both sides of an
assignment, the operand `@`, the operand of an `if` condition, an actual, the value of `return`, and the operand of
an expression inside them, while the condition of `while` is the named refusal `occurrence_in_loop_condition` until
a later slice writes the intro inside the loop body. The member place is selected by a chain over the number with no
offsets (item 3, :554-560): the temporary place has the member's TYPE (`@TYPE`) and is written 0 by the intro; the intro's places are named `lm_n<N>` (the number) and `lm_o<N>` (the place of the member), one `N` for the pair of one intro, `N` the first number free among the names the lowering makes in the function (`lm_x`, `lm_f`, `lm_r`, `lm_p`, `lm_local` and the intros before it) and among the names of the source — no intro competes with a frame for a number, and a frame registered after an intro cannot take its number (К55 item 9 amended by the lead), then
`k = 0` gives `place := @f\field_0`, `k = 1` the next, up to `result\count`, every name spelled by the one function
`Lower\lmx_size_t_text_to_int\spell` that spelled the frame record; the read is `place[0]`, the write
`place[0] := …`, the address is `place`; with one same-named member there is no chain and the place is that member.
The range check and its refusal are NOT in S5b-1 (item 4, :561-567): the default branch — the number beyond —
leaves the place zero and is the one place where the later declared-failure slice writes `occurrence_range`.
Same-named members of different TYPEs with an expression number are refused at typing, rule `occurrence_types`
(item 5, :568-573); a member Structure under an occurrence is refused `occurrence_member_structure` (item 6,
:574-576); the call of a method by an expression number is refused `occurrence_call_expression` until S5b-2 (item
7, :577-580). The names of the places the intro makes follow the spelling `lm_xN` and take the first free number
(item 9, :585-586).

This table was written from the files before any run of the slice's code. The state it describes is the lead's
S5a-2 tip `6f67c4a2e` (read with `git show`, never checked out) plus S3a's classifier item: the S3a worktree
`\\wsl.localhost\Ubuntu\opt\apps\LMX-s3a-wt` was read read-only, and `kernel/typing.lm2` and
`tests/typing-reference.txt` are byte-identical between the tip and that worktree (verified by `diff` — the
classifier's S3a-2a/2b state has not yet produced the reference rows S3A-EXPECTATIONS rules; where its table says a
line becomes X, S5b-1 treats X as the "was"). Norm: `docs/spec/BRACKET_SUBPARSER.en.md` §9-§10 and
`html/LMX_semantics.en.md` 13.1. Facts inventory: `dev/plan-lead/helper/REPORT-S5B0-20261212.md`.

## 1. typing-reference.txt — no existing line changes; one case is appended

**The greps (the brief's instruction, run at `6f67c4a2e`).**
`grep -n "occurrence\|selection\|\[k\]\|\[N\]\|\[5\]"` on `tests/typing-reference.txt` — **0 lines**. A fixed-string
`grep -Fn '\['` on the same file — **0 lines** (no `s\[`, no `\[k]`, no occurrence spelling of any shape). The same
fixed-string grep on the generator `lmx-dev/redesign/sonnet/typing/typing_samples.py` — **0 lines**. The `<?>`
lines of the reference are :3139, :3311, :3483, :4093, :4601, :4647, :4691, :4738, :5118, :5120, :5164, :5209,
:5254, :5301, :5347, :5393, :5439, :6287, :6461, :6634, :6680, :6937, :6983, :7659, :7708, :7799, :7845,
:8607, :8611, :8654, :8658, :8701, :8705 — mixed-type operation results, unknown called methods and the declaration
counters; **none is an occurrence place**. So **no existing line of typing-reference.txt reaches the expression
branches, and none changes**: the file is byte-identical under S5b-1 unless the case below is appended.

**The code that changes (no reference line reflects it today).** The two TYPE-0 returns S5b-1 replaces:

| file:line | was | becomes | the rule |
| --- | --- | --- | --- |
| kernel/typing.lm2@tip:305-306 (branch `squared:` at :297) | `if: result\selection = Binding\selections\expression` / `return: 0` — the place of an expression occurrence leaves with `made\type` unset | the place takes the TYPE of the member: `made\type :=` the declared TYPE of the selected member, read the way the static mark reads it at :307-308 | К55 item 3: the temporary place has the member's TYPE; the expression's TYPE is the member's declared TYPE (a static mark already gets it at :307-308, unchanged) |
| kernel/typing.lm2@tip:332-334 (branch `subscript:` at :324) | `if: result\selection = Binding\selections\expression` / `made\type := 0` / `return: 0` | the same: the member's TYPE instead of 0 | the same |

(`REPORT-S5B0` §2 cites main's :305-306 and :331-334; at the tip the subscript numbers are :332-334. `typing.lm2` is
byte-identical between the tip and the S3a worktree, so the numbers hold after S3a.)

**The appended case (К55 item 10: "эталоны типизации — строка вхождения с выражением получает TYPE").** Since no
typing case carries an occurrence today, the ruled line enters by an appended case in `typing_samples.py`. Device
note for the executor: the generator prepends the shared `REC`+`DATA` prelude to every case and `RUN` counts the
DATA fields (typing_samples.py@tip:17-44, `RUN` at :47), so **extending the prelude with a Structure of same-named
members would change the source-bytes of every case header in the reference**; a case on the existing prelude needs
no same-named pair — one member is enough for the TYPE (the chain is the lowering's device, К55 item 3: with one
same-named member there is no chain), and binding already accepts it (the range check
kernel/binding.lm2@tip:874 `occurrence >= found` passes with `occurrence` left 0, and `written = 0 && found > 1U`
at :885 does not fire).

Sketch (the spellings the rule determines; the list spelling is the grouping printer's, mechanical — no occurrence
case exists in `tests/expression-reference.txt` to copy, grep `\[` there is 0, and expectations are written by hand
from the printer's rules, never from a run):

| source | the ruled typed text |
| --- | --- |
| `Rec\[n]m` (`Rec` holds `int: m 1` once; probe's DATA holds `size_t: n 6U`) | the occurrence node carries **`<int>`** — the member's TYPE (today the same node carries `<?>`, the :305-306/:332-334 behaviour); the number word's node carries **`<size_t>`** |

**Byte-identical by name (could change, does not).** The static-occurrence cases — **none exists** (the greps
above); the static branches `kernel/typing.lm2@tip:307-308` and `:335` are untouched by S5b-1, and a static
occurrence had its declared TYPE before. The plain-index cases that reach the sibling element branches (:309-313,
:336-337) — `index_pointer` :3526, `index_array` :3571, `index_pointer_pointer` :3616, `index_char` :3661 —
byte-identical: the element branch is untouched. The six `<?>` declaration-counter lines :8607, :8611, :8654,
:8658, :8701, :8705 become S3a's `[n0]int` texts under S3a (S3A-EXPECTATIONS rows) and stay byte-identical through
S5b-1 — S5b-1 touches the occurrence positions only. The refusal rows of typing (E15/E18/E20/E21) are untouched.

### 1b. typing-reference.txt — the two appended cases of `occurrence_types` (the ruling of the lead)

The rule `occurrence_types` is a TYPING refusal, so the reference of its stage claims it. The cases are
appended to `typing_samples.py` WITHOUT touching the shared prelude — the Structure with the two same-named
members is declared in the case's own body, in the form the generator's cases allow:

| source | the expected lines | the rule |
| --- | --- | --- |
| (a) `Rec:` holding `int: field 10` and `double: field 2.5`; the probe reads `Rec\[k]field` with `int: k` | `refused occurrence_types` with the count and the slot written from the rule (the members enumerated by the count of Binding, each TYPE from the slot the count leaves) | К55 item 5: same-named members of different TYPEs under an expression number are refused at typing; the slot is the declaration's, as every typing refusal |
| (b) `Rec:` holding two same-named members of ONE TYPE; the same read | the occurrence node carries the member's TYPE — the positive side of the same rule | the TYPEs are equal when their descriptors are one (the intern of Types) |

The entry of the lower reference (the `occurrence_types` refusal case of section 6) stays as the end-to-end
check that the refusal reaches the record of the job.

## 2. binding-reference.txt — byte-identical BY NAME

The binding is untouched by S5b-1 (К55 item 10: "строка связывания (выбрано на исполнении) не меняется"): the
run-time-selection mark stays, the driver's run-time-selection line printing stays (`tests/binding.lm2@tip:304-317`
— the comment :304-305 and the `if: result\selection = Binding\selections\expression` block :306-317; the only
occurrence mention in the file). Every occurrence case, by name, with the tip's header lines:

| case | binding-reference.txt@tip | the ruled line |
| --- | --- | --- |
| path_occurrence | :392 | `name [1]f -> structure 0 0 1` |
| path_occurrence_call | :404 | `call [0]f: -> method 0 0 0 formals` |
| path_occurrence_missing | :416 | `refused B2 0 2 0 2` |
| path_occurrence_sum | :425 | `name [1 + 1]f -> structure 0 0 2` |
| path_occurrence_product_call | :439 | `call [2 * 1]f: -> method 0 0 2 formals` |
| path_occurrence_group | :453 | `name [(3 - 2)]f -> structure 0 0 1` |
| path_occurrence_beyond | :467 | `refused B2 0 2 0 2` |
| path_occurrence_not_defined | :480 | `refused E18 0 2 0 2` |
| refuse_negative | :493 | `refused B2 0 2 0 2` |
| refuse_floating | :506 | `refused B2 0 2 0 2` |
| path_occurrence_word | :519; the run-time-selection line :532 | `name [k]f -> structure 0 0 0 name f among 2 selected at run time` — the only such line |
| path_occurrence_structure_beyond | :534 | `refused B2 0 2 0 2` |
| duplicate_data | :125 | `refused B5 0 3 0 0` |
| member_structure_bare_in_code | :133 | `refused B5 0 2 0 2` |

Also byte-identical: the generator's occurrence block `lmx-dev/redesign/sonnet/binding/binding_samples.py` (binding
untouched; grep counts 21 `occurrence` mentions there, all today's).

## 3. lower-reference.txt and the generator lmx-dev/redesign/sonnet/lowering/lower_samples.py

**The refusal that leaves the code.** The two named returns of the lowering are replaced by the selection:
`kernel/lower.lm2@tip:865` (the subscript branch of `Lower\job_node_to_int\expression`, the `if` at :864) and
`kernel/lower.lm2@tip:975` (the operand's square branch `Printer\field\square`, the `if` at :974). The reference
entry that expects them: `== refuse_occurrence_expression 214 21 0` at **lower-reference.txt:2672** (source
:2673-2685, the rule text `occurrence_expression` 21 bytes, methods 0), written by the refusal entry at
**lower_samples.py@tip:758-759**. К55 item 10's word is «снимается» (the case is removed, «его дата возврата
настала»); the same source returns lowered as `occurrence_expression_read` below — under К55's five names, not
under the old one. (The brief reads the row as "becomes lowered"; К55's verb removes the refusal form. If the lead
wants the old name kept for the lowered case, that is a divergence from item 10's list, recorded here.)

**Byte-identical: the constant cases.** К55 item 1 makes S5b-1 the expression number only; the constant path
(S5a-2's `Lower\job_result_to_int\member`, lower.lm2@tip:688-703) is untouched, so:
`occurrence_read` :2408, `occurrence_first` :2451, `occurrence_middle` :2494, `occurrence_write` :2537,
`occurrence_address` :2582, `occurrence_name_once` :2629 — **byte-identical**. Likewise the lowered-only
`cases/struct_occurrence.lm2` (its :34-:66 spells `D\[0]field` … `D\[5]field` — constants only).

**Five NEW cases, appended after the last entry** (`refuse_member_name_clash`, header glued at
lower-reference.txt:2686; the file ends :2693). Places: the FIELDS of the section-10 D
(lower_samples.py@tip:114-116 — `field` six times, `a`, `b`) plus `int: k 1`, the source of the removed refusal
(:2673-2685). The declarations and the `init_Frame_1` text of each new case are the occurrence_read ones
(lower-reference.txt:2422-2441) plus the `k` place and its default `f\k := 1,` — mechanical, the generator's
`spelled()` settles the names (lower_samples.py:12-25).

### occurrence_expression_read

Source code: `return: probe\[k]field`. The intro precedes the statement (К55 item 2); the place temp has the
member's TYPE and the intro writes 0 (item 3); the chain runs over `result\count` = 6; the read is `place[0]`.

    run:
        size_t: lm_x1 f\k
        @int: lm_x2 0
        if: lm_x1 = 0
            lm_x2 := @f\field_0,
        else:
            if: lm_x1 = 1
                lm_x2 := @f\field_1,
            else:
                if: lm_x1 = 2
                    lm_x2 := @f\field_2,
                else:
                    if: lm_x1 = 3
                        lm_x2 := @f\field_3,
                    else:
                        if: lm_x1 = 4
                            lm_x2 := @f\field_4,
                        else:
                            if: lm_x1 = 5
                                lm_x2 := @f\field_5,
                            else:
                                [the default branch: nothing written — the place stays 0]
        return: lm_x2[0]

Mechanical, the generator settles: the temp numbers `lm_x1`/`lm_x2` are the first free numbers of the function
(К55 item 9; the prefix `lm_x` is already the lexical frames' — `lower_call.lm2@tip:252` writes
`@Frame_N: lm_x<N> e\cells[N-1]`, so the intro takes the first number the frames and spares leave free); the
compared literals are bare decimals (the one number writer `LowerOut\text_number_to_int\write`,
lower.lm2@tip:247 — the same that wrote `field_5`); the last member stands behind its own comparison because
`D\[6]field` is absent (BRACKET_SUBPARSER §10 :177; К55 item 4) and the chain's default writes nothing — its
visible form (an empty `else:` or its omission by the printer) is the statement writer's
(lower.lm2@tip:1401-1440); the depth of the nesting and the 4-space steps are the printer's margin.

### occurrence_expression_write

Source code: `probe\[k]field := 77` and `return: probe\[k]field`. Two occurrences — two evaluations (К55 item 2);
the head of the assignment is lowered before the value (REPORT-S5B0 §4, main lower.lm2:989-996), so the first
intro precedes the assignment line; the write is `place[0] := …` (item 3).

    run:
        size_t: lm_x1 f\k
        @int: lm_x2 0
        if: lm_x1 = 0
            … (the chain of read, over field_0 … field_5)
        lm_x2[0] := 77,
        size_t: lm_x3 f\k
        @int: lm_x4 0
        if: lm_x3 = 0
            … (the same chain, over lm_x3/lm_x4)
        return: lm_x4[0]

Mechanical: the second intro takes the next free numbers (item 9); the chain text is the read's.

### occurrence_expression_address

Source code: `@int: place 0`, `place := @probe\[k]field`, `return: place[0]`. The `@` operand is a position
(К55 item 2); the address of the selected place IS the place temp (item 3: «адрес — place»).

    run:
        @int: place 0
        size_t: lm_x1 f\k
        @int: lm_x2 0
        if: lm_x1 = 0
            … (the chain of read)
        place := lm_x2,
        return: place[0]

### occurrence_expression_once

The number is a CALL evaluated once (BRACKET_SUBPARSER §10 :178: "Two calls to `myIndex()` return 0 and 5.
Observe reads of 10 and 60 with two evaluations"). The once-property is visible in the text: the call stands ONCE,
in the number temp's declaration, and the chain compares the temp six times without repeating it. The case is a
`whole()` one (a second method that counts and returns 0 then 5), whose group layout and call machinery are the
existing device's — the frame-taking, actual and give-back lines are exactly `call_pair`'s
(lower-reference.txt:194-240, the device lower_samples.py:67-76), and a call inside the same group's frame follows
`lower_call.lm2@tip:379-390`. The ruled lines of one read:

    size_t: lm_x1 [the myIndex call, spelled as the call device spells it]
    @int: lm_x2 0
    if: lm_x1 = 0
        … (the chain of read, over the temp — no call inside the chain)
    return: lm_x2[0]

Mechanical: whether the call's own result declaration IS the number temp (`size_t: lm_x1 probe\myIndex(e, …)`, the
`int: lm_r2 pair\sum(e, lm_f2)` form) or a copy after the call's `lm_r<k>` — the executor records which the device
writes; the call text itself is the existing call device's, byte-settled by its cases.

### occurrence_expression_skipped_branch

A branch not taken makes zero calls (§10 :178; К55 item 2: the intro precedes the STATEMENT holding the
occurrence, so it stands inside the guarded block). The case guards a read (or write) whose number calls behind an
`if` whose condition does not take the branch; the ruled text shows the intro INSIDE the if's block and nothing
before the `if`:

    if: f\gate = 1
        size_t: lm_x1 [the call]
        @int: lm_x2 0
        if: lm_x1 = 0
            … (the chain)
        [the guarded statement through lm_x2]
    [what follows the if — no intro here]

Mechanical: the condition's shape (a place comparison; a folded-constant condition prints as `constant_in_condition`
does, lower-reference.txt:1634-1663) and the exact source sketch are the executor's device choices within the rule.

### The three refusal entries of К55 item 10

К55 item 10 adds the refusals `occurrence_types`, `occurrence_in_loop_condition`, `occurrence_member_structure`
to the same reference (:587-596, one sentence with the five cases). Their carrier is the refusal device of the
lowering reference (the rule text where the declarations are, methods 0 — lower_samples.py `refusal()`, :63-66;
compared by tests/lower.lm2:129). The plumbing carries a typing-raised rule too: the translation job runs
Binding → Expression → **Typing** → Lower and the refusal record is the job's one record
(kernel/translation.lm2@tip:96-108), the same record the driver reads. Minimal sources: `occurrence_types` —
same-named members of different TYPEs with an expression number (`int: field 10` and `double: field 2.5` beside
`int: k 1`, read `probe\[k]field`), raised at typing (К55 item 5); `occurrence_in_loop_condition` —
`while: probe\[k]field = 0` (item 2); `occurrence_member_structure` — a member Structure under an occurrence, with
a constant and with an expression number (item 6). The expected rule texts are the three names, byte-written as the
`refuse_*` entries write them. (Executor's first verification on the fixed TinyCC list: that the typing-raised
`occurrence_types` reaches the job's refusal record — the :96-108 plumbing says it does.)

## 4. tests/translation.lm2 — no line changes

**The greps.** `grep -n "occurrence"` on `tests/translation.lm2` at the tip — **0 hits**. `grep -n "refus\|rule\|B5\|B4"`
— the refusal expectations are :100 (`LowerCheck\text_bytes_expected_to_int\same(refusal\rule 2U "B5")` — the
B4→B5 change S5a already made, REPORT-S5A :87) and :170 (`job\refusal\rule != 0` — any refusal rule, no name).
The translation fixtures `translation-entries.txt`, `translation-program.txt`, `translation-library.txt` hold no
occurrence content (grep 0 in each). **The branch checking the `occurrence_expression` refusal does not exist in
tests/translation.lm2** — the lowering's refusal expectations are read by `tests/lower.lm2` (:60-61 detects the
`refuse_` name, :129 compares the rule) from lower-reference.txt's refusal entries; what leaves is the entry at
lower-reference.txt:2672-2685 named in section 3. The `:100` branch's `"B5"` expectation is untouched (binding
untouched); the `occurrence` mentions in `tests/translation_map.lm2` and friends are `TranslationOccurrence`, the
edit-API record — another device, untouched.

## 5. The lowered-only registry

`lmx-dev/kernel-draft/bootstrap-check.json`@tip:1-7 holds **no case list** (format, inputs, entry, data_model,
targetOs) — **no line of it changes**. The lowered-only registry is
`lmx-dev/bootstrap/check_kernel_draft.py`: the comment :115-119 and

    LOWERED_ONLY = {
        "struct_occurrence": "D\\run",
    }

at **:120-122** (the same numbers in the S3a worktree, whose :115-119 comment is the amended five-line one).
S5b-1 adds the second line: `"struct_occurrence_expression": "D\\run",` — the entry the case's own head names
(К55 item 10; the shape of `struct_occurrence`'s). The registry's comment stays true: the temporary Python
bootstrap keeps refusing both forms the new case needs (a path step to an occurrence square —
`lmx-dev/bootstrap/syntax.py:798`; same-named members of one Structure — `lmx-dev/bootstrap/model.py:720` and
:903; REPORT-S5B0 §9), so the case stands in `lmx-dev/kernel-draft/cases/struct_occurrence_expression.lm2`
(a NEW file) outside the ordinary closure, watched at check_kernel_draft.py:416-418.

## 5b. The lowered acceptance case `cases/struct_occurrence_expression.lm2` (К55 item 10)

The case is lowered only (`LOWERED_ONLY` gains `struct_occurrence_expression` → `D\run`), outside the
ordinary closure; the pattern is `cases/struct_occurrence.lm2`. The source, written from the rule and the
bracket contract, section 10:

- The Structure `D` holds the fields of section 10 (field six times among `a` and `b`) and the method `run`
  stands in `D`, so every step's owner is the frame `f`.
- A call counter at the level of the module and the method `myIndex()` returning 0 the first time and 5 the
  second (a module place and an `if` — the draft expresses both, REPORT-S5B0 §9).
- The checks: the two reads `D\[myIndex()]field` give **10 and 60** and the counter stands at **2**; a branch
  that is not taken guards a read whose number calls, and the counter does not move (zero calls); a write
  through the selected place changes that occurrence only (77 read back, the neighbours unchanged); the
  address of the selected place taken, written through and compared as in the constant case (88 read back by
  the selected place, the fourth and the sixth occurrences at different addresses); the neighbours keep their
  values.
- The exit code is 0 where every check holds and the number of the check that failed.
- The header sentence: the row "an evaluation error propagates before a write" waits for the declared-failure
  channel (К55 item 4) — not lowered by S5b-1.

## 6. design/stage-3-translator/COMPILE-REFUSALS.md

The section "Rows of the occurrence slice and of P2: draft rule names (12 Dec)" (:190-212; the table header :202).
The row **`occurrence_expression` (:207) leaves** — its refusal leaves the code (the two returns
lower.lm2@tip:865/:975 become the selection; the row's own text already names S5b as its return date). Four rows
enter after `member_name_clash` (:209):

| row | kind | minimal source | norm | status |
| --- | --- | --- | --- | --- |
| occurrence_types | compile-time refusal at typing: same-named members of different TYPEs under an occurrence whose number is an expression — the TYPE of the place is one at compile | `int: field 10` and `double: field 2.5` in one DATA, read `D\[k]field` with `int: k` | К55 item 5 (К50 item 4): the members are enumerated by the same count of binding, each TYPE from the slot the count left, equal when the descriptors are one; the check runs for every expression occurrence where the count is above one — a constant has no limit | written by S5b-1 (typing decides; К55 item 1 puts the single TYPE in S5b-1) |
| occurrence_in_loop_condition | compile-time refusal of the lowering: an occurrence whose number is an expression standing in the condition of `while` — the intro must stand inside the loop body to keep the once-per-execution rule, which no slice writes yet | `while: D\[k]field = 0` | К55 item 2 (last sentence): «Условие `while` — именованный отказ … до среза, который пишет вступление внутрь тела цикла» | written by S5b-1 (the refusal); the intro inside the body is a later slice |
| occurrence_member_structure | compile-time refusal of the lowering: the member an occurrence names is a member Structure — the record of a frame holds variables only, and a step through such a member needs a cell no slice gives it yet | a DATA with a member Structure `s`, read `D\[k]s` with a constant and with an expression number | К55 item 6: the refusal holds with a constant and with an expression until the slice that gives a member Structure a frame of its own; the literal-record view (S5A2 F6/F11) stays an open point | written by S5b-1 (the refusal); the member's own frame is a later slice |
| occurrence_call_expression | compile-time refusal of the lowering: a METHOD occurrence whose number is an expression — without the refusal the call would silently take occurrence 0 (REPORT-S5B0 §6), and a C name cannot be chosen at run time without the table of same-named methods | `s\[k]f()` | К55 item 7: «Вызов метода по числу-выражению — именованный отказ `occurrence_call_expression` до среза с таблицей одноимённых методов» | written by S5b-1 (the moment the expression occurrence lowers; both refusal sites of lower.lm2 serve it), lifted by S5b-2 |

Note recorded: К55 item 10's added-refusal list names `occurrence_types`, `occurrence_in_loop_condition`,
`occurrence_member_structure`; `occurrence_call_expression` enters from item 7 (the brief names it too). `member_name`
(:208) and `member_name_clash` (:209) stay as they are.

## 7. Byte-identical — every other reference the driver compares (the FIXTURES of check_kernel_draft.py:338-353)

| reference | evidence | rule |
| --- | --- | --- |
| forms-reference.txt | grep `\[` fixed-string — 0 | the slice touches the occurrence positions of the lowering and typing only; no declaration head or form of it lives there |
| header-p0-input.txt, header-p0-expected.txt | grep — 0 | the header emitter is untouched |
| lexer-reference.txt | grep — 0 | the lexer is untouched |
| parser-set-reference.txt, parser-stream-reference.txt, parser-output-reference.txt | the parser is untouched; `tests/parser_set.lm2:308` (`a\[i]b`) is the missing-glue diagnostic of S1+S2, a driver source, no occurrence selection | the parser stages are untouched by S5b-1 |
| printer-sources.txt | holds `== r: S\[5]name` at **:34** — a STATIC constant occurrence, printed by the printer | the printer is untouched by S5b-1, so the line is byte-identical by name |
| static-reference.txt | S3a's three rows (:5945, :5989, :6119 per S3A-EXPECTATIONS) change it; S5b-1 adds none | the type construction of declarations is untouched; the "was" is S3a's post-classifier text |
| expression-reference.txt | grep `\[` — 0 | the grouping is untouched; it prints no TYPE, so the member TYPE cannot appear in it |
| lower-run-reference.txt | grep — 0 | the lowered-run cases hold no occurrence; the lowered base and c_call_one_actual fixtures lower as base (REPORT-S5A :89) |
| translation-entries.txt, translation-program.txt, translation-library.txt | grep — 0 | no occurrence content; the `:100` B5 branch is binding's, untouched |
| lower-reference.txt constant cases, binding-reference.txt, typing-reference.txt (minus the appended case) | sections 2 and 3 above | named there |
| cases/struct_occurrence.lm2 | its :34-:66 spell `D\[0]field` … `D\[5]field` — constants only | К55 item 1: S5b-1 is the expression number; the constant lowered text is byte-identical |

Drivers untouched except through their reference files: `tests/typing.lm2`, `tests/binding.lm2` (:304-317 named),
`tests/lower.lm2` (the refusal reading :60-61/:129 serves the new entries unchanged), `tests/translation.lm2`
(section 4), `tests/parser_set.lm2`, `tests/translation_map.lm2` (`TranslationOccurrence` — another device).

## 8. When written

No hour of its own: the commit is the proof.

End of table
