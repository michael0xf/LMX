# Known failures of 18 December 2026: reasons, quotes and what each one waits for (haiku)

Scope: every known failure that opus named on 18 December, plus the two failures of the 17 December list in `RULES-3-5-CHAIN.md` that are not in that list (`graph_tables`, `names_index`). No check is changed by this note. Nothing here is published: the commits `c5d83d88d` and `8c1fa2cd4` (the parser output test fixes) stay unpublished (opus, 18 December), because the part they fix is outside the current grammar.

## Summary

| Case | Status | Reason (short) | Waits for |
| --- | --- | --- | --- |
| `lexer` | known base failure | historical oracle, not applicable | nothing now; CR and CRLF fixtures later |
| `lower` (check 3) | known base failure | historical oracle in the old forms | nothing now |
| `lower_run` | known failure; lowered route parked | the lowerer refuses three methods of the closure | the walk and the switch line (sonnet) |
| `parser_output` | known base failure | the records and declarations parts test the old P0 parser on forms outside the current grammar | opus's decision (18 December) |
| `parser_set` (18) | 9 old reference, 2 stale reference, 7 historical place | see section 5 | nothing now |
| `p0_square_terminal` | known failure; test shape stale | the root has two fields for a `:T` declaration | the owner of the test to update its shape |
| `binding_draft` | known failure: 14 problems (7 sites, each printed twice) | B1 `storage` steps after a call result; the same lines on base | the B1 storage path: the walk's decision (opus to assign) |
| `expression_draft` | known failure: 14 problems on current main (7 sites, each printed twice); E16 gone | the seven B1 `storage` sites of section 7; the 17 December run also had `names_index` E16, now removed | the B1 storage path (opus to assign) |
| `ownership` | known failure | an interior pointer is not found by the copy | the author: questions 1 and 2 |
| `memory` (code 16) | known failure; commit `1777885eb` unpublished | the re-interned name after a checkpoint revert | the author's decision on the derivation |
| `graph_tables` (code 22) | known failure | the test expects four equal slots; the kernel fills four fresh records | the test or the kernel: a decision |
| `names_index` | known failure | the test assigns a type the layout does not declare | the test or the field's type to change |

## 1. `lexer`: known base failure

Quote (`dev/k3-message/haiku/RULES-3-5-CHAIN.md`, 17 December): "Known base failure: LEXER (case `lexer`, `LexerCheck\run`, tests/lexer.lm2). Reason: HISTORICAL_ORACLE_NOT_APPLICABLE. The reference lmx-dev/kernel-3/tests/lexer-reference.txt is a byte-identical copy of lmx-dev/old/kernel-2/tests/lexer-reference.txt (sha256 6fb4d860…, recorded in lmx-dev/kernel-3/tests/MIGRATION-STATE.json). Commit 2787720cd rewrote 313 fixtures of tests/parser/current to the 14 December declaration forms and did not regenerate the reference: ... on this chain 313 of 1162 rows disagree ... Decision (a), Opus, 17 December: no regeneration and no gcc."

Open item, for the day the kernel-3 lexer gets its own reference: restore the CR and CRLF bytes of eight fixtures that became LF in 2787720cd (`blank_12a_crlf.lmx`, `blank_12b_cr.lmx`, `parts_crlf.lmx`, `resume_chunk_cr.lmx`, `resume_chunk_crlf.lmx`, `resume_empty_line_crlf.lmx`, `resume_escaped_crlf.lmx`, `resume_fence_crlf.lmx`), under a `-text` path.

## 2. `lower`: check 3, known base failure

Quote (`dev/k3-message/haiku/LOWER-3-HISTORICAL-ORACLE-20261217.md`): "Status: `lower` check 3 fails for every case. This is a known base failure of the kernel-3 test, not a defect of the kernel. It is recorded like the lexer reference." The reference `lmx-dev/kernel-3/tests/lower-reference.txt` is written in the old forms (`@@: cells 0`, `@Ctx: e`, `int: x 5`, no `S_` frame struct); the lowering prints the kernel-3 forms. It is listed under `historicalOracles` with status `HISTORICAL_ORACLE_NOT_APPLICABLE` (sha256 `409ef2df…`).

## 3. `lower_run`: known failure; the lowered route is parked

Quote (`dev/k3-message/haiku/LOWER-RUN-PARKED-20261217.md`, decided by opus on 17 December): "The draft lowerer refused three kernel methods of the probe's closure, not the probe itself: `message.lm2` `item_to_int\is_thread` (B1, storage: the `parent(description)\storage` path that binding_draft also reports); `literal.lm2` `arena_to_ref_lmx\wide_characters` (B1, storage); `names.lm2` `arena_structure_name_index\field` (`kernel3_return_address_pending`, return)." And: "151 methods were lowered and 3 were refused." And: "Known failure. The lowered route for `lower_run` is closed: no further run through it."

The case's code 5 (`lower_run.lm2:11-13`, from `RULES-3-5-CHAIN.md`): "Message\chunk_size\open(4096U) returned 0 ... Reading does not say which fired." Unverified hypothesis, by reading only (quoted from the same note): "The case's own `run` calls the open without a `sys.bindNatives` before it ... The hypothesis is consistent with the 151 lowered methods, but it is not checked by any run." The three refusals belong to the walk and the switch line (sonnet).

## 4. `parser_output`: the records and declarations parts test the old P0 parser

Decision (opus, 18 December): "the one-pass reader refuses `int{` (a brace glued to its word is «form not written yet», reader.lm2:1230–1238), so `int{ n -5 }` and `int{ n ( 5 ) }` go through the OLD P0 parser only. That parser's compact scanner reads `-5` as one atom, and `T{ name value }` is not a form of the kernel-3 grammar." Record it as a known base failure "with that reason (old P0 probe)", alongside lexer and lower.

Evidence in the repository:
- The reader's refusal (`lmx-dev/kernel-3/kernel/reader.lm2:1237-1238`): `if: past <= at || core <= at || i < core` → `return: Reader\state_code_at_message\refuse(state 99 at "form not written yet: a word with an @ or a Mix mark inside it")`, where the scan at line 1235 stops at `{`.
- No `T{ name value }` record form in `html/LMX_grammar.en.md` (searched for `int{`, `T{`, `{ name`).
- The probe of 23:47 (`parser_output-5.log`): the minus tail of `int{ n -5 }` has family `name` (`steps3 tail family is name 1`), and its name bytes are `45 53`, that is `-5`. So the reader gives one word, not an operation and not a number.
- The parts: `samples 0`, `literals 0`, `names 0` (after the fix in `8c1fa2cd4`, unpublished), `glued_names 0`; `records 31` and `declarations 50` fail (the old P0 probe).

## 5. `parser_set`: 18 failures with their classes

Quote (`dev/k3-message/haiku/PARSER-KNOWN-FAILURES-20261217.md`): "Verdicts in short: nine records follow the rules, and the reference is the old representation (243, 244, 283, 288, 293, 300, 774, 1017, 1093). Two records (429, 430) disagree with the source name, so the reference is stale."

The seven resume records (481, 495, 506, 507, 508, 512, 513) are historical place expectations, measured: "the resumed tree equals the full reading in 17 of 17 waiting reads (`tree result 1`)"; the place expectations (offset, line, phase) differ in seven reads and are historical (`parser_set-3.log`; opus confirmed the classification on 18 December). Without the place check the failure count falls from 18 to 11, the non-resume list.

Rules quoted in that note: grammar 98 (colon), 201 (prefix `@`), 484 and 685 (semicolon), 503 (adjoined unary minus), 975 (a mark inside a word), 1036 (a binary operation has separators), 1110 (`\(2)int\phase`), 1120 (postfix `@`), 1122 (computed TYPE keeps its source head), 1224 (resumed reading follows the rules of a full reading).

## 6. `p0_square_terminal`: the test's shape is stale

Opus, 18 December: "p0_square_terminal: agreed, the test's single-field shape is stale; record it." The window log (`opus-share/p0_square_terminal-2.log`) shows, for every label, the root with two fields: `atom "v"` and `frame head=":[3]int" body=structure fields=0`. A declaration `v :[3]int` is a name and a declaration frame `:T` (Astra §3: «явное `:T` обозначает объявление», «двоеточие примыкает к типу»). How the builder reads `:T` is the walk's and the builder's concern (opus, 17 December).

## 7. `binding_draft`: known failure, 14 problems

Run: `opus-share/binding_draft.log`, the chain run of 17 December: 1648 s, exit 3, `methods bound: 2716`, `problems: 14`. TinyCC on WSL with a 3600 s timeout; with 900 s the run times out (opus, 18 December).

The 14 entries are the same 7 entries printed twice (the second pass follows the second `methods bound: 2716` line). Two of the seven have identical text (both `is`, both at `Records \ value \ type_of(value) \ storage` in `parser_output.lm2`). Each entry is a B1 `storage` step after a call result, and the same lines occur on the chain and on the base (opus, 18 December). First pass, verbatim:

```
lmx-dev/kernel-3/kernel/message.lm2
is_thread
B1
storage
(@KernelRootFields)
parent:
\
>> storage
(@KernelRootFields)
parent(description) \ storage

lmx-dev/kernel-3/tests/physical.lm2
system
B1
storage
\
characters:
\
>> storage
(@KernelTypeFields)
Types \ arena_to_ref_lmx \ characters(arena) \ storage

lmx-dev/kernel-3/tests/parser_output.lm2
are
B1
storage
\
type_of:
\
>> storage
(@KernelTypeFields)
Records \ value \ type_of(value) \ storage

lmx-dev/kernel-3/tests/parser_output.lm2
is
B1
storage
\
type_of:
\
>> storage
(@KernelTypeFields)
Records \ value \ type_of(value) \ storage

lmx-dev/kernel-3/tests/parser_output.lm2
is
B1
storage
\
type_of:
\
>> storage
(@KernelTypeFields)
Records \ value \ type_of(value) \ storage

lmx-dev/kernel-3/kernel/literal.lm2
wide_characters
B1
storage
\
characters:
\
>> storage
(@KernelTypeFields)
Types \ arena_to_ref_lmx \ characters(arena) \ storage

lmx-dev/kernel-3/kernel/deliver.lm2
thread
B1
storage
(@KernelRootFields)
parent:
\
>> storage
(@KernelRootFields)
parent(description) \ storage
```

## 8. `expression_draft`: known failure, 16 problems, the same on base

Runs: `opus-share/expression_draft.log` (chain run, 1807 s, exit 3, `problems: 16`) and `opus-share/expression_draft-base.log` (base 9cf30a89a). The problem entries are identical line for line. The logs differ only in the counts: first pass, methods grouped 2715 (chain) against 2700 (base), actuals matched 42455 against 42111, nodes 426953 against 423573, nodes of a known TYPE 278869 against 276976; the second pass is the same pattern. Both runs are TinyCC on WSL with a 3600 s timeout (opus, 18 December).

The 16 entries are the 8 entries of the first pass printed twice: one `names_index.lm2` entry at case `E16`, printed by the log as `second \ registry := >> second`. The log comes from the chain run of 17 December on `e59314cc1` (15:05, a chain commit that is not an ancestor of main). At that commit `names_index.lm2` line 106 is `mark\registry := second`. Commit `858055f10` (17 December 19:28, on main) replaced that line with `mark\registry := table` at line 109. So the E16 entry shows the old line that the fix replaced, which is the same old line that section 12 cites at line 106. The next `expression_draft` run on current main does not print it (opus, 18 December). Confirmed by the run on current main, `expression_draft-3bca08447.log` (opus, 18 December, 01:01): exit 3, 1935.7 s, peak 888 MB, `problems: 14`, and no `names_index` entry. Its 14 entries are the seven B1 sites of section 7, each printed twice, the same as `binding_draft.log`. Method and node counts: `methods grouped: 2741`, `actuals matched with an input: 43029`, `nodes: 433209`, `nodes of a known TYPE: 282913`., and the seven B1 `storage` steps of section 7. First pass, verbatim:

```
lmx-dev/kernel-3/tests/names_index.lm2
cases
E16
second
\
registry
:=
>> second
other :@KernelRootMark OperatorRegistry \ arena_root_to_ref_mark \ make(arena second)
if:
held :@KernelRootMark OperatorRegistry \ arena_root_to_ref_mark \ find(arena first)
total :size_t 3000U
spellings :@@ (cast((@@) Memory \ count_size \ allocate(total sizeof(@))))
addresses :@@ (cast((@@) Memory \ count_size \ allocate(total sizeof(@))))
if: spellings = 0 || addresses = 0 (return(10))
# 1. the spellings, each made once: the same text interned again is the same recor

lmx-dev/kernel-3/kernel/message.lm2
is_thread
B1
storage
(@KernelRootFields)
parent:
\
>> storage
(@KernelRootFields)
parent(description) \ storage

lmx-dev/kernel-3/tests/physical.lm2
system
B1
storage
\
characters:
\
>> storage
(@KernelTypeFields)
Types \ arena_to_ref_lmx \ characters(arena) \ storage

lmx-dev/kernel-3/tests/parser_output.lm2
are
B1
storage
\
type_of:
\
>> storage
(@KernelTypeFields)
Records \ value \ type_of(value) \ storage

lmx-dev/kernel-3/tests/parser_output.lm2
is
B1
storage
\
type_of:
\
>> storage
(@KernelTypeFields)
Records \ value \ type_of(value) \ storage

lmx-dev/kernel-3/tests/parser_output.lm2
is
B1
storage
\
type_of:
\
>> storage
(@KernelTypeFields)
Records \ value \ type_of(value) \ storage

lmx-dev/kernel-3/kernel/literal.lm2
wide_characters
B1
storage
\
characters:
\
>> storage
(@KernelTypeFields)
Types \ arena_to_ref_lmx \ characters(arena) \ storage

lmx-dev/kernel-3/kernel/deliver.lm2
thread
B1
storage
(@KernelRootFields)
parent:
\
>> storage
(@KernelRootFields)
parent(description) \ storage
```

## 9. `ownership`: answered by the documents on 18 December (carry the address); the fix is Haiku's

Question 1 (the author's question file, `LMX_blog/q/interior-address-merge-20261217.md`): "Что делает слияние с адресом внутри хранилища массива" — the pointer leads to an element of an array's storage (`ownership.lm2`, lines 312–314). The options: move it, keep the original address, or refuse. Question 2: "Какой контракт у функции `copy` в ядре" — is `GraphTransfer\source_destination_graph_eternal_roots\copy` a merge or a copy. The file's last line: "Ответ на вопрос 1 (перенос, сохранение исходного адреса или отказ) и на вопрос 2 (слияние или копирование и как назвать функцию)."

Reading (`RULES-3-5-CHAIN.md`, item 1): "the combined check gave 106 on base; the split of e8cf8cd20 names the first condition, copied = 0, as 1301 at tests/ownership.lm2:329." And: "GraphTransfer\source_destination_graph_eternal_roots\copy (graph_transfer.lm2:424-448) returns 0 when GraphTransfer\env\pointers is nonzero (lines 442-443)." The `README.md` of `LMX_blog/q/current` lists only this question as open for merge.

## 10. `memory` (code 16): waits for the author's decision on the derivation

Commit `1777885eb` has the subject: "H tests: memory 16 compares the text of the re-interned name (DERIVATION, unpublished until the author decides)". The failure (`memory.lm2:367-368`, `RULES-3-5-CHAIN.md` item 4): "After the checkpoint revert, either Names\arena_bytes_count\intern(arena "after checkpoint" 16U) gives a different pointer (names.lm2), or Ownership\arena\valid_chain(arena) returns 0 ... Reading does not decide which; a probe does." The question text is not in `LMX_blog/q/current` (its README lists only the merge question); the decision sits with the author as the commit subject states.

## 11. `graph_tables` (code 22): test or kernel decision

Quote (`RULES-3-5-CHAIN.md` item 3): "The test's expectation and the kernel's design disagree: either the slots must share one absent record (a kernel change) or the test is wrong. Not a chain effect: graph.lm2 and records.lm2 are unchanged."

## 12. `names_index`: translation refusal

Quote (`RULES-3-5-CHAIN.md` item 5): "The test assigns a type other than the one the layout declares: either the test or the field's type must change." The translator's message: "cannot supply @KernelLmx to @RegistryTable" (`names_index.lm2:106:27`, as cited in item 5 of the 17 December list). The line 106 that item 5 cites is the old `mark\registry := second`; commit `858055f10` (17 December 19:28, on main) replaced it with `mark\registry := table` at line 109. The refusal is recorded as the 17 December reading.

The 17 December reading list (`RULES-3-5-CHAIN.md`) ends: "Items 2 to 5 are readings; none needs a change now."

The native of tests/lower_run.lm2 (kernel-3): exit 5 or 0 for the same binary and output; not deterministic (helper, 19 December). The first run exits 5, reruns exit 0 with identical output; the return-5 path is the canonical `Message\chunk_size\open(4096U)` failing at the start of `LowerRunCheck\run`; the ulimit is not the cause (rc 0 under both a 1 GiB limit and none on rerun).
