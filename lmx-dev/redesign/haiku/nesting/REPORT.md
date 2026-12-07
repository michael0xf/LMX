# Nesting recount (H18) on the catalogue after the H19 fix

Status: the H19 catalogue fix is pushed (`75fb10250`). Its checks pass on the catalogue built at `8c500176` (producer `fdc20c7f…`, 53 files, all fresh). The H18 recount is done on that tree. The kernel draft is not edited and nothing is applied; applying waits for the lead's word after П4.

## The catalogue checks

- Path calls in the 53 files, all `os:` branches (independent token count): 3663. Recorded: 3658 as `transition` and 5 as `indirect`. Gap: 0 (zero `atom-method`, zero unrecorded). No call reference matches no token call.
- `transition` references: 3678. The extra 20 are calls in common code that resolve to a different declaration in each OS target (for example `Platform\uint64_t\read`: one declaration in the `win` branch, one in the default branch). Each target has its own row with its own target.
- `indirect` (5): `Calls\Body` (body), `Calls\Host` (entry), `Manager\Round` (api\round), `RunningWork\Call` (entry), `ThreadMail\ReceiveAdmit` (admit). Their `decl` is the signature declaration; no group is targeted.
- `value` (38): the `@` formations. `formed` (55): methods whose reference is formed (the H16 set); the row sits on the method's declaration node.
- `door` (63): `c.*` doors, the remaining `sys\c` forms, `length` and the bare operators. `sizeof`, `sys\alignof` and `sys\offsetof` are operator nodes since П4 step 5, so they carry no call.

## The rule applied

A group name is nested under the one sibling group that makes all its external transition calls, when no formed method lies below it, when no external call comes from the parent level or from another scope, and when the new name is free. The unit is the group name: a name declared in two OS branches is one unit (8 names); all of its declarations agree. The new written paths are relative to the caller sibling. Top-level modules have no sibling group and are listed separately.

## Numbers

Group names: 481 (489 declarations). Each status is counted once per name.

## Notes

1. The design note says 78 candidates, counted on an earlier tree and catalogue. On this catalogue the rule gives 59. I did not reproduce 78: the earlier catalogue is gone. The likely causes are the bare calls that the old catalogue recorded as atoms and the old formation set. This is not verified.
2. One pass: 13 candidates have another candidate as their caller. Relative written paths stay valid when the caller moves with its subtree; the new full names are those of the single pass.
3. Written paths with a full group prefix must be rewritten. Inside candidates: 2 internal calls (`Collection\state`, `Reparent\context`). Outside: the non-call references counted in the table.
4. The new relative paths assume that a name resolves outward from the nested scope, as the draft already relies on. I did not check this against the translator here.
5. Files touched: the files of the moved calls, the candidate's declaration file, and the files of its internal absolute calls. A nested declaration moves into its caller's block, so a candidate declared in another file than its caller touches both files.

Files in `lmx-dev/redesign/haiku/nesting/`:
- `groups.tsv`: each group name with status, declarations, caller, external calls, internal absolute calls, and files touched.
- `calls-moved.tsv`: each call to rewrite (file, line, column, group, caller, written now, written after).
- `check_calls.py`: the H19 gate checks (reads the catalogue read-only).
- `nest_report.py`: the recount.
- `count_calls.py`: the token call counter (bootstrap lexer, adjacent `(` only).
- `calls-gap.tsv`: the gap list after H19 (empty).

## The tables
## Counts by status (group names)

| status | names |
| --- | ---: |
| stay: caller outside sibling groups | 221 |
| nowhere | 101 |
| stay: several sibling callers | 59 |
| candidate | 59 |
| stay: formed | 32 |
| module (decision) | 9 |

Group names: 481. Calls to rewrite (deduplicated by position and written name): 223.

## Candidates: one calling sibling group (nest under it)

| group (now) | nested under (new full name) | caller sibling | calls | new path of each call (from the caller) | non-call references to rewrite | files touched |
| --- | --- | --- | ---: | --- | ---: | --- |
| `Arena\head_address_count` | `Arena\arena_address_count\head_address_count` | `Arena\arena_address_count` | 2 | `head_address_count\holds` ×2 | 0 | arena.lm2 |
| `Clock\uint64_t` | `Clock\start\uint64_t` | `Clock\start` | 1 | `uint64_t\now` | 0 | clock.lm2 |
| `Collection\scratch_arena` | `Collection\arena_thread\scratch_arena` | `Collection\arena_thread` | 1 | `scratch_arena\create` | 0 | collection.lm2 |
| `Collection\state` | `Collection\arena_thread\state` | `Collection\arena_thread` | 1 | `state\finish` | 0 | collection.lm2 |
| `Collection\state_box` | `Collection\state_thread\state_box` | `Collection\state_thread` | 1 | `state_box\mark` | 0 | collection.lm2 |
| `Collection\state_head` | `Collection\state\state_head` | `Collection\state` | 5 | `state_head\associations` ×4; `state_head\reserves` | 0 | collection.lm2 |
| `Collection\state_head_to_int` | `Collection\state\state_head_to_int` | `Collection\state` | 5 | `state_head_to_int\associations` ×3; `state_head_to_int\declarations`; `state_head_to_int\reserves` | 0 | collection.lm2 |
| `Collection\state_item_family` | `Collection\state_value_ref_byte_to_int\state_item_family` | `Collection\state_value_ref_byte_to_int` | 1 | `state_item_family\scan` | 0 | collection.lm2 |
| `Collection\state_thread` | `Collection\arena_thread\state_thread` | `Collection\arena_thread` | 1 | `state_thread\mark` | 0 | collection.lm2 |
| `ExecutorMail\arena_item` | `ExecutorMail\arena_model_graph_sender\arena_item` | `ExecutorMail\arena_model_graph_sender` | 4 | `arena_item\valid` ×4 | 0 | executor_mail.lm2 |
| `ExecutorMail\arena_item_count` | `ExecutorMail\arena_model_graph_sender\arena_item_count` | `ExecutorMail\arena_model_graph_sender` | 3 | `arena_item_count\structure` ×3 | 0 | executor_mail.lm2 |
| `ExecutorMail\arena_model_graph_sender` | `ExecutorMail\item_out_err_code\arena_model_graph_sender` | `ExecutorMail\item_out_err_code` | 1 | `arena_model_graph_sender\exit` | 0 | executor_mail.lm2 |
| `ExecutorMail\arena_sender_argc_argv_environment` | `ExecutorMail\item_argc_argv\arena_sender_argc_argv_environment` | `ExecutorMail\item_argc_argv` | 1 | `arena_sender_argc_argv_environment\create` | 0 | executor_mail.lm2 |
| `ExecutorMail\payload_out_err` | `ExecutorMail\item_out_err_code\payload_out_err` | `ExecutorMail\item_out_err_code` | 1 | `payload_out_err\write` | 0 | executor_mail.lm2 |
| `Executor\canonical_parent_arena_arena` | `Executor\chunk_size_turn_limit_close_limit\canonical_parent_arena_arena` | `Executor\chunk_size_turn_limit_close_limit` | 9 | `canonical_parent_arena_arena\allocation` ×9 | 0 | executor.lm2 |
| `Executor\item_deadline` | `Executor\item_to_int\item_deadline` | `Executor\item_to_int` | 1 | `item_deadline\finish` | 0 | executor.lm2 |
| `GraphTransfer\context_copied_body` | `GraphTransfer\context_value\context_copied_body` | `GraphTransfer\context_value` | 1 | `context_copied_body\carry` | 0 | graph_transfer.lm2 |
| `GraphTransfer\context_source_destination` | `GraphTransfer\context\context_source_destination` | `GraphTransfer\context` | 2 | `context_source_destination\repair` ×2 | 0 | graph_transfer.lm2 |
| `GraphTransfer\context_source_value_description_bytes` | `GraphTransfer\context_value\context_source_value_description_bytes` | `GraphTransfer\context_value` | 6 | `context_source_value_description_bytes\append` ×6 | 0 | graph_transfer.lm2 |
| `GraphTransfer\context_target` | `GraphTransfer\context_value\context_target` | `GraphTransfer\context_value` | 2 | `context_target\copy` ×2 | 0 | graph_transfer.lm2 |
| `GraphTransfer\scratch_view_eternal_roots` | `GraphTransfer\scratch_source_destination_eternal_roots\scratch_view_eternal_roots` | `GraphTransfer\scratch_source_destination_eternal_roots` | 1 | `scratch_view_eternal_roots\expand` | 0 | graph_transfer.lm2 |
| `MailCheck\canonical_marker_result_arena` | `MailCheck\canonical_arena_thread_box\canonical_marker_result_arena` | `MailCheck\canonical_arena_thread_box` | 10 | `canonical_marker_result_arena\create` ×10 | 0 | mail.lm2 |
| `Manager\item_owner` | `Manager\item_schedule\item_owner` | `Manager\item_schedule` | 1 | `item_owner\bind` | 0 | manager.lm2 |
| `MemoryCheck\arena` | `MemoryCheck\canonical_arena_scratch_graph\arena` | `MemoryCheck\canonical_arena_scratch_graph` | 10 | `arena\count` ×4; `arena\fill` ×6 | 0 | memory.lm2 |
| `MemoryCheck\arena_holder_parent_name_count` | `MemoryCheck\canonical_arena_scratch_graph\arena_holder_parent_name_count` | `MemoryCheck\canonical_arena_scratch_graph` | 10 | `arena_holder_parent_name_count\make` ×10 | 0 | memory.lm2 |
| `Orphan\owner_child` | `Orphan\owner_now\owner_child` | `Orphan\owner_now` | 1 | `owner_child\reclaim` | 0 | orphan.lm2 |
| `OwnershipCheck\arena_number` | `OwnershipCheck\canonical_to_int\arena_number` | `OwnershipCheck\canonical_to_int` | 6 | `arena_number\create` ×6 | 0 | ownership.lm2 |
| `OwnershipCheck\arena_to_int` | `OwnershipCheck\canonical_to_int\arena_to_int` | `OwnershipCheck\canonical_to_int` | 26 | `arena_to_int\thread` ×26 | 0 | ownership.lm2 |
| `OwnershipCheck\canonical_count` | `OwnershipCheck\canonical_to_int\canonical_count` | `OwnershipCheck\canonical_to_int` | 26 | `canonical_count\create` ×26 | 0 | ownership.lm2 |
| `OwnershipCheck\canonical_to_ref_KernelArena` | `OwnershipCheck\canonical_to_int\canonical_to_ref_KernelArena` | `OwnershipCheck\canonical_to_int` | 4 | `canonical_to_ref_KernelArena\plain` ×4 | 0 | ownership.lm2 |
| `Ownership\destination_source` | `Ownership\destination_source_to_int\destination_source` | `Ownership\destination_source_to_int` | 6 | `destination_source\append_absents`; `destination_source\append_chains` ×4; `destination_source\append_reserves` | 0 | ownership.lm2 |
| `Platform\int` | `Platform\ms\int` | `Platform\ms` | 2 | `int\yield` ×2 | 0 | platform.lm2 |
| `Post\source_arena_source_destination_arena_destination_index` | `Post\source_arena_cursor_destination_arena_destination\source_arena_source_destination_arena_destination_index` | `Post\source_arena_cursor_destination_arena_destination` | 1 | `source_arena_source_destination_arena_destination_index\send` | 0 | post.lm2 |
| `Post\source_destination` | `Post\source_arena_source_destination_arena_destination_index\source_destination` | `Post\source_arena_source_destination_arena_destination_index` | 5 | `source_destination\enter`; `source_destination\leave` ×4 | 0 | post.lm2 |
| `ProcessDeadline\int` | `ProcessDeadline\payload\int` | `ProcessDeadline\payload` | 1 | `int\expire` | 0 | process_deadline.lm2 |
| `Reparent\context` | `Reparent\home_moved_view_proposed_external_prepare\context` | `Reparent\home_moved_view_proposed_external_prepare` | 2 | `context\perform`; `context\subjects` | 0 | reparent.lm2 |
| `Reparent\context_arena_transfer` | `Reparent\context\context_arena_transfer` | `Reparent\context` | 1 | `context_arena_transfer\publish` | 0 | reparent.lm2 |
| `Reparent\context_item_value` | `Reparent\context_subject_todo_value_place\context_item_value` | `Reparent\context_subject_todo_value_place` | 1 | `context_item_value\find` | 0 | reparent.lm2 |
| `Reparent\context_owner_branch` | `Reparent\context_subject_todo_value_place\context_owner_branch` | `Reparent\context_subject_todo_value_place` | 1 | `context_owner_branch\append` | 0 | reparent.lm2 |
| `Reparent\context_owner_place_before` | `Reparent\context_subject_todo_value_place\context_owner_place_before` | `Reparent\context_subject_todo_value_place` | 1 | `context_owner_place_before\append` | 0 | reparent.lm2 |
| `Reparent\context_subject` | `Reparent\context\context_subject` | `Reparent\context` | 1 | `context_subject\scan` | 0 | reparent.lm2 |
| `Reparent\context_subject_todo_value_place` | `Reparent\context_subject\context_subject_todo_value_place` | `Reparent\context_subject` | 4 | `context_subject_todo_value_place\follow` ×4 | 0 | reparent.lm2 |
| `Reparent\items_value` | `Reparent\arena_items_value\items_value` | `Reparent\arena_items_value` | 1 | `items_value\contains` | 0 | reparent.lm2 |
| `Reparent\owner_subject_moved_proposed` | `Reparent\context_subject_todo_value_place\owner_subject_moved_proposed` | `Reparent\context_subject_todo_value_place` | 1 | `owner_subject_moved_proposed\contains` | 0 | reparent.lm2 |
| `Reparent\scratch_moved_proposed_home_view_external` | `Reparent\home_moved_view_proposed_external_prepare\scratch_moved_proposed_home_view_external` | `Reparent\home_moved_view_proposed_external_prepare` | 1 | `scratch_moved_proposed_home_view_external\create` | 0 | reparent.lm2 |
| `Retention\arena_records` | `Retention\arena_branch\arena_records` | `Retention\arena_branch` | 1 | `arena_records\memory` | 0 | retention.lm2 |
| `Retention\arena_subject` | `Retention\arena_record_passed\arena_subject` | `Retention\arena_record_passed` | 1 | `arena_subject\of` | 0 | retention.lm2 |
| `Retention\arena_to_ref_KernelArena` | `Retention\arena_branch\arena_to_ref_KernelArena` | `Retention\arena_branch` | 1 | `arena_to_ref_KernelArena\open` | 0 | retention.lm2 |
| `Retention\scratch_owner_records_pointers_target` | `Retention\scratch_owner_branch\scratch_owner_records_pointers_target` | `Retention\scratch_owner_branch` | 2 | `scratch_owner_records_pointers_target\admit` ×2 | 0 | retention.lm2 |
| `Service\left_right` | `Service\service_address_to_size_t\left_right` | `Service\service_address_to_size_t` | 1 | `left_right\order` | 0 | service.lm2 |
| `Service\letter_arena` | `Service\service_address_letter_letter_arena\letter_arena` | `Service\service_address_letter_letter_arena` | 3 | `letter_arena\release` ×3 | 0 | service.lm2 |
| `ThreadCheck\arena_item` | `ThreadCheck\canonical\arena_item` | `ThreadCheck\canonical` | 16 | `arena_item\close` ×16 | 0 | thread.lm2 |
| `ThreadCheck\canonical_limit_output` | `ThreadCheck\canonical\canonical_limit_output` | `ThreadCheck\canonical` | 18 | `canonical_limit_output\create` ×18 | 0 | thread.lm2 |
| `Thread\arena_item` | `Thread\arena_graph_limit_view\arena_item` | `Thread\arena_graph_limit_view` | 2 | `arena_item\children_open`; `arena_item\scheduler_open` | 0 | thread.lm2 |
| `Thread\item_deadline` | `Thread\item_now_deadline\item_deadline` | `Thread\item_now_deadline` | 1 | `item_deadline\publish` | 0 | thread.lm2 |
| `Turn\item` | `Turn\item_now_body_status\item` | `Turn\item_now_body_status` | 1 | `item\successful` | 0 | turn.lm2 |
| `Types\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type` | `Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type` | `Types\arena_to_int` | 1 | `arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type\build` | 0 | types.lm2 |
| `Types\arena_source_parent` | `Types\arena_family_bytes_alignment_target_shape_requirements\arena_source_parent` | `Types\arena_family_bytes_alignment_target_shape_requirements` | 1 | `arena_source_parent\preserve` | 0 | types.lm2 |
| `Types\left_right` | `Types\arena_family_bytes_alignment_target_shape_requirements\left_right` | `Types\arena_family_bytes_alignment_target_shape_requirements` | 1 | `left_right\equal` | 0 | types.lm2 |

## Module-level groups (no parent: the sibling is another module; decision for the lead)

- `ArrayCheck`: only caller `DraftAcceptance` (1 calls)
- `DraftChecks`: only caller `DraftAcceptance` (1 calls)
- `ExecutorCheck`: only caller `DraftAcceptance` (1 calls)
- `ExecutorMail`: only caller `ExecutorMailCheck` (12 calls)
- `GraphTablesCheck`: only caller `DraftAcceptance` (1 calls)
- `MemoryCheck`: only caller `DraftAcceptance` (1 calls)
- `NamesCheck`: only caller `DraftAcceptance` (1 calls)
- `PhysicalCheck`: only caller `DraftAcceptance` (1 calls)
- `PlacesCheck`: only caller `DraftAcceptance` (1 calls)

## Stay: two or more sibling callers, calls from the parent level, or a formed method below

Stay names (count by reason): stay: caller outside sibling groups: 221, stay: several sibling callers: 59, stay: formed: 32

## Called from nowhere (no external transition; not nested by the rule)

101 names: `Calls\body_data`, `Calls\host_data`, `Calls\payload`, `Child\status`, `Clock\start`, `Deliver\API`, `Deliver\arena_lexical_result`, `Deliver\arena_postman_letter_destination_donor`, `Deliver\envelope_fields`, `Deliver\status`, `DraftAcceptance`, `ExecutorMailCheck\arena_lexical_result`, `Executor\item_entry`, `Executor\item_now`, `Executor\state`, `Executor\status`, `MailCheck\arena_payload_model_answer`, `Manager\API`, `Manager\status`, `Orphan\status`, `OwnershipCheck\arena_lexical_result`, `Ownership\status`, `Post\API`, `Post\arena_box_target_queue`, `Post\box_queue_to_ref_lmx`, `Post\lane`, `Post\status`, `ProcessDeadline\payload`, `Records\owner_index_to_ref_ref`, `Reparent\status`, `RunningCheck\arena_graph_result`, `RunningCheck\arena_lexical_result`, `RunningCheck\argument`, `RunningCheck\lexical`, `RunningLane\payload`, `RunningManager`, `RunningManager\API`, `RunningManager\item_schedule`, `RunningManager\item_ticks_now`, `RunningManager\item_to_int`, `RunningManager\item_to_ref_lmx`, `RunningManager\item_to_size_t`, `RunningWork\arguments`, `RunningWork\payload`, `Schedule\state`, `Service\service_index`, `Service\status`, `Settle\status`, `ThreadCheck\arena_lexical_result`, `ThreadCheck\bindings`, `ThreadCheck\lexical`, `ThreadMail\API`, `ThreadMail\admission`, `ThreadMail\decision`, `ThreadMail\payload`, `Thread\API`, `Thread\arena_item_graph_mail_schedule`, `Thread\int`, `Thread\state`, `Thread\status`, `layout`, `layout\CallInvocation`, `layout\CheckpointFields`, `layout\CollectionFields`, `layout\DeliverServiceFields`, `layout\ExecutorEnvelopeFields`, `layout\ExecutorEnvironmentFields`, `layout\ExecutorExitFields`, `layout\ExecutorFields`, `layout\ExecutorSettingsFields`, `layout\KernelAbsentFields`, `layout\KernelArena`, `layout\KernelAssociationFields`, `layout\KernelChunk`, `layout\KernelLinkFields`, `layout\KernelReserveFields`, `layout\KernelRootFields`, `layout\KernelTypeFields`, `layout\ManagerFields`, `layout\MessageFields`, `layout\NativeEntryFields`, `layout\OrphanFields`, `layout\PostCursorFields`, `layout\PostFields`, `layout\PostInboxSlotFields`, `layout\PostLinkFields`, `layout\ProcessDeadlineFields`, `layout\ReparentBranchFields`, `layout\ReparentEdgeFields`, `layout\ReparentFields`, `layout\ReservationFields`, `layout\RetentionVisitFields`, `layout\RunningWorkFields`, `layout\ScheduleFields`, `layout\ServiceEntryFields`, `layout\ServiceFields`, `layout\ThreadFields`, `layout\TransferFields`, `layout\TransferPairFields`, `layout\lmx`, `tls`

