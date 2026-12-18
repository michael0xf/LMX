# Where the declared values `int{ n -5 }` and `int{ n ( 5 ) }` are left unfolded (haiku, 17 Dec 2026)

Question (opus, 17 Dec): the builder must hold READY values for `int{ n -5 }` (record 1 of `parser_output`) and `int{ n ( 5 ) }` (declarations sample 0). Basis: `html/LMX_semantics.en.md:181-201`, the table of the builder: `x :int (2 + 2)` gives "a directly named leaf `x` with record `{int 4}`"; line 197: "When a direct initializer has a known destination type, the builder reads the original spelling under the admission rules and creates the destination's value record."

Status: reading only. Nothing is changed or run. The observed kinds come from the probe `dev/k3-message/haiku/probe_parser_output_value_kind.lm2` (acb00400a), which has not been run yet: it needs a WSL window (TinyCC is on WSL; this checkout has no TinyCC on Windows).

## 1. Facts from the code

1. The reader folds at the close of every list: `reader.lm2:365` `Fold\list_to_int\run(ops)`, before the roots are parted (`reader.lm2:369`).
2. A root that is an operation with one or two operands is folded, whatever its operand flag: `fold.lm2:58-59`, `fold.lm2:92-98`. The unary branch exists: `fold.lm2:123` `if: length(holder) = 1U`, open operand `fold.lm2:124-125` (`exact`). So the unary minus over a number IS folded, to an open record named by its canonical spelling (`fold.lm2:20`; commit `4ed5bf77e` S76a: a number without a suffix binds to no TYPE). The hypothesis that the open-number fold folds only binary operations does not match this code.
3. A group is folded only as an operand: `fold.lm2:68` `if: operand = 0 || length(holder) != 1U` returns 0 for a root. `fold.lm2:24`: "a group at a root, or an actual, stays". The root list operands are passed with `operand = 0` (`fold.lm2:44`), so `( 5 )` as the value of a record field stays as a group after the reader.
4. The builder settles a single declaration `name :T value` into its record only when the TYPE admits the value: `builder.lm2:98-121` (settle), `builder.lm2:757-821` (`settled`), with `arena_slots_count_type\value` at `builder.lm2:780`. Otherwise the pair stays a Structure named by the declared name, holding the head and the tail (`builder.lm2:791-811`).
5. `arena_slots_count_type\value` (`builder.lm2:519-571`) knows two value forms:
   - a minus node that the reader built as an operation: `builder.lm2:551-558` ("the minus that the one-pass reader builds as an operation (`-5`) holds its literal: the literal, negated"), using `Admission\arena_value_name_to_ref_byte\negated` (`admission.lm2:490-506`, which accepts only a Structure named `-`);
   - a literal spelling: `builder.lm2:559-567`.
   Any other value goes to `literal_value` (`builder.lm2:568`, `834-858`), which sees through a one-element group (`builder.lm2:845-856`), and then to `arena_type_literal_negate\record` (`admission.lm2:17-32`).
6. An unnamed group is not an Array: `Admission\arena_value_name\square` (`admission.lm2:485-488`) returns 0 for a value without a name, so the group does not take the Array path at `builder.lm2:535-541`.

## 2. What the code predicts, and what is not explained by reading

- `-5` (record 1). Hypothesis H1: the reader's fold (fact 2) replaces the minus node by an OPEN record named `-5` before the builder runs. The builder's path for the minus node (fact 5, `negated`) then no longer matches, because the value is no Structure named `-`. The open record reaches `literal_value` and `arena_type_literal_negate\record`, and whether that admits `int` depends on `Types\arena_type_record_negate\admitted`, which this note has not read. Expected probe output under H1: `records 1 value is int 0`, `is structure 0`, and a decimal (open) type. If the value is `is int 1`, H1 is wrong and the refusal is elsewhere.
- `( 5 )` (declarations sample 0). By reading, the builder should see through the group (fact 5, `literal_value`; fact 6 excludes the Array path), giving `{int 5}`. The observed failure is therefore not explained by the code read so far. Expected probe output if the pair stays a tree: `declarations 0 structure length 2` (the head and the group, `builder.lm2:791-811`). If it is `is int 1`, the failure is in the comparison of the test, not in the builder.
- The author's builder sentence (`html:185`, `:197`) is the rule. Fact 3 keeps the group at the reader by design, and fact 5 handles it in the builder. So the rule is not violated by the reader; the open question is only whether the builder completes the destination record for a folded open value (H1).

## 3. Probe and next step

- Probe `dev/k3-message/haiku/probe_parser_output_value_kind.lm2` (acb00400a): prints, before the checks, the kind (int, structure, length) and the stored int of record 1 (`d 1U`) and of the first declaration sample (`slot_text\first(record_samples[0])`).
- Needs one WSL window (TinyCC). Run it after the shadow of S112 ends (~23:25), in a tree where it replaces `lmx-dev/kernel-3/tests/parser_output.lm2` only for the run.
- Decision for opus: if H1 holds, the fix belongs to the builder's destination path (create `{int -5}` from the folded open record named `-5`), not to the fold; if the group shows as a tree, the fix is the builder path of fact 5.

## 4. Probe results, window opus value-kind (23:27, opus-share parser_output-3.log, parser_set-3.log)

- records 1 (`int{ n -5 }`): the value of `n` is a Structure of two fields, NOT an int (`is int 0`, `is structure 1`, `structure length 2`). The declaration was not settled into its record: `builder.lm2:791-811` (the tree named by the declared name, head and tail).
- declarations 0 (`int{ n ( 5 ) }`): the same, `is structure 1`, `structure length 2`.
- So H1 as written in section 2 (the open record is refused) is NOT what happens at this level: the value stays a tree for both cases; the failing call is inside `arena_slots_count_type\value` (builder.lm2:519-571).
- parser_set resumed trees: 17 of 17 `tree result 1`. The seven resume records fail only at the place check, whose expected offset, line and phase are historical (the failure count falls from 18 to 11, exactly the non-resume list). The resumed reading equals the full reading in these records.

## 5. The group defect, by reading (confident)

`literal_value` (builder.lm2:834-858) loops while `written_name = 0 || number(written) != 0`. For `( 5 )` it unwraps the group (builder.lm2:845-856) to its literal `5`, whose name is non-zero. The next check then asks `Admission\arena_value\number` (admission.lm2:405-411, `spelled` at 416-421): a literal spelling has no numeric TYPE, so `number` is 0 and the loop exits with `return: 0` (builder.lm2:858). `arena_slots_count_type\value` then returns 0 (builder.lm2:568-569) and the declaration stays a tree. The direct literal path (builder.lm2:559-563) converts the digits; the group path never reaches it. Expected defect: the unwrapped literal spelling is not converted.

## 6. The open record, by reading (open)

`literal_value` returns the open record of `-5` (its name is non-zero and `number` is 1 for the decimal family, admission.lm2:409-410). `arena_type_literal_negate\record` (admission.lm2:17-32) then calls `arena_type_record_negate\admitted` (types.lm2:1075-1099). Reading says it returns `{int -5}`: `numeric` of a decimal record is its carrier (types.lm2:965-966), `integer` reads sign and magnitude (types.lm2:1002-1015). The observed tree shows that some step returns 0. Candidates: `numeric` (types.lm2:960-969) if the carrier of the open record is not `int`; `integer` (types.lm2:1002-1015) if the bytes are not two's complement; `admitted` line 1085 if its source is 0. The step probe decides (below).

## 7. Step probe (print only)

`dev/k3-message/haiku/probe_parser_output_steps.lm2` (committed with this note): prints, for the open tail of record 1 and the group tail of sample 0, each call of the chain: `number`, `literal_value`, `admitted`, `numeric is int`, `integer` (return, negative, magnitude); for the group, `literal_value` (expected 0 by section 5) and whether its inner literal is a literal spelling and a number. It needs one WSL window, copied over `lmx-dev/kernel-3/tests/parser_output.lm2` in an uncommitted tree.
