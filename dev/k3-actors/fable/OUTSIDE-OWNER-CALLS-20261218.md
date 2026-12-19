# Calls from outside the owner into a nested group: does the nested method name a free outer name? (fable_pc, 19 December 2026)

Ordered by Opus, for Sonnet's `flat_owner` blocks. A textual count of mine over `lmx-dev/kernel-3/kernel` and
`tests` at `main`; I read by eye the places it flagged. Nothing was run.

## The answer

**No method of a nested group that is called from outside its owner names a free outer PLACE, anywhere in the
kernel.** So no `flat_owner` call has a place to carry, and none needs the caller's side to make a fresh one.

The rule that would apply if one did: "In the absence of an active owner the usual value source rules apply"
(`html/LMX_semantics.en.md:3451`); "Where no active owner supplies the place, the activation retains its own value or
computed description from the ordinary source. A bare assignment changes that working place." (17.3.4). The
caller's side makes a fresh place from the declaration's source: its initial value, or the uninitialized state
(the lead, 18 December).

**One place IS read by a path from outside any call of its owner:** `RecordWords\spellings`, the constant text
`"parent length type"` (`record_words.lm2:15`), read at `binding.lm2:208`. It is a read of an explicit graph path, as
the four codes of `RecordWords\RecordCode` were; its value is a literal, so the path can be replaced by the literal
as theirs was. It stands in the old Binding, which leaves before generation 1. No other path names a place of the
eleven owners below.

## The numbers

- Nested groups called from outside their top group: 758, of which 556 from kernel code; kernel call
  sites: 6881. This is nearly every call of the kernel, because a kernel method is written
  `Module\group\method`, and for most modules the top group holds no place at all.
- Top groups that hold a PLACE of their own (a field with a TYPE, not a signature): eleven, all listed below.
- Top groups that hold only signatures `Name :: @(Group\data)`: ten (`ActualAttempt`, `Callback`, `Calls`, `Deliver`,
  `Manager`, `Post`, `ProcessDeadline`, `RunningWork`, `Thread`, `ThreadMail`: thirty signatures in ten files). A
  signature is a TYPE name, not a place.

## The eleven owners that hold places

| Owner | File | Nested groups called from outside (kernel sites) | Names an outer place |
| --- | --- | --- | --- |
| `L1CName` | `l1_cname.lm2` | none: only its own methods are called from outside, with its DATA as their inputs | — |
| `L1Callee` | `l1_callee.lm2` | none: only its own methods are called from outside, with its DATA as their inputs | — |
| `L1EmitDecl` | `l1_emit_decl.lm2` | `code_child` (2) | none |
| `L1EmitExpr` | `l1_emit_expr.lm2` | `rule` (0, tests 23) | none |
| `L1EmitFn` | `l1_emit_fn.lm2` | none: only its own methods are called from outside, with its DATA as their inputs | — |
| `L1EmitHeader` | `l1_emit_header.lm2` | none: only its own methods are called from outside, with its DATA as their inputs | — |
| `L1EmitStmt` | `l1_emit_stmt.lm2` | `rule` (0, tests 14) | none |
| `L1Path` | `l1_path.lm2` | none: only its own methods are called from outside, with its DATA as their inputs | — |
| `L1Receivers` | `l1_receivers.lm2` | `atomic_text` (1) | none |
| `L1Unit` | `l1_unit.lm2` | `arena_methods_work_to_int` (0, tests 7) | none |
| `RecordWords` | `record_words.lm2` | `RecordWord` (13) | none |

`L1Text` is not in the table: it holds no place at its top, so its 25 kernel call sites from outside (`words`,
`ctype`, `struct_tag`, `paths`) have no owner place to name. `RecordWords\spellings` is a constant text, and its
readers are the five blocks already moved.

## What the count flagged, and why none is a place

Every flagged name is a signature declared at the top of its module, used as a TYPE in a declaration or a cast.

| Owner | Nested group | The name | What it is | Kernel sites | Example |
| --- | --- | --- | --- | ---: | --- |
| `ActualAttempt` | `attempt_output` (`kernel/actual_attempt.lm2:87`) | `Produce`, `ReadPlace` | signature | 0 | `tests/actual_attempt.lm2:57` |
| `ActualAttempt` | `attempt_output_to_int` (`kernel/actual_attempt.lm2:171`) | `ReadPlace` | signature | 0 | `tests/actual_attempt.lm2:136` |
| `Callback` | `packet` (`kernel/callback.lm2:48`) | `Entry` | signature | 0 | `tests/callback.lm2:40` |
| `Calls` | `arena_graph_row_result` (`kernel/calls.lm2:35`) | `Body` | signature | 1 | `kernel/thread.lm2:844` |
| `ProcessDeadline` | `arena_deadline` (`kernel/process_deadline.lm2:6`) | `Entry` | signature | 1 | `kernel/executor.lm2:365` |
| `RunningWork` | `arena_entry_argument` (`kernel/running_work.lm2:124`) | `Bridge` | signature | 1 | `kernel/running_lane.lm2:43` |
| `Thread` | `arena_item` (`kernel/thread.lm2:661`) | `Enter` | signature | 0 | `tests/callback.lm2:175` |
| `Calls` | `arena_graph_result` (`kernel/calls.lm2:56`) | through its sibling: `arena_graph_row_result` names Body | signature | 0 | `tests/actual_attempt.lm2:168` |
| `RunningWork` | `arena_entry` (`kernel/running_work.lm2:246`) | through its sibling: `arena_entry_argument` names Bridge | signature | 0 | `tests/running.lm2:236` |
| `Thread` | `arena_graph_limit_view` (`kernel/thread.lm2:135`) | through its sibling: `arena_item` names Enter | signature | 1 | `kernel/child.lm2:24` |
| `Thread` | `item_entry_now` (`kernel/thread.lm2:692`) | through its sibling: `arena_item` names Enter | signature | 0 | `tests/mail.lm2:421` |
| `Thread` | `item_ticks_now` (`kernel/thread.lm2:746`) | through its sibling: `arena_item` names Enter | signature | 3 | `kernel/executor.lm2:192` |

## How it was counted, and what it does not see

1. A top group's places are its declarations at the first level. A nested group is a group of the first level
   that has methods of its own.
2. A call from outside is a path `Top\group\method` or `Top\group\subgroup\method` written outside the text of
   `Top`: in another file, or under another top group of the same file.
3. A method names a free outer name when a word of its body is a place of `Top` (or, for a subgroup, of its
   group) and neither its own group's DATA nor a declaration of the method declares that word.
4. One level of sibling calls is followed: a nested group that calls a sibling which names an outer place is
   flagged too.

Not seen: a chain of two or more sibling calls; a name reached through `import`; a call written with a computed
path. A word that is both a place of the owner and a local declared in ANOTHER method of the same block is
taken as shadowed, which can hide a use. For the eleven owners with places I therefore looked at the result by
eye: the only nested groups called from outside are those of the table, and none holds a use.
