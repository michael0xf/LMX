# Сверка Г: расположение каждого пункта 25 модулей черновика

Приложение к [PORTING.md](PORTING.md#reconciliation-gamma). Источник — построчная сверка Haiku [draft-25-modules-review-20261206.md](../redesign/haiku/draft-25-modules-review-20261206.md) (раздел 5.2, пункты A1–A11), перепроверенная по **текущему** черновику: адреса «нового дома» и номера строк взяты заново, а не из обзора, который сверял черновик до правок части Б. Берутся все строки обзора со статусом `changed` и `not carried`: **353**.

Расположения: `carried` — поведение есть, указан адрес; `changed` — поведение есть и отличается, указано правило или решение; `dropped` — не переносится, указано правило; `queued` — очередь, указан этап плана и причина либо класс решения, которого ждёт строка; `needed-now` — механизм нужен черновику сейчас и отсутствует.

Итог: carried 29, changed 170, dropped 112, queued 42, needed-now 0. **Ни одна строка не нужна черновику сейчас**: в замыкании ядра нет вызова отсутствующего механизма (проверено поиском каждого `Module\group\method` по `kernel/*.lm2` и `tests/*.lm2`).

| Часть | строк | carried | changed | dropped | queued |
| --- | ---: | ---: | ---: | ---: | ---: |
| A1 post, thread_mail; A11 deliver | 31 | 1 | 23 | 6 | 1 |
| A2 collection, execution_roots | 49 | 1 | 24 | 19 | 5 |
| A3 reparent; A7 ownership, child, checkpoint | 45 | 1 | 22 | 20 | 2 |
| A4 graph_transfer, retention | 114 | 3 | 47 | 42 | 22 |
| A5 executor, executor_mail; A6 service, manager, orphan | 58 | 10 | 16 | 20 | 12 |
| A8 running, schedule, turn; A9 thread_tls; A10 settle, process_deadline, clock | 56 | 13 | 38 | 5 | 0 |

## Решения по классам

Часть строк не имела нормы в списке причин: поведение изменило сам черновик. Opus ответил один раз на класс ([RECONCILIATION-RULINGS.md](../../design/plan-first-item/RECONCILIATION-RULINGS.md): R1, R2, R3, R5, R6, затем R7, R8 и решения по местам), исполнитель применил ответ к каждому месту с тестом. Расположение строки теперь итоговое: `carried` — возвращено прежнее поведение, `changed` — изменение держится названной нормой или решённым правилом, `dropped` — снято. Решения по каждому месту — [PORTING-RECONCILIATION-SITES.md](PORTING-RECONCILIATION-SITES.md).

| Класс | Решение | Строк |
| --- | --- | ---: |
| R1 | ядро не добавляет защитных проверок; остаётся проверка, нужная механизму (a), исходу протокола (b) или записанному договору (c) | 15 |
| R2 | 0 — сделано, не 0 — отказ; имя вида отказа — только там, где вызывающий различает виды | 13 |
| R3 | прежнее поведение возвращено; `changed` остаётся только с нормой или решённым правилом | 26 |
| R5 | строки сняты: у них нет вызывающих в черновике | 5 |
| R6 | отказ ничего не меняет и возвращает не 0; проверка, затем изменение (R7); проход по детям возобновляется с места отказа (R8) | 15 |

Ключи правил: `B1`–`B4` — [CONTRACTS-B](../../design/plan-first-item/CONTRACTS-B.md) (B4.9: ядро не добавляет защитных проверок, которых не требует язык); `NEVER n` — [CORE 0.2](../../docs/spec/CORE.md#never-in-kernel), n-й пункт списка; `REPLACED row n` — [инструкция, замены носителей](../../docs/spec/L2_L3_CODING_INSTRUCTION.md#carrier-replacements); `ONE-GRAPH` — CORE 0.1 строки 1–2; `Z7` — CORE §7; `stage-N` — «Этап N» [work_plan.md](../../work_plan.md).

## selfbuild/src/l2src/lmx_post.lm2 -> kernel/post.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_post_inbox_set_data | not carried | carried | Post\arena_box_to_int\open (post.lm2:78-79); the same store also in Post\box_to_int\grow (213) and Post\arena_box_to_int\close (104) |
| lmx_post_inbox_set_len | not carried | dropped | CORE §0.2 bullet 4 (native len word of the former array header, seed lmx_post.h.lm1:115); the length is the array's own, post.lm2:126 |
| lmx_post_inbox_set_cap | not carried | dropped | CORE §0.2 bullet 4 (native capacity word of the former array header, seed lmx_post.h.lm1:122); the capacity is the array length, post.lm2:126 |
| lmx_post_monitor_enter | changed | changed | B2 point 3: thread id from Platform\size_t\id (post.lm2:150, 170; platform.lm2:6-8 and 66-68); the extra checks at 150-155 are U1 |
| lmx_post_inbox_grow | changed | changed | Z7 (CORE §7 "Its ownership unit is an arena chunk"): the old ring is not freed, it stays in the private arena until close (Post\box_to_int\grow 182-216); the refusal at 188 is U1 |
| lmx_post_snapshot_inbox | changed | changed | REPLACED §0.7 "A value copied back at return, a dirty mark, a flush": out and count become the returned LMX array in the caller's arena (Post\arena_box_parent\inbox 441-468); the status loss is U2 |
| lmx_post_admits | changed | changed | CORE §0.2 bullet 3 (former lmx_domain_kind = lmx_range_classify, lmx_implements.lm2:41-42) and REPLACED "A type told by the address of a record or by its pool" (TypeRef via Message\item_to_int\is_message, post.lm2:224); Post\arena_target_to_int\check 217-226; the arena-0 refusal (222) is U1 |
| lmx_post_new_node | changed | changed | CORE §0.2 bullet 3 (typed pool of link nodes) and bullet 4 (LmxPool nodes, a reserve in the header, seed lmx_post.h.lm1:178); nodes are arena records, Post\arena_box_to_ref_lmx\take_nodes 271-289 (record at 281) |
| lmx_post_init | changed | changed | REPLACED "A header field for a native implementation or for a reserve" (malloc'd ring and pool) and "A row of the arena table found by the address of the Structure" (box record): Post\arena\create 33-56, Post\arena_box_to_int\open 61-80, Post\arena_parent_count\create 120-142; the status codes are U2, the open-box refusal (63) is U1 |
| lmx_post_accept | changed | changed | REPLACED "A function with its full parameter list": the lane functions become groups, Post\arena_box_target_queue\call 686-691 to Post\arena_box_target_donor\accept 233-266 and Post\arena_box_target\stage 295-317; the NULL-target status is U2, the staged overflow (301-302) is U1 |
| lmx_post_take_inbox | changed | changed | Z7 (CORE §7 "An inbox item carries its target and donor arena together ... refusal preserves the pair"): Post\arena_box_to_ref_lmx\take_receive attaches the donor (336) and keeps the pair on refusal (336-338); CORE §0.2 bullet 4 (former graph_metadata native field of the arena, freed at lmx_post.lm2:505-506; the kernel has no graph_metadata); atomic success flag B1 point 4 (354) |
| lmx_post_publish | changed | changed | R1: the draft's added overflow refusal of the outbox count is removed; publish adds the counts as the former did (PORTING-RECONCILIATION-SITES.md, G1). U1: the outbox count-overflow guard (Post\box_to_int\publish 391-392) is the only difference, and no listed rule names it |
| lmx_post_close | changed | changed | CORE §0.2 bullet 3 (the node chunk pool is released at close in the former, lmx_post.lm2:668; the draft releases no nodes, Post\arena_box_to_int\close 81-119); the ring is released with its private arena (101-102), Z7 "ownership unit is an arena chunk"; the preflight is U3, the NULL arena (83-84) is U1 |
| lmx_post_cursor_open | changed | changed | REPLACED "A row of the arena table found by the address of the Structure": the caller's cursor storage becomes a PostCursorFields record (Post\arena_box_to_ref_lmx\open 473-486); the failure as 0 instead of a status is U2 |
| lmx_post_cursor_next | changed | changed | REPLACED "A row of the arena table found by the address of the Structure" (the cursor is an arena record; Post\cursor_to_ref_lmx\next 490-512); the record-length guard (491) is U1 |
| lmx_post_cursor_take | changed | changed | Z7 (donor attach, refusal keeps the pair: Post\arena_cursor\take 536-538); CORE §0.2 bullet 4 (graph_metadata, release at 539); atomic flag B1 point 4 (566); the record guard (518) is U1 |
| lmx_post_cursor_close | changed | changed | REPLACED "A function with its full parameter list": the former sub becomes a method that returns a status (Post\cursor_to_int\close 571-579); the record guard (572-573) is U1 |
| predefs and includes | not carried | dropped | REPLACED "A header field for a native implementation or for a reserve": malloc, calloc and free are gone; post.lm2:1-2 includes only string.h and stdint.h |

## seed/base/src/l2src/lmx_post.h.lm1 -> kernel/post.lm2, kernel/layout.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| LMX_POST_NODE_CHUNK (32) | not carried | dropped | CORE §0.2 bullet 3 ("typed pools, chunks per type"; seed header line 21 names the typed pool); no pool exists in kernel/ |
| struct LmxPost | changed | changed | CORE §0.2 bullet 4: the LmxPool nodes reserve in the header (seed line 178) is gone; inbox_arena added (layout.lm2:155 PostFields; post.lm2:78) to hold the ring, Z7 "ownership unit is an arena chunk" |
| struct LmxPostInboxSlotArray / DynamicArray | not carried | dropped | CORE §0.2 bullet 4 ("an array embedded in the header", seed lines 114-122); the ring is a RuntimeRecords array referenced by fields\inbox (post.lm2:74, 126) |
| prototype comment: init/close need quiescence | not carried | changed | R6/R7: close holds the mailbox monitor like accept; `Post\arena_box_to_int\closable` checks every donor and the private arena, `shut` changes; a refused close changes nothing (`tests/mail.lm2` closing) (RECONCILIATION-RULINGS.md#r7). U4 |

## selfbuild/src/l2src/lmx_thread.lm2 (mail part) -> kernel/thread_mail.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| thread mail_api table, lmx_thread_mail_api | changed | changed | Z7 (CORE §7 "An inbox item carries its target and donor arena together"): the ThreadMail API accept gains the donor argument (thread_mail.lm2:8, 13-17) |
| lmx_thread_mail_accept | changed | changed | Z7: the donor is forwarded to Post\arena_box_target_donor\accept (thread_mail.lm2:25); the outbox foreign-donor refusal (27-28) is U1 |
| lmx_thread_mail_take | changed | changed | REPLACED "A function with its full parameter list": ThreadMail\item_queue_to_ref_lmx\take(item; queue) (35-47), the arena from Thread\item_to_ref_KernelArena\arena (39); the arena-0 checks (40-41) are U1 |
| lmx_walk_receive_if | changed | changed | REPLACED "A function with its full parameter list" (ThreadMail\arena_item_model_admit_result\select 92-131) and "A row of the arena table found by the address of the Structure" (cursor record, 102); CORE §0.2 bullet 3 (former lmx_range_classify classifies by address range; now the type family is read through TypeRef, 112-115); the argument checks (93-97) and the length guard (112) are U1 |
| call lmx_implements_admit_receiving_templates | changed | queued | stage-4: the admission body is call semantics (satisfies/implements, not yet built, work_plan.md lines 150-154); the draft holds only the injected ThreadMail\admission (thread_mail.lm2:79-84); tests/mail.lm2:209 passes its own MailCheck\arena_payload_model_answer\accept, so no draft path needs the body yet |

## dev/l2src_sandbox/lmx_deliver.lm1 and printer decl_deliver -> kernel/deliver.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_deliver_child_on_path | changed | changed | REPLACED "A function with its full parameter list": Deliver\postman_destination_to_ref_lmx\child (deliver.lm2:20-41); the membership test is Thread\parent_child\contains (thread.lm2:198) in place of lmx_thread_child_is; the cycle guard (29-30, 34-38) is U1 |
| lmx_deliver_step | changed | changed | REPLACED "A function with its full parameter list": Deliver\postman_destination_to_int\step (51-62), HERE/DOWN/UP order unchanged; the Thread type guard (56-57) is U1 |
| lmx_deliver_hop | changed | changed | Z7 (CORE §7, the donor travels with the letter): the donor DATA field (deliver.lm2:68) is passed to ThreadMail\arena_item_target_donor_queue\accept (78; thread_mail.lm2:12-30); the function is Deliver\arena_postman_letter_destination_donor\send (63-80) under REPLACED "A function with its full parameter list"; the arena equality and schedule-slot checks (76-77) are U1; no caller and no test, see the gap decision |
| decl_deliver | not carried | dropped | REPLACED "A declaration printed as text by the build tool": the C interface is the record DeliverServiceFields (layout.lm2:191) and the generic sys\c receiver; no draft module includes a deliver header and no LMX_DELIVER name exists in kernel/ or tests/ |

## selfbuild/src/l2src/lmx_gc.lm2 -> collection.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_gc_mark | changed | changed | NEVER: "Code links, reset generations and invalidation of native code after an edit" (the mark generation, lmx_arena.h.lm1:123); `Collection\state_thread\mark` 271-308 now returns 0 or 1 |
| lmx_gc_collect | changed | changed | B1 point 2 (the canonical arena holds the shared descriptors and names and is not swept: `Collection\arena_thread\collect` 13-17); the scratch arena and thread 0 at 18-22 are undecided item 3 |
| step: arena or t zero | changed | changed | Z7 (CORE §7: an argument Thread must be an executable Thread: `Collection\arena_thread\collect` 18-19 uses `Message\item_to_int\is_thread`); thread 0 accepted, see undecided item 3 |
| step: gen = generation_next, 0 returns 0 | not carried | dropped | NEVER: "Code links, reset generations and invalidation of native code after an edit" (no generation field in `KernelArena`, layout.lm2 66-74) |
| step: mark t\mail | changed | changed | Z7 (CORE §7: collection follows the Message/Thread state and mail targets; `Collection\state_thread\mark` 291-298 reads the arena's own Thread from `roots\thread`, not the argument; lead point A-D3) |
| step: mail nodes pool | changed | changed | NEVER: "A type told by an address range, typed pools, chunks per type" (`PostFields` has no nodes pool, layout.lm2 155-171; `Collection\state_box\mark` 313-331 walks outbox, staged and free lists as lists) |
| step: inbox snapshot | changed | changed | B1 point 4 (the mailbox monitor is the only lock: `Post\arena_box_parent\inbox` in post.lm2 441-468 takes `monitor\enter` at 447; the copy goes into the pass's scratch arena at `Collection\state_thread\mark` 299) |
| step: inbox INVALID note | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. item 1 (status codes); `Collection\state_thread\mark` 300-301 returns 1 |
| step: status not OK, return 0 | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. item 1 (status codes); early returns at `Collection\state_thread\mark` 276-290 and `Collection\arena_thread\collect` 31-33 |
| step: arena simple, return OK | not carried | changed | R3 decided: thread 0 is allowed (CORE section 7: collection follows the live graph of any Message), and the per-pass scratch arena replaces the generation stamp (CORE 0.2: no per-chunk generation stamps) (RECONCILIATION-RULINGS.md#ask-opus-s35). item 2 (former `simple`, lmx_arena.h.lm1:127: letter-scale arena with no GC pass; the draft has no such field, layout.lm2 66-74) |
| step: gen 0, return PARTIAL, no sweep | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. item 1 (failure value 1, not 2); the no-sweep behaviour itself is kept at `Collection\arena_thread\collect` 31-33 |
| step: sweep failure, return INVALID | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. item 1 (status codes); `Collection\state\finish` returns 1 at 485 and 488 |
| step: return OK | changed | changed | R6: the scratch arena is released unconditionally after the sweep and a refused release is not a refusal of the collection (`tests/memory.lm2`, codes 56-59). item 4 (scratch release failure after a completed sweep: `Collection\arena_thread\collect` 34-35) |

## dev/pointer_forms/sonnet/s5/src/l2src/lmx_gc_graph.lm2 -> collection.lm2, execution_roots.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_gc_note | not carried | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. item 1 (status codes): the worst-status accumulator has no use while every failure is the value 1 (`Collection\state_thread\mark`, `Collection\arena_thread\collect`) |
| lmx_gc_leaf_payload | not carried | dropped | REPLACED: "A type told by the address of a record or by its pool → The TypeRef that stands before the value"; `Collection\state_value_ref_byte_to_int\scan` 201-222 dispatches on the TypeRef family |
| lmx_gc_leaf_address | not carried | dropped | REPLACED (same row); the pointer family is read at `Collection\state_value_ref_byte_to_int\scan` 215-217 |
| lmx_gc_leaf_header | not carried | dropped | REPLACED (same row); a flat Lmx header is the structure family, `Collection\state_value_ref_byte_to_int\scan` 218-219 |
| lmx_gc_value | not carried | dropped | ONE-GRAPH: one arena stream of {type value} records (CORE §0.1 row 2); the `LmxWalkValue` Value ABI has no counterpart in layout.lm2 |
| lmx_gc_cells | changed | changed | Z7 (CORE §7: collection follows the live graph); the record reached by address is walked (`Collection\state_value_ref_byte_to_int\scan` 201-222, `Collection\state_item_family\scan` 228-266, `Collection\state\drain` 344-356) and unreached cells of a chunk are not walked (answers B-D1 by Z7; lead to confirm) |
| step: cells, SCRATCH kind skip | not carried | dropped | NEVER: "A type told by an address range, typed pools, chunks per type" (the scratch pool kind); the collector's scratch is its own arena (`Collection\arena_thread\collect` 20-22) |
| step: cells, dense element description edge | changed | changed | B1 point 2 (the element description is a shared canonical descriptor, not an arena edge); `Collection\state_item_family\scan` 241-242 requires it to be known, partial otherwise |
| step: cells, FOREIGN profile and contexts | not carried | dropped | NEVER: "A type told by an address range, typed pools, chunks per type" (FOREIGN is a typed primitive pool with a physical profile; the draft has no such pool kind) |
| step: cells, LEAF branch | not carried | dropped | REPLACED: "A type told by the address of a record or by its pool → The TypeRef that stands before the value" (same row as lmx_gc_leaf_payload) |
| step: cells, pointer_read door | not carried | dropped | REPLACED: "A type told by the address of a record or by its pool → The TypeRef that stands before the value"; the pointer family is read directly (`Collection\state_value_ref_byte_to_int\scan` 215-217) |
| step: cells, value contexts | not carried | dropped | ONE-GRAPH: no per-cell Value contexts; a record is a {type value} pair (CORE §0.1 row 2) |
| step: cells, char pointer known | not carried | dropped | REPLACED: "A type told by the address of a record or by its pool → The TypeRef that stands before the value" (the characters family is read from the TypeRef, `Collection\state_item_family\scan` 237-242) |
| step: cells, legacy word scan | not carried | dropped | ONE-GRAPH: an unknown family is refused (`Collection\state_value_ref_byte_to_int\scan` 222 returns 1); a word without a TypeRef is not a record |
| lmx_gc_mark_value | changed | changed | CORE §0.1 row 7 (outside the brief's list; depths have no fixed limit): LMX_GC_DEPTH is gone, recursion is the queue (`Collection\state_value_ref_to_int\push` 166-175, `Collection\state\drain` 344-356), and the budget is sized from chunk counts (`Collection\scratch_arena` 51-58) |
| lmx_gc_mark_pool | changed | changed | NEVER: "A type told by an address range, typed pools, chunks per type" for the mail-nodes part, now a list walk (`Collection\state_box\mark` 313-331); the scratch-cell pool use has no home (rows step: cells, SCRATCH kind skip and FOREIGN) |
| lmx_gc_block_live | changed | changed | Z7 (CORE §7: the ownership unit is an arena chunk): there is no block list; `Collection\state\finish` 495-512 sweeps the chunk list |
| lmx_gc_block_dispose | changed | changed | Z7 (CORE §7: the ownership unit is an arena chunk): `Collection\state\finish` 505-507 frees chunk bytes and chunk directly, with no per-block disposer |
| lmx_gc_value_live | changed | changed | B4 point 5 (the collector does not enter an independent immutable branch, and a reference into it is an end point: `Collection\state_address\live` 130-137 treats an address outside the arena's own chain as live) |
| lmx_gc_mark_place_callables | changed | changed | R3 decided: shallow marking stays; the former deep mark followed `place_callable`, and the kernel has no function definitions; a declaration row holds an interior slot address (CORE 0.2) (RECONCILIATION-RULINGS.md#ask-opus-s35). item 5 (B-D3: marked deep in the former at graph 389, kept shallow at `Collection\state_head_to_int\declarations` 412) |
| lmx_gc_mark_native | changed | changed | REPLACED: "A header field for a native implementation or for a reserve → A row of the arena table found by the address of the Structure"; the native rows are weak associations (`Collection\state_head_to_int\associations` 378-396, fed from `Collection\state\finish` 487) and are pruned at 438-472 |
| lmx_gc_mark_metadata | changed | carried | `Collection\state\finish` 482-489 (fixpoint over the work drain and the weak tables), `Collection\state_head_to_int\declarations` 397-418 (place part), `Collection\state_head_to_int\associations` 378-396 (native part); the impl part is row 23 |
| step: metadata, impl entries fixpoint | not carried | queued | stage-4: satisfies/implements is binding semantics ("вся семантика вызовов и связывания", work_plan Этап 4); ledger lmx_implements.lm2 is OPEN, NEEDS_MAP; a stored table may fall under NEVER "Persistent concrete maps of field admission and of name resolution" (stage 4 decides the form) |
| lmx_gc_values | not carried | dropped | ONE-GRAPH: arrays of `LmxWalkValue` are the former Value ABI, not {type value} records (CORE §0.1 row 2); execution roots are single-value tokens (`ExecutionRoots\arena_value\retain` in execution_roots.lm2 6-21) |
| lmx_gc_refs | not carried | dropped | NEVER: "Registration of operands and the single argument-array ABI of an operand" (frame argument refs); root refs are gone with the token design (execution_roots.lm2 6-21) |
| lmx_gc_walk_frame | not carried | dropped | NEVER: "Loaded and dirty frame rows, flush, copying back at return"; its pending actuals and results are execution roots (kernel-implementation.en.md §2.4, outside the brief's list) that come with the calls of stage-4 (row 31) |
| lmx_gc_graph_frames | not carried | dropped | REPLACED: "A second description of the program built for translation → The clean graph itself" (LmxGraphWork rows are a traversal's disposable cache, former lmx_arena.h.lm1:201-236) |
| lmx_gc_mark_execution | changed | queued | stage-4: the call-local roots (activation, call places, pending actuals) belong to the call mechanism (CORE §3; work_plan Этап 4); the token part is carried at `Collection\state_thread\mark` 289 |
| step: execution, graph spaces | not carried | dropped | REPLACED: "A row of place or name codes beside the graph → The table {slot address → name} and the Structures of the clean graph" (LmxGraphSpaceRow, former lmx_arena.h.lm1:183-195) |
| step: execution, activation chain | not carried | queued | stage-4: the activation of CORE §3 belongs to the interpreter (work_plan Этап 4); the draft's turns run in the activation context of their Thread (thread.lm2, `Thread\payload\run`), with no frame in the arena yet |
| step: execution, selected call places | not carried | queued | stage-4: call-local places are GC roots (kernel-implementation.en.md §2.4) and their owner is the call mechanism (CORE §0.7: "a place of the active frame"); no draft path has a call frame yet |
| step: execution roots | changed | changed | REPLACED: "A value copied back at return, a dirty mark, a flush → A place of the active frame, written at once" for `held` and `place`; the refs and scratch rows are gone and each token holds one owned value (execution_roots.lm2 6-21 retain, 26-44 release) |
| lmx_gc_mark_types | not carried | dropped | B1 point 2 (type descriptors are shared immutable data of the translator/interpreter context; type rows exist only in the canonical root, types.lm2 147 and 475-513); the local-model lifetime stays open in HANDOFF.md line 74 |
| lmx_gc_sweep | changed | changed | B1 point 1 (no Gate in the kernel; `Collection\state\finish` 476-514 takes none); B4 point 4 (the arena's own chunk chain is swept and the eternal chain is not: `Collection\state_address\swept` 138-140, `arena\first` at 495) |
| step: sweep, gen 0 invalid | changed | dropped | NEVER: "Code links, reset generations and invalidation of native code after an edit" (there is no generation to check) |
| step: sweep, impl prune | not carried | queued | stage-4 (as row 23): the impl table is not in the draft; ledger lmx_implements.lm2 OPEN, NEEDS_MAP |

## dev/pointer_forms/sonnet/src/l2src/lmx_reparent.lm2 -> kernel/reparent.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| `lmx_reparent_enqueue` | changed | changed | REPLACED "A static helper" -> method of nested subgroup `Reparent\arena_items_value\append` (reparent.lm2:25-33), dedupe at line 26; NOMEM part: U1 |
| `lmx_reparent_edges_dispose` | not carried | dropped | REPLACED "A row of place or name codes beside the graph": edges are records of the scratch arena, `Reparent\scratch_moved_proposed_home_view_external\create` (reparent.lm2:88), released with that arena (441) |
| `lmx_reparent_lmx_read` | not carried | dropped | REPLACED "A type told by the address of a record or by its pool": the family comes from the TypeRef in `Reparent\context_subject\scan` (reparent.lm2:259-263); cells are typed places in `Reparent\context_owner_place_before\append` (173-203) |
| `lmx_reparent_lmx_write` | not carried | dropped | REPLACED "A type told by the address of a record or by its pool": typed write in `Reparent\context_arena_transfer\publish` (reparent.lm2:383) |
| `lmx_reparent_context_read` | not carried | dropped | REPLACED "A type told by the address of a record or by its pool": no companion cell; pointer targets follow the TypeRef family (`Reparent\context_subject\scan`, reparent.lm2:263-266) |
| `lmx_reparent_context_write` | not carried | dropped | REPLACED "A type told by the address of a record or by its pool": no companion cell to write (`Reparent\context_arena_transfer\publish`, reparent.lm2:369-385) |
| `lmx_reparent_stored_target` | not carried | dropped | REPLACED "A type told by the address of a record or by its pool": no companion lookup; stored values are kept as written (`Reparent\context_owner_place_before\append`, reparent.lm2:173-203) |
| `lmx_reparent_context_slot_carrier` | not carried | dropped | REPLACED "A type told by the address of a record or by its pool": a carrier found from slot address minus member offset has no counterpart; `Reparent\context_subject_todo_value_place\follow` (reparent.lm2:211-240) follows by TypeRef |
| `lmx_reparent_slot_carrier` | changed | changed | REPLACED "A type told by the address of a record or by its pool": family from the TypeRef (`Reparent\context_subject\scan`, 259-263); home-span test `Retention\arena_address_count\inside` (retention.lm2:5-11) in `Reparent\context_owner_place_before\append` (174) and `Reparent\context_arena_transfer\build` (361) |
| `lmx_reparent_record_edge` | changed | changed | B4 point 8: the edge keeps place, before, after and owner only, no source profile (layout.lm2:271-275); REPLACED "A type told by the address of a record or by its pool" for the classification; `Reparent\context_owner_place_before\append` (reparent.lm2:173-203), dedupe by place (183-190); NOMEM part: U1 |
| `lmx_reparent_graph_preflight` | changed | changed | B4 point 7: a foreign branch is chosen by its owner and the proposed chain, not by a profile (`Reparent\context_subject_todo_value_place\follow`, reparent.lm2:211-240); REPLACED "A type told by the address of a record or by its pool" for the kind tests (`Reparent\context_subject\scan`, 259-263); REPLACED "A header field for a native implementation or for a reserve" for the native body (`Tables\arena_key_body\read`, reparent.lm2:291) |
| `lmx_reparent_scan` | changed | changed | R1/R3: the protective refusals (parent cycle, thread-children, parent link, root-owner and is_message) are removed, a duplicate child is skipped as the former did; the execution-root and canonical-context refusals stay (a)/(c) (PORTING-RECONCILIATION-SITES.md, G3). U4 |
| `lmx_reparent_expand_carriers` | not carried | dropped | B4 point 8: the sealed-profile fixed point is the profile inventory; the copy set is found by `GraphTransfer\scratch_view_eternal_roots\expand` (graph_transfer.lm2:36-56) and by the recursion of `GraphTransfer\context_value\copy` (graph_transfer.lm2:152) |
| `lmx_reparent_expand_copy_set` | changed | changed | B4 point 7: a reached value whose owner leaves the proposed chain is copied, with no fixed point (`Reparent\context_subject_todo_value_place\follow` first level, reparent.lm2:238-240; deeper levels in `GraphTransfer\context_value\copy`, graph_transfer.lm2:152); B4 point 9: eternal roots expanded once per session (graph_transfer.lm2:36-56) |
| `lmx_reparent_selected_roots` | not carried | dropped | R5 (Opus ruling, RECONCILIATION-RULINGS.md#r5): no caller in the draft, and the only former callers are tests of the stopped line. U3 |
| `lmx_reparent_import_profiles` | not carried | dropped | B4 point 8: no profile import; `Reparent\child_proposed\preflight` passes view = home (reparent.lm2:449); `GraphTransfer\scratch_source_destination_eternal_roots\create` imports nothing (graph_transfer.lm2:80-107) |
| `lmx_reparent_source_view` | changed | changed | B4 point 8: no opened profile view; the view is an argument with a canonical check (`Reparent\home_moved_view_proposed_external_prepare\run`, reparent.lm2:411-442, check at 422-423) |
| `lmx_reparent_route_missing_profile` | not carried | dropped | B4 point 8: no missing-profile route, because there is no profile inventory to miss; `GraphTransfer\source_destination_graph_eternal_roots\copy` runs one pass (graph_transfer.lm2:379-397) |
| `lmx_reparent_copy_stage_dispose` | not carried | dropped | ONE-GRAPH (CORE §0.1 rule 1): the C-heap copy stage is a second structure beside the arena; its work is the scratch arena released at reparent.lm2:409 and 441 |
| `lmx_reparent_stage_copy_set` | changed | changed | ONE-GRAPH (CORE §0.1 rule 1): no marker nodes beside the graph; one `GraphTransfer\context_value\copy` per branch (`Reparent\context_arena_transfer\build`, reparent.lm2:329-349), mapping at 346 |
| `lmx_reparent_qualify_copy_stage` | not carried | dropped | B4 point 8: the qualifier orders and seals profiles from the inventory; `Retention\qualified\keep` does not exist (retention.lm2 has no such method), although PORTING.md 270-274 still names it (doc fix for the lead) |
| `lmx_reparent_edits_dispose` | not carried | dropped | REPLACED "A row of place or name codes beside the graph": edit records live in the scratch arena (`Reparent\context_owner_place_before\append`, reparent.lm2:173-203) |
| `lmx_reparent_stage_edits` | changed | changed | REPLACED "A type told by the address of a record or by its pool": TypeRef family (`Reparent\context_subject\scan`, 259-263) and the slot check by memcpy (`Reparent\context_owner_place_before\append`, 173-203; edge loop of `Reparent\context_arena_transfer\build`, 350-367) |
| `lmx_reparent_drop_staged_imports` | not carried | dropped | B4 point 8: no import phase; `Reparent\context_arena_transfer\build` (reparent.lm2:329-368) imports nothing |
| `lmx_reparent_publish_copy_stage` | changed | changed | B1 point 3: attach rewrites no TypeRef and moves no range (`Ownership\destination_source_to_int\attach` at reparent.lm2:374, then the writes at 383-384); no companion update (REPLACED "A type told by the address of a record or by its pool") |
| `lmx_reparent_probe_copy_set` | not carried | dropped | B4 point 8: the dry run served only the missing-profile retry, which point 8 removes |
| `lmx_reparent_prepare` | changed | changed | B4 point 7: the set is chosen by the kernel; ONE-GRAPH (CORE §0.1 rule 1): no marker nodes and no count check (`Reparent\context\perform`, reparent.lm2:386-410); `Reparent\child_proposed\prepare` (450-452) through `Reparent\home_moved_view_proposed_external_prepare\run`; refusals: U2 |
| `lmx_reparent_close_copy_set` | not carried | dropped | B4 point 8: the retry loop closes missing profiles; no profile inventory remains |
| `lmx_reparent_preflight` | changed | changed | B4 point 8: the lost-profile refusal becomes the branches test in `Reparent\context\subjects` (reparent.lm2:320-323, owner_refused); B4 point 7 for the set (`Reparent\child_proposed\preflight`, 447-449, through `Reparent\home_moved_view_proposed_external_prepare\run`, 411-442) |

## dev/pointer_forms/sonnet/s5/src/l2src/lmx_arena.lm2 -> kernel/ownership.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| `lmx_arena_attach` | changed | changed | B1 point 3: attach moves no TypeRef, name or type row; it splices only slot names, declarations, native, comments, reserves and absents (`Ownership\destination_source_to_int\attach`, ownership.lm2:43-84); B4 point 4: the eternal chain moves with the arena chain (ownership.lm2:69-74); B4 point 8: no donor interval inventory, so no overlap refusal; no gate in the draft (B1 point 1) |
| `lmx_arena_release` | changed | changed | B4 point 4: `Arena\arena\release` frees the eternal chain with the arena (arena.lm2:96-118, called at ownership.lm2:188); the refusal guards at ownership.lm2:167-185: U2 |
| `lmx_arena_rehome_primitive_owners` | not carried | dropped | B1 point 3: TypeRef points to shared descriptors, so attach has nothing to rehome |
| `lmx_arena_impl_truncate` | not carried | queued | stage-4: the satisfies table (former implements) is built with named signatures; the draft has no implements or satisfies field in `KernelRootFields` (layout.lm2:15-45) |

## dev/pointer_forms/sonnet/s5/src/l2src/lmx_arena.lm2 -> kernel/checkpoint.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| `lmx_arena_mark` | changed | changed | ONE-GRAPH (CORE §0.1 rule 2): the snapshot is a Structure record in the scratch arena (checkpoint.lm2:14-33), not a block-list head; refusals: U2 |
| `lmx_arena_revert` | changed | changed | B4 point 8: the retained-head snapshot and its check are gone (`CheckpointFields`, layout.lm2:216-231, has no retained field); execution-root check kept (checkpoint.lm2:55-56); tail rollback (59-60): U7; refusals: U2 |
| `lmx_arena_array_drop` | not carried | dropped | NEVER bullet 3 (CORE §0.2): per-kind array lists are typed pools; arrays are records of the arena stream and go with the chunk rollback (checkpoint.lm2:57-76) |
| `lmx_arena_hot_unlink` | not carried | dropped | NEVER bullet 3 (CORE §0.2): the hot-kind subsequence is a typed pool |
| `lmx_arena_impl_prune` | not carried | queued | stage-4: revert would prune the satisfies table that stage 4 builds; the draft has no such table yet (see `lmx_arena_impl_truncate`) |

## selfbuild/src/l2src/lmx_child.lm2 -> kernel/child.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| `lmx_child_create_profiled` | changed | changed | B4 point 9: `eternal_roots` is a plain argument of `Child\source_arena_child_arena_graph_eternal_roots_limit\create` (child.lm2:9) and of `GraphTransfer\source_destination_graph_eternal_roots\copy` (child.lm2:22); B4 point 8: the profile import (former 24-29) is absent; the scratch arena and the `limit` refusal are new (child.lm2:13-16) |
| `lmx_child_reserve_profiled` | changed | changed | REPLACED "A type told by the address of a record or by its pool": the former take with a reservation kind (former 59) becomes a Structure row in the source arena (`Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve`, child.lm2:50-61); thread set at reserve (66); registry argument (58) |
| `lmx_child_thread` | changed | changed | NEVER bullet 3 (CORE §0.2): the range and classification tests of the child thread (former 86-102) are gone; `Child\parent_child\bind` (child.lm2:81-95) checks only the row and arena equality; bind has no caller: U9 |
| `lmx_child_service` | not carried | carried | R3 restored: a child is registered in the registry of its parent, `Thread\item_to_ref_lmx\service(parent)`; `Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve` has no registry argument; R0 registers itself in the executor's `service` and the stub is registered nowhere, as the former `lmx_root_open` did. U5 |
| `lmx_child_publish_prepared` | changed | changed | R6/R7: `publishable` checks every row, `provide` reserves the room of every row (the first change: members array and registry), `commit` changes without checks and without rollback; a refused publish changes nothing, and the turn drops the prepared list itself (RECONCILIATION-RULINGS.md#r7, #s39). U6 |
| `lmx_child_drop_prepared` | changed | changed | R6/R7: `droppable` checks the arena and the mailbox of every row, `discard` changes without checks (RECONCILIATION-RULINGS.md#r7). U6 |
| `lmx_child_handoff` | changed | changed | B4 point 4: `Ownership\destination_source_to_int\attach` moves the eternal chain with the arena (ownership.lm2:69-74), used by `Child\parent_arena_child_arena_message\attach` (child.lm2:173-181, called from settle.lm2:108); graph close: U8 |

## dev/pointer_forms/helper/s5/src/l2src/lmx_graph_copy_owned.lm2 -> graph_transfer

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_copy_map_get | changed | carried | R3 restored: exact-key lookup; every cell of an Array has its own row, as the former `lmx_copy_ensure_graph` did (PORTING-RECONCILIATION-SITES.md, G4). Q3 (GraphTransfer\context_source\find 109-122 resolves interior addresses by offset) |
| lmx_copy_map_put | changed | carried | R3 restored: a null source or value refuses and an existing key is overwritten (PORTING-RECONCILIATION-SITES.md, G4). Q4 (GraphTransfer\context_source_value_description_bytes\append 130-147 always appends; mapping\find takes the first row) |
| lmx_copy_target_type | changed | changed | REPLACED row 3 (GraphTransfer\context_value\copy 167, 197 keeps the source TypeRef; no requested family) |
| lmx_copy_struct_storage | changed | changed | NEVER 3 (no typed pools or slice views; GraphTransfer\context_value\copy 197-211 copies into a new header); B4.1 (no separate modifier table; the words stay in the clean graph) |
| lmx_copy_slot_owner | changed | changed | REPLACED row 5 (GraphTransfer\context_value\copy 228-238 binds slot names; GraphTransfer\context_source_destination\repair 355-372; no owner scan) |
| lmx_copy_pointer_leaf | changed | queued | stage-4: copy and merge of every value kind (carry table, copy/merge item); no draft path needs it now. Q8 (GraphTransfer\context_target\copy 297-311 returns a target without description unchanged) |
| lmx_copy_dense_new | changed | queued | stage-4: copy and merge of every value kind (carry table, copy/merge item); no draft path needs it now. Q6 (GraphTransfer\context_value\copy 243-245 refuses Structure, Array and meta elements with error 2) |
| lmx_copy_typed_array_new | changed | changed | REPLACED row 3 (GraphTransfer\context_value\copy 197-211: source TypeRef and memcpy); base-type list not carried, NEVER 1 |
| lmx_copy_value | changed | changed | REPLACED row 3 (one dispatch by TypeRef family, GraphTransfer\context_value\copy 152-274); OP kind NEVER 2; LIST and SOURCE_SYMBOL Q11; Message/Thread Q7; error codes Q10 |
| lmx_copy_part | changed | queued | stage-4: the used-part copy is merge (Редакция 1 декабря, work_plan 29.11 item 2; carry table maps it to stage 4); GraphTransfer\context_value\copy 192-252 copies the whole Structure |
| lmx_copy_process | changed | queued | stage-4: copy and merge of every value kind (carry table, copy/merge item); no draft path needs it now. Q5 (GraphTransfer\context_value\copy 212-217 copies the parent of every Structure; FA copies the parent only for chain != 0) |
| lmx_graph_copy_drain_mapped | changed | changed | REPLACED row 5 (names bound at once: GraphTransfer\context_value\copy 230) and row 6 (native entry row written at copy: GraphTransfer\context_copied_body\carry 292) |
| lmx_copy_reference_storage | changed | changed | REPLACED row 3 (typed record written, then target: GraphTransfer\context_value\copy 264-273); pool and sequence owner NEVER 3; CHAR_PTR Q9 |
| lmx_copy_finish_headers | changed | changed | B4.9 (no refusal of a parent that is not a Structure: GraphTransfer\context\pointers 331-336); B4.9 (retained parent kept by address: GraphTransfer\context_value\copy 179-183) |
| lmx_copy_native_finish | changed | changed | REPLACED row 6 (GraphTransfer\context_copied_body\carry 280-292 writes the native entry at copy time; no pending table) |
| lmx_copy_run | changed | changed | B4.9 (GraphTransfer\source_destination_graph_eternal_roots\copy 380-381 checks readiness, not root kind); use slots see lmx_graph_copy_part_used_owned; carry records see lmx_copy_carry_records |
| lmx_graph_copy_qualified_leaves_staged | changed | changed | B4.9 (retained test by GraphTransfer\sets_value\eternal 58-67; session\create 80-104 takes no profile) |
| lmx_graph_copy_qualified_leaves_owned | changed | changed | REPLACED row 5 (names bound during the copy: GraphTransfer\context_value\copy 230; no publish step) |
| lmx_graph_copy_profiles_owned | changed | changed | B4.9 (retained membership by GraphTransfer\sets_value\eternal 58-67 and Retention\records_value\contains 52-69; no profile list) |
| lmx_graph_copy_owned | changed | changed | B4.9 (GraphTransfer\source_destination_graph_eternal_roots\copy 380-381 accepts any root); parent chain Q5 |

## dev/pointer_forms/sonnet/src/l2src/lmx_reparent.lm2 -> graph_transfer

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| FR lmx_reparent_owner_visible | changed | changed | B4.7 (the copy set is found by the kernel: ownership walk from the proposed parent, RP Reparent\context_item_value\find 120-138; GraphTransfer\arena_address\find 8-30 walks the arena's own thread parents) |
| FR lmx_reparent_stage_copy_set | changed | changed | B4 (profile markers and missing-profile report not carried): RP Reparent\context_arena_transfer\build 329-342 runs one GraphTransfer\context_value\copy per selected branch on the session of Reparent\context\perform 402 |

## dev/pointer_forms/helper/s5/src/l2src/lmx_graph_copy_owned.lm2 -> retention

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_copy_retained_profiles | changed | changed | B4.9 (membership in the closure of a retained branch: Retention\records_value\contains 52-69; no profile list) |
| lmx_copy_is_terminal_profiles | changed | changed | B1.2 (canonical descriptors shared: Retention\arena_value\type 43-51; GraphTransfer\context_value\copy 163-165); B4.9 (retained branch by address: GraphTransfer\context_value\copy 179-183) |
| lmx_qualify_live_span | changed | changed | B4.8 (Retention\arena_address_count\inside 5-11 tests containment only, through Arena\arena_address_count\owns) |
| lmx_qualify_span_add | changed | changed | B4.8 (Retention\scratch_records_value_description_count\append 70-99 keeps one row per value in scratch, not a persisted interval list) |
| lmx_qualify_backing | changed | changed | NEVER 3 (no pool identity test; Retention\scratch_owner_branch\collect 151-153 takes the raw storage span) |
| lmx_qualify_graph_header | changed | changed | B4.9 (no parent-zero test; B4.2 keeps parent 0 as a property of the written word; family test Retention\scratch_owner_branch\collect 138) |
| lmx_qualify_edge | changed | changed | REPLACED row 3 (Retention\scratch_owner_records_value\record 100-112 and Retention\scratch_owner_branch\collect 113-174 dispatch by TypeRef); Message/Thread refusal kept at 110-111 |
| lmx_qualify_pointer_edge | changed | changed | REPLACED row 3 (Retention\scratch_owner_records_pointers_target\admit 175-193 by description present or absent); CHILDREN owner test not carried, REPLACED row 5 |
| lmx_qualify_parent_path | changed | changed | B4 (no profile membership test: Retention\scratch_owner_branch\collect 140 enqueues every visited parent) |
| lmx_qualify_tree_preflight | changed | changed | B4.9 (no fn, frame, signature, walk-value, CHILDREN or sealed-prior checks; closure walk is Retention\scratch_owner_branch\collect 113-174); fn and frame parts NEVER 8 |
| lmx_copy_leaf_description | changed | changed | REPLACED row 3 (Retention\owner_value\read_local 25-42 reads the TypeRef before the value); extra checks Q12 |

## dev/pointer_forms/sonnet/src/l2src/lmx_reparent.lm2 -> retention

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| FR lmx_reparent_profile_retained | changed | changed | B4.4 (eternal chain replaces the sealed profile: Retention\arena_branch\check 256-271 tests that no record value lies in the collected chain); parent-zero test not carried, B4.9 |
| FR lmx_reparent_qualify_copy_stage | changed | changed | B4.4 (sealing by eternal chain: Retention\arena_to_int\open and close 206-218); dependency order and per-profile seal not carried, B4 (profiles) |

## dev/pointer_forms/helper/s5/src/l2src/lmx_graph_copy_owned.lm2 -> none (not carried by graph_transfer or retention)

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_copy_map_keys_data | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q1 |
| lmx_copy_map_vals_data | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q1 |
| lmx_copy_map_keys_cap | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q1 |
| lmx_copy_map_set_keys_data | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q1 |
| lmx_copy_map_set_vals_data | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q1 |
| lmx_copy_map_set_keys_cap | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q1 |
| lmx_copy_stack_items_data | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_stack_items_len | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_stack_items_cap | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_stack_set_items_data | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_stack_set_items_len | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_stack_set_items_cap | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_hash | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q1 |
| lmx_copy_stack_push | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_stack_pop | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_stack_dispose | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q2 |
| lmx_copy_profiles_valid | not carried | dropped | B4.9 (profile identity and sealed-pool checks are protective; profiles not carried) |
| lmx_copy_is_terminal_profiled | not carried | dropped | B4.9 (profile argument not carried; GraphTransfer\sets_value\eternal 58-67 is the retained test) |
| lmx_copy_is_terminal | not carried | carried | GraphTransfer\sets_value\eternal 58-67 with Retention\records_value\contains 52-69 |
| lmx_qualify_opaque_type | not carried | dropped | REPLACED row 4 (integer type ids replaced by addresses of canonical descriptions; identity by address equality) |
| lmx_qualify_prior | not carried | changed | B4.4 (sealed pool replaced by eternal chain; Retention\arena_branch\check 256-271) |
| lmx_qualify_span_cmp | not carried | dropped | B4.8 (no interval list to sort) |
| lmx_qualify_spans_sort | not carried | dropped | B4.8 (no interval list to sort) |
| lmx_qualify_spans_complete | not carried | dropped | B4.9 (span coverage checks are a B4 matter) |
| lmx_copy_scalar_context | not carried | dropped | ONE-GRAPH (companion value outside the {type value} stream) |
| lmx_qualify_value_context | not carried | dropped | ONE-GRAPH (walk value outside the {type value} stream) |
| lmx_qualify_frame_role | not carried | dropped | NEVER 2 (Frame decoded from an operation code); NEVER 8 |
| lmx_qualify_code_operand | not carried | dropped | NEVER 8 (stored code operands of Frame objects) |
| lmx_qualify_signature_child | not carried | dropped | NEVER 8 (signature of a primitive function object) |
| lmx_qualify_fn_role | not carried | dropped | NEVER 8 (fn role of removed fn/sub) |
| lmx_qualify_saved_child | not carried | dropped | NEVER 8 (saved fn occurrence) |
| lmx_qualify_cover_enqueue | not carried | dropped | B4.9 (coverage walk) |
| lmx_qualify_cover_context | not carried | dropped | ONE-GRAPH (walk value) |
| lmx_qualify_cover_code | not carried | dropped | NEVER 8 (Frame operand storage) |
| lmx_qualify_profile_coverage | not carried | dropped | B4.9 (pool coverage proof; B4.8 inventory removed) |
| lmx_qualify_tree_preflight_full | not carried | dropped | B4.9 (coverage step) |
| lmx_copy_target_profile | not carried | dropped | B4.4 (sealed profile per cell not carried) |
| lmx_copy_parent_contains | not carried | dropped | REPLACED row 5 (owner search by ancestry removed; GraphTransfer\arena_address\find 8-30 walks thread parents) |
| lmx_copy_sequence_cell_owner | not carried | dropped | REPLACED row 5 (no scan of issued descriptors; GraphTransfer\context_source_destination\repair 355-372 uses ownership\find) |
| lmx_copy_value_context | not carried | dropped | ONE-GRAPH (walk value) |
| lmx_copy_reference_snapshot | not carried | dropped | ONE-GRAPH (walk value) |
| lmx_copy_reference_fill_saved | not carried | dropped | ONE-GRAPH (walk value) |
| lmx_copy_reference_complete_saved | not carried | queued | stage-4: copy and merge of every value kind (carry table, copy/merge item); no draft path needs it now. Q9 |
| lmx_copy_reference_fill | not carried | dropped | ONE-GRAPH (walk value and whole-demand map) |
| lmx_copy_scalar_finish | not carried | dropped | ONE-GRAPH (captured primitive companion) |
| lmx_copy_holder_operand | not carried | dropped | NEVER 2 (operand contract names AT, PUT_REF, OF, ELEM) |
| lmx_copy_signature_link | not carried | dropped | NEVER 8 (signature of a primitive function object) |
| lmx_copy_up | not carried | queued | stage-4: used-only copy is merge (Редакция 1 декабря, 29.11 item 2) |
| lmx_copy_names_finish | not carried | dropped | REPLACED row 5 (names bound at once; no pending rows) |
| lmx_copy_project_address | not carried | queued | stage-4: projection of a merge result |
| lmx_copy_map_inventory_valid | not carried | changed | REPLACED/from-c-scheme (L2_L3 0.9): the former C table or work list is session data of the transfer, an LMX Array of rows (`GraphTransfer\scratch_source_destination_eternal_roots\create`) and recursion (`GraphTransfer\context_value\copy`). Q1 |
| lmx_graph_copy_map_project | not carried | queued | stage-4: projection of a merge result |
| lmx_copy_project_context | not carried | dropped | ONE-GRAPH (walk value metadata) |
| lmx_copy_project_cell | not carried | queued | stage-4: pointer-cell projection of a merge result |
| lmx_copy_project_object | not carried | queued | stage-4: projection of a merge result after placement |
| lmx_graph_copy_project_mapped | not carried | queued | stage-4: construction-only projection of a merge result |
| lmx_copy_absorb | not carried | queued | stage-4: merge consumer |
| lmx_copy_reference_use | not carried | queued | stage-4: used copy of references (merge) |
| lmx_copy_use | not carried | queued | stage-4: used-field closure (merge) |
| lmx_copy_is_root | not carried | queued | stage-4: absorbed roots (merge) |
| lmx_copy_carry_target | not carried | queued | stage-4: satisfies/implements admission (DATA acceptance, stage-4 requirement) |
| lmx_copy_carry_records | not carried | queued | stage-4: satisfies/implements admission (DATA acceptance, stage-4 requirement) |
| lmx_graph_copy_native_mapped | not carried | queued | stage-4: merge-selected executable (GraphTransfer\context_copied_body\carry 280-292 carries one body) |
| lmx_graph_copy_many_profiles_staged | not carried | dropped | B4 (profiles not carried; the several-source form is lmx_graph_copy_many_owned) |
| lmx_graph_copy_forest_profiled_staged | not carried | dropped | B4 (destination profile not carried) |
| lmx_graph_copy_forest_remapped_staged | not carried | dropped | B4 (profile map not carried) |
| lmx_graph_copy_part_used_owned | not carried | queued | stage-4: used-part copy (merge) |
| lmx_graph_copy_many_used_staged | not carried | queued | stage-4: used copy of several sources (merge) |
| lmx_graph_copy_many_used_profiled_staged | not carried | dropped | B4 (profile not carried; used part see lmx_graph_copy_many_used_staged) |
| lmx_graph_copy_many_used_relocated_staged | not carried | queued | stage-4: used copy with relocation map (merge; GraphTransfer has no map handle) |
| lmx_graph_copy_many_used_constructed_staged | not carried | dropped | REPLACED row 3 (requested family not carried; GraphTransfer\context_value\copy 167-197 keeps the source TypeRef) |
| lmx_graph_copy_many_profiles_owned | not carried | dropped | B4 (profiles not carried) |
| lmx_graph_copy_many_owned | not carried | queued | stage-4: several-source merge (Редакция 1 декабря, 29.11 item 2) |

## dev/pointer_forms/sonnet/src/l2src/lmx_reparent.lm2 -> none (not carried by graph_transfer or retention)

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| FR lmx_reparent_profile_root | not carried | dropped | B4 (profile root scan not carried; the branch is passed explicitly to Retention\arena_branch\check 256-271) |
| FR lmx_reparent_import_profiles | not carried | dropped | B4.4 (no profile views; the eternal chain moves with Ownership\destination_source_to_int\attach) |
| FR lmx_reparent_route_missing_profile | not carried | dropped | B4 (missing-profile routing; GraphTransfer\source_destination_graph_eternal_roots\copy reports no missing profile) |
| FR lmx_reparent_drop_staged_imports | not carried | dropped | B4.4 (no profile imports to unimport) |
| FR lmx_reparent_probe_copy_set | not carried | dropped | B4 (dry run existed for the missing-profile loop; Reparent\context\perform 404-410 publishes only after a successful build) |
| FR lmx_reparent_close_copy_set | not carried | dropped | B4 (missing-profile loop not carried) |

## selfbuild/src/l2src/lmx_root.lm2 -> executor.lm2 (review table 1)

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_root_open_unwind | changed | changed | CORE 0.1 contract 9 and 0.4 thread row: the stub, R0 and the three-arena split are the structure of the launch. Covered: canonical arena kept as its own Message arena (B3 item 1; executor.lm2:21, 118); service unregistered through the R0 backref, no embedded service release (NEVER bullet 4; executor.lm2:109). Not covered: stub and R0 arenas released one by one (executor.lm2:24, 116-117), U1. |
| lmx_root_open | changed | changed | R1: the `chunk_size = 0` refusal is removed (the arena create refuses it); the limit refusals are former code (PORTING-RECONCILIATION-SITES.md, G5). Covered: one parent graph shared by stub and R0 (ONE-GRAPH, CORE 0.1 contract 1; executor.lm2:29, 41); entry, retention and close bound not kept in a native header struct (NEVER bullet 4; executor.lm2:73; former root.entry and root.retention gone). Not covered: three arenas (U1); extra refusals (executor.lm2:19, U2); stub scheduler, stub registry and R0 second registry (executor.lm2:34, 37, 53, 69, U3); no keep-alive wait at open (U4). |
| lmx_root_open_graph | changed | carried | R3 restored: R0's keep-alive wait starts at open (`Schedule\item_now\wait` in `Executor\chunk_size_turn_limit_close_limit\open`). Body of lmx_root_open; same mapping and same open questions: ONE-GRAPH (executor.lm2:29, 41), NEVER bullet 4 (executor.lm2:73), undecided U1-U4. |
| lmx_root_cycle_at | changed | carried | R3 restored: a turn whose outcome is not ok answers done; an overdue R0 answers done without a stop request; the world silence age is `now - stamp`; step takes `ticks`; done ends a run with ok. Covered: poll, orphan maintenance and settle keep their order (executor.lm2:131, 146, 148). Not covered: stop request in place of DONE on overdue and on a silent world (executor.lm2:136, 142); outcome stored and returned only when invalid (executor.lm2:133, 150-151); stamp age by Clock\stamp_now\read (executor.lm2:141); budget fixed at 1U and manager skipped without thread (executor.lm2:144), U6. |
| lmx_root_close_report | changed | carried | R3 restored: the verdict texts are the former ones; a failed write of an output refuses (R6) (PORTING-RECONCILIATION-SITES.md, G5). Covered: deadline guard as an arena record with a returned disarm failure (B2 carriers; process_deadline.lm2:9, 48; executor.lm2:206-212); closed state and cleared flags as record fields (REPLACED row 6; executor.lm2:213-219). Not covered: refusal while R0 runs (executor.lm2:199-200), inherited deadline reuse (executor.lm2:201-205, PORTING.md:158 is not a citable rule), terminal steps and checks (executor.lm2:236-261), U5; report branch, U7; three arenas released (executor.lm2:220-224), U1. |

## selfbuild/src/l2src/lmx_root.lm2 -> executor_mail.lm2 (review table 2)

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_root_exit_set | changed | changed | NEVER bullet 4 (owns_text flag and static why text as native fields of the exit struct, former lmx_root.lm2:855-860; now a typed payload, executor_mail.lm2:125-135); REPLACED row 6 (header struct to arena record) and row 1 (function to group method, executor_mail.lm2:125). |
| lmx_root_exit_write | changed | carried | R3 restored: the verdict texts are the former ones; a failed write of an output refuses (R6) (PORTING-RECONCILIATION-SITES.md, G5). Covered: owned copies freed after write removed (NEVER bullet 4; former :884-890); payload fields written at once (REPLACED row 9; executor_mail.lm2:225-235). Not covered: a short fwrite now returns 1 (executor_mail.lm2:230-234), U9. |
| lmx_root_host_take | changed | carried | R3 restored: the verdict texts are the former ones; a failed write of an output refuses (R6) (PORTING-RECONCILIATION-SITES.md, G5). Covered: atomic reads (B1 item 4; executor_mail.lm2:273, 278); verdict written at once instead of stored and flushed (REPLACED row 9; executor_mail.lm2:262-268); sender test moved into admission with the same result (executor_mail.lm2:208). Not covered: failed model build returns 1 (executor_mail.lm2:250-251, U9); reworded verdict texts (executor_mail.lm2:279, 282, U9); exit written inside take before close, with no second host turn (executor_mail.lm2:264, U8). |
| lmx_root_exit_model | changed | changed | REPLACED row 3 (two length-1 char Arrays typed by pool and profile, former lmx_root.lm2:1261-1262, replaced by an exit payload whose texts are typed by Types\arena_to_ref_lmx\characters, executor_mail.lm2:136-141, 184-192); REPLACED row 1 (function to method). Its use for a general implements is queued stage-4, see lmx_root_exit_admit. |
| lmx_root_exit_admit | changed | changed | NEVER bullet 5 (the arena implements table, former lmx_root.lm2:112-115, and the per-call LmxImplEntry admission, former :1296-1297, replaced by explicit checks at executor_mail.lm2:201-218); REPLACED row 3 (base code and stride tests to Types\arena_to_ref_lmx\integer and characters\valid, executor_mail.lm2:215, 217); REPLACED row 4 (pointer class to the pointer-to-Message description, executor_mail.lm2:208); NEVER bullet 4 (host copies owned by the native exit struct, former :1329-1353, not made now). The general implements is not carried: stage-4 (work_plan Этап 4, admission by satisfies in CORE 0.4 binding). |
| lmx_root_settings | changed | changed | NEVER bullet 3 (profile and sealed typed pools, former lmx_root.lm2:1415-1445; plain record at executor_mail.lm2:24-40); B1 item 3 (environment leaves the host arena through the mailbox, executor_mail.lm2:87-89, not as an independent branch); B2 (working directory from Platform\buffer_size\current, executor_mail.lm2:28, instead of the former os branches). Where: ExecutorMail\arena\create (executor_mail.lm2:24-40) and ExecutorMail\arena_parent_bytes_count\create (executor_mail.lm2:12-20). |

## selfbuild/src/l2src/lmx_root.lm2 -> no draft module (review table 3); os branches -> platform.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_root_create_profiled | not carried | dropped | NEVER bullet 3 (retain_profile is a typed pool profile, former lmx_root.lm2:343-355). The reservation mechanism is carried: Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve (child.lm2:40), used for R0 at executor.lm2:41. |
| lmx_root_create | not carried | queued | stage-5: creating a child of R0 from the host is child lifecycle (work_plan Этап 5: mail, scheduling, saving of a Thread); the wrapper is the null-profile call of create_profiled; no draft or test caller (tests/executor.lm2:34 reserves directly). |
| lmx_root_hung | not carried | queued | stage-5: the stub's yes/no question about R0's silence is a scheduling query (work_plan Этап 5). Its detection is carried: Thread\item_now\poll_children (thread.lm2:383-405, called at executor.lm2:131) and R0's own overdue stop (executor.lm2:135-136). No caller of the question exists. |
| lmx_root_close_limit_set | not carried | dropped | NEVER bullet 4 (the setter wrote the native header field root.close_limit, former lmx_root.lm2:463). The bound is given at open and kept as a record field (executor.lm2:16, 73). No draft or test caller. |
| lmx_root_retention_set | not carried | dropped | NEVER bullet 4 (the setter wrote the native header field root.retention, former lmx_root.lm2:470). The orphan policy is the limit argument of Orphan\ledger_child_registry_now_limit\adopt (orphan.lm2:58, 61; tests/ownership.lm2:400, 421). |
| lmx_root_message | not carried | dropped | REPLACED row 1 (accessor of the header thread) and row 6: the R0 record is read through Executor\item_to_ref_ExecutorFields\fields (executor.lm2:6-12) and \fields\thread (executor.lm2:68). |
| lmx_root_thread | not carried | dropped | REPLACED row 6 (header pointer to record field fields.thread, executor.lm2:68). |
| lmx_root_arena | not carried | dropped | NEVER bullet 4 (KernelArena embedded by value in the header, former lmx_root.lm2:104); fields.arena at executor.lm2:67. |
| lmx_root_service | not carried | dropped | NEVER bullet 4 (LmxService embedded in the header, former lmx_root.lm2:124); fields.parent_service (executor.lm2:66) and fields.service (executor.lm2:69). |
| lmx_root_manager | not carried | dropped | REPLACED row 6 (header pointer); the scheduler is Thread\item_to_ref_lmx\manager (executor.lm2:143). |
| lmx_root_orphans | not carried | dropped | NEVER bullet 4 (ledger embedded by value in the header, former lmx_root.lm2:631-634); fields.orphans at executor.lm2:70. |
| lmx_root_clock | not carried | dropped | REPLACED row 6 (header field root.now, not stored now); the reading is taken in the run loop, Clock\ulong\now() at executor.lm2:183. |
| lmx_root_state | not carried | dropped | REPLACED row 6 (header field root.state); fields.state with constants (executor.lm2:3-5, 74, 89, 126). |
| lmx_root_report_array | not carried | queued | stage-5: the report of a failed R0's arena on close (author's host rule of 2026-09-24) is written one-stream, not by typed pools. U7: walks the arena's list of typed pools (former lmx_root.lm2:666-677); NEVER bullet 3 removes that structure. |
| lmx_root_report_contains | not carried | queued | stage-5: the report of a failed R0's arena on close (author's host rule of 2026-09-24) is written one-stream, not by typed pools. U7: address-range membership over chunks (former lmx_root.lm2:683-689); NEVER bullet 3. |
| lmx_root_report_offset | not carried | queued | stage-5: the report of a failed R0's arena on close (author's host rule of 2026-09-24) is written one-stream, not by typed pools. U7: address arithmetic of the report (former lmx_root.lm2:690-692). |
| lmx_root_report_ref | not carried | queued | stage-5: the report of a failed R0's arena on close (author's host rule of 2026-09-24) is written one-stream, not by typed pools. U7: prints pool and chunk addresses (former lmx_root.lm2:693-716); NEVER bullet 3. |
| lmx_root_report_cells | not carried | queued | stage-5: the report of a failed R0's arena on close (author's host rule of 2026-09-24) is written one-stream, not by typed pools. U7: cell walk of the report (former lmx_root.lm2:721-728). |
| lmx_root_report_cell | not carried | queued | stage-5: the report of a failed R0's arena on close (author's host rule of 2026-09-24) is written one-stream, not by typed pools. U7: cell printer (former lmx_root.lm2:731-794). |
| lmx_root_report | not carried | queued | stage-5: the report of a failed R0's arena on close (author's host rule of 2026-09-24) is written one-stream, not by typed pools. U7: prints a failed R0's arena on close (former lmx_root.lm2:796-844, called at former :553-554); no step of Executor\item_to_int\close does this (executor.lm2:189-224). |
| lmx_root_launch_refuse | not carried | queued | stage-3: the first build's host reports a refused launch on stderr (work_plan Этап 3: R0 started by the host); no draft or test caller. The former writer rests on exit_set, a native header field (NEVER bullet 4, former lmx_root.lm2:847-862). |
| lmx_root_host_make | not carried | dropped | NEVER bullet 8: R0's program is a native function pointer, LmxRootProgram (seed/base/src/l2src/lmx_root.h.lm1:182), installed into R0's graph (former lmx_root.lm2:965). R0 creation is carried at executor.lm2:41-49. |
| lmx_root_host_entry | not carried | dropped | NEVER bullet 8: the host's entry is a native function (former lmx_root.lm2:1040-1073, passed at former :1116). Draft calls steps directly (executor.lm2:121-185; tests/executor_mail.lm2:106). |
| lmx_root_launch_result | changed | changed | R1: the refusal of a null argv entry is removed; argv has no legitimate none (PORTING-RECONCILIATION-SITES.md, G5). Covered: one function with its full parameter list split into group methods (REPLACED row 1: executor_mail.lm2:41-59, 67-89, 90-116, 243-284; executor.lm2:176-185, 189-224); body_status out-parameter written at once as a Thread field (REPLACED row 9; thread.lm2:433, 447; layout.lm2:129); letter arena is a donor (B1 item 3; executor_mail.lm2:100, 107); sender cell typed by Types\arena_to_ref_lmx\message_pointer (REPLACED row 4; executor_mail.lm2:52-54). Not covered: null argv entry returns 0 (executor_mail.lm2:78-79, U17); host turns and launch order (former :1124-1131, 1201-1205, 1222-1225) against the single run loop (executor.lm2:176-185) and R0 built in open (executor.lm2:41-49), U8. |
| lmx_root_launch_tapped | not carried | dropped | NEVER bullet 8: the before_turn hook is a native function pointer, LmxRootBeforeTurn (seed/base/src/l2src/lmx_root.h.lm1:184; former lmx_root.lm2:1199-1205). No draft test uses a hook. |
| lmx_root_launch | not carried | dropped | REPLACED row 1: wrapper that fixes before_turn to 0 (former lmx_root.lm2:1246-1248); its work is carried by the methods named under lmx_root_launch_result. |
| lmx_root_os_cwd (win branch) | not carried | carried | Platform\buffer_size\current, win branch (platform.lm2:53-58; c._getcwd at platform.lm2:58; direct.h at platform.lm2:4). Caller: ExecutorMail\arena\create (executor_mail.lm2:28). |
| lmx_root_os_mkdir (win branch) | not carried | queued | stage-7: no draft caller. PORTING.md:334 defers it to the host log directory, which work_plan names under no stage; stage 7 (API for agents and project scripts) is the nearest. |
| lmx_root_os_mkdir (default branch) | not carried | queued | stage-7: same as the win branch (PORTING.md:334). |
| predef and include block | not carried | dropped | L2_L3 0.8 form gate: `predef:` of a hand-written header is refused in src/. U18: the form gate (docs/spec/L2_L3_CODING_INSTRUCTION.md 0.8, predef: of a hand-written header refused in src/) is not on the citable list. The module set is in lmx-dev/kernel-draft/module-ledger.json; includes sit in the modules (executor_mail.lm2:1-3, platform.lm2:3-4 and 60-64, service.lm2:1-2). |

## selfbuild/src/l2src/lmx_service.lm2 -> service.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_service_entries_data | not carried | dropped | NEVER bullet 4 (data pointer of the header buffer, former lmx_service.lm2:8 and LmxService header). Storage is the Array fields.entries (service.lm2:28-31). No caller. |
| lmx_service_entries_set_data | not carried | dropped | NEVER bullet 4 (setter of the same header field). Storage is set by Arrays\arena_item_count\resize (service.lm2:70; arrays.lm2:200). |
| lmx_service_entries_set_len | not carried | dropped | NEVER bullet 4 (header length). The count is a record field written at service.lm2:204 and 232. |
| lmx_service_entries_set_cap | not carried | dropped | NEVER bullet 4 (reserve stored in the header); REPLACED row 6: capacity is the Array length (service.lm2:60-61, 70). |
| lmx_service_reserve | changed | changed | R1: the arena, fields and entries refusals are removed; the doubling and byte-size overflow refusals stay (c: the integer contract) and so does the zero-fill (a: the collector walks Arrays to their length) (PORTING-RECONCILIATION-SITES.md, G5). Covered: capacity in the arena table as the Array length (REPLACED row 6; service.lm2:58-61, 70); header buffer gone (NEVER bullet 4; former lmx_service.lm2:85-89). Not covered: overflow refusal before doubling (service.lm2:63-68) and zero-fill (service.lm2:73), U10; INVALID returns at service.lm2:53-57, U10. |
| lmx_service_register | changed | carried | R3 restored: the reservation comes first, any failure answers invalid, and the position is checked before the move. Covered: one record per row instead of inline entries in one malloc buffer (NEVER bullet 4; service.lm2:187-193 against former lmx_service.lm2:6-7, 85); type and stride test by Message\item_to_int\is_thread (REPLACED row 3; service.lm2:174; message.lm2:148-153). Not covered: row built and reserve called after the duplicate test, reserve status passed through (service.lm2:183-199; former :164-165), U11; memmove without status (service.lm2:201-202), U11; Arena\arena_address\owns_value test in place of the home comparison (service.lm2:174), U11. |
| lmx_service_post | changed | changed | R1: a thread without mail answers missing (a: the mailbox is closed before the registration is cleared); a refused release of the letter arena answers invalid (b: missing means the arena was released) (PORTING-RECONCILIATION-SITES.md, G5). Not covered: INVALID when a letter arena release fails (service.lm2:240-241; former ignored the result, former lmx_service.lm2:209, 216, 222, 230) and a null test on the thread mail (service.lm2:261-262; former read it unchecked, :226-227), U12. |
| lmx_service_unregister | changed | changed | R3/R1: the registration test by `Arena\arena_address\owns_value` replaces the former classify; the vacated slot is cleared (a) (PORTING-RECONCILIATION-SITES.md, G5). Covered: is_thread test replaces the former type and stride test (REPLACED row 3; service.lm2:222-223; former :256-259). Not covered: the former home comparison is now Arena\arena_address\owns_value (service.lm2:222), U11; the vacated slot is cleared (service.lm2:233; former close_gap did not), U11. |
| lmx_service_release | changed | changed | NEVER bullet 4 (former freed the header-held buffer and cleared data, len and cap, former lmx_service.lm2:270-275); REPLACED row 6 (storage is an arena Array; nothing freed, service.lm2:93-94). |

## selfbuild/src/l2src/lmx_manager.lm2 -> manager.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_manager_init | changed | carried | R3 restored: init clears the owner and the cursor; a take without an owner answers 0 before the cursor moves; the step does not poll children (the poll is at the turn end); a null child answers invalid before the lane. Covered: per-manager table of seven C function pointers replaced by one group table (NEVER bullet 8; former lmx_manager.lm2:13-20; manager.lm2:8-15, 40); owner and cursor are record fields (NEVER bullet 4; manager.lm2:37-40). Not covered: init no longer clears the owner (former lmx_manager.lm2:11; manager.lm2:47-52 resets the cursor only), U13. |
| lmx_manager_bind | changed | changed | REPLACED row 3: the owner domain test (former add, lmx_manager.lm2:48-49) is now Message\item_to_int\is_thread(owner) in bind (manager.lm2:59). Rebinding refusal and cursor reset are carried (former lmx_manager.lm2:26-31; manager.lm2:61-65). Correction to review D-M2: the former also refused a different owner (former :26-27). |
| lmx_manager_add | changed | changed | REPLACED row 3: the domain test (former lmx_manager.lm2:48-49) is gone from add. The Thread test runs in binding\bind (manager.lm2:78, 59) and in Thread\item_to_ref_ThreadFields\fields (thread.lm2:18-24). |
| lmx_manager_step | changed | carried | R3 restored: init clears the owner and the cursor; a take without an owner answers 0 before the cursor moves; the step does not poll children (the poll is at the turn end); a null child answers invalid before the lane. Covered: running read is atomic (B1 item 4; thread.lm2:282-286). Not covered: poll of children before every turn (manager.lm2:126-127; former had none), U13; no null-child test before tick and turn outcome (manager.lm2:134-140; former returned INVALID at lmx_manager.lm2:105-107), U13. |

## selfbuild/src/l2src/lmx_orphan.lm2 -> orphan.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_orphan_init | changed | changed | R1: the refusal of an owner in another arena is removed; the former init had none (PORTING-RECONCILIATION-SITES.md, G5). Covered: caller-owned ledger struct becomes a kernel record (REPLACED row 6; orphan.lm2:13-21 against former lmx_orphan.lm2:7-12). Not covered: owner's arena must equal the ledger's arena (orphan.lm2:11), U14. |
| lmx_orphan_adopt | changed | changed | R3 restored: the former order and preflight codes; R7: all checks first, then the reservation of the room (members array of the owner and the registry) as the first change, no rollback; R2: full is invalid (RECONCILIATION-RULINGS.md#r7, #s39). Covered: the move, with preflight placed in Thread\child_parent\move, follows B4 item 7 (thread.lm2:252-278; orphan.lm2:67, 75); child Thread and owner read in place of the orphan message and arena parameters (REPLACED row 1; orphan.lm2:58-63); registry and manager no longer parameters (NEVER bullet 4 for the root's embedded service struct, former lmx_orphan.lm2:36). Not covered: U15 (identity test, FULL, owner_refused, order, rollback result, registry arena test, manager source). |
| lmx_orphan_reclaim | changed | changed | R3 decided: the registry comes from the thread record (CORE 0.2, review D-O12); R7: `releasable` and the other checks come before the detach (RECONCILIATION-RULINGS.md#r7). Covered: registry read from the thread record instead of the root's embedded service (NEVER bullet 4; orphan.lm2:117-119 against former :112-116). Not covered: added refusals (orphan.lm2:106-110), skipped missing mail (orphan.lm2:114-116, former refused), arena release result (orphan.lm2:126-127, former ignored), U16. |
| lmx_orphan_maintain | changed | carried | R3 restored: a null message is refused, as the former did. Covered: service and manager parameters gone (NEVER bullet 4; orphan.lm2:134 against former :127); atomic loads (B1 item 4; orphan.lm2:150). Not covered: null-message test removed (orphan.lm2:142-143), stop stamp of 1 at now 0 (thread.lm2:352-355; review D-O16), U16. |

## dev/pointer_forms/sonnet/s5/src/l2src/lmx_manager_running.lm2 -> manager_running.lm2, running_lane.lm2, running_work.lm2, manager.lm2, schedule.lm2, platform.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lane_pause (win, M:13) | not carried | carried | `Platform\ms\milliseconds` win branch (platform.lm2:19-24, `c.Sleep(ms)`, return 0); called with 1U at running_lane.lm2:57 |
| lane_start (win, M:17) | not carried | changed | R1: the added start refusals (arena zero, started or finished state, handle or callback zero) are removed where no mechanism needs them (PORTING-RECONCILIATION-SITES.md, G6). Q3. B2: `Platform\carrier_callback\start` win (platform.lm2:33-37) called from `RunningWork\item\launch` (running_work.lm2:17-32) via `RunningLane\arena_schedule\start` (running_lane.lm2:27-43); handle kept in the record (running_work.lm2:95), REPLACED header-field row |
| lane_reap (win, M:31) | not carried | changed | R6: a refused join keeps the handle and answers nonzero; a successful join of a thread that itself failed answers 0; a refused launch frees what it created (RECONCILIATION-RULINGS.md#ask-opus-s35, ASK-1b). Q1. B1 pt 4: `RunningLane\schedule\reap` reads the atomic `finished` flag (`RunningWork\item\running`, running_work.lm2:10-16; PORTING.md:330) instead of WaitForSingleObject(lane, 0); join in `Platform\carrier\join` win (platform.lm2:41-52, B2) |
| lane_join (win, M:40) | not carried | changed | R6: a refused join keeps the handle and answers nonzero; a successful join of a thread that itself failed answers 0; a refused launch frees what it created (RECONCILIATION-RULINGS.md#ask-opus-s35, ASK-1b). Q1. `RunningLane\schedule\join` (running_lane.lm2:14-22) -> `RunningWork\item\join` (running_work.lm2:33-53) -> `Platform\carrier\join` win (platform.lm2:41-52, B2) |
| lane_pause (posix, M:51) | changed | carried | R3 restored: one nanosleep without a retry, result 0; zero milliseconds yields once on both branches (the former header: zero yields once). Q2. nanosleep moved to `Platform\ms\milliseconds` default (platform.lm2:84-97, B2); EINTR retry (92-96) and return 1 (94) are not in the former |
| lane_start (posix, M:71) | changed | changed | R1: the added start refusals (arena zero, started or finished state, handle or callback zero) are removed where no mechanism needs them (PORTING-RECONCILIATION-SITES.md, G6). Q3. Lane record allocated in the arena (running_work.lm2:74, 84-97) replaces the calloc'd LmxPosixLane: REPLACED header-field row; mutex init dropped: B1 pt 4; launch in `Platform\carrier_callback\start` default (platform.lm2:106-108, B2); checks at running_lane.lm2:29 and running_work.lm2:72 open |
| lane_reap (posix, M:101) | changed | changed | R6: a refused join keeps the handle and answers nonzero; a successful join of a thread that itself failed answers 0; a refused launch frees what it created (RECONCILIATION-RULINGS.md#ask-opus-s35, ASK-1b). Q1. Mutex read of `finished` replaced by the atomic flag (running_work.lm2:16): B1 pt 4; join in `Platform\carrier\join` default (platform.lm2:112-114, B2) |
| lane_join (posix, M:118) | changed | changed | R6: a refused join keeps the handle and answers nonzero; a successful join of a thread that itself failed answers 0; a refused launch frees what it created (RECONCILIATION-RULINGS.md#ask-opus-s35, ASK-1b). Q1 (null-slot OK at running_lane.lm2:16-17 also open). Mutex destroy dropped: B1 pt 4; pthread_join in `Platform\carrier\join` default (platform.lm2:112-114, B2) |
| body (M:133) | changed | changed | R3 decided: one entry mechanism for lanes and works (RECONCILIATION-RULINGS.md#ask-opus-s35, ASK-8). Q4. Function-to-method: `RunningLane\payload\begin` (running_lane.lm2:47-59), entered as the callback bridge `RunningWork\payload\begin` (running_work.lm2:107-118): REPLACED function row; pause via `Platform\ms\milliseconds` (running_lane.lm2:57, B2). Result value open |
| init (M:149) | changed | carried | R3 restored: see `lmx_manager_init`, `lmx_manager_take`, `lmx_manager_step`. Q5. `RunningManager\item_to_int\init` (manager_running.lm2:13-18) sets the API table (17) and calls `Manager\item_to_int\init` (manager.lm2:47-52), which resets only the cursor; owner set at creation (manager.lm2:38): REPLACED header-field row |
| add (M:165) | changed | changed | NEVER bullet "A type told by an address range" (former `lmx_domain_type`, lmx_implements.lm2:46-48) and REPLACED row "A type told by the address of a record or by its pool": `Arena\arena_address\owns_value` and `Message\item_to_int\is_thread(owner)` at `Schedule\arena_owner_limit\create` (schedule.lm2:14); parent type test at `Manager\item_owner\bind` (manager.lm2:59) replaces the C parameter type `c.LmxThread@` (former lmx_manager.lm2:23). Forwarding: `RunningManager\item_schedule\add` (manager_running.lm2:38-39) -> `Manager\item_schedule\add` (manager.lm2:71-80) |
| take (M:180) | changed | carried | R3 restored: see `lmx_manager_init`, `lmx_manager_take`, `lmx_manager_step`. Q8. `Manager\item_to_ref_lmx\take` (manager.lm2:94-107) resets the cursor for an unbound manager (100-102); former `lmx_manager_take` returned 0 without touching it (former lmx_manager.lm2:74-75). Forwarder: `RunningManager\item_to_ref_lmx\take` (manager_running.lm2:45-46) |
| step (M:189) | changed | carried | R3 restored: see `lmx_manager_init`, `lmx_manager_take`, `lmx_manager_step`. Q9. `RunningManager\item_now\step` (manager_running.lm2:56-75) polls the owner's children with `now` before the lanes (61-62); lane start and reap order as former |
| close (M:226) | changed | changed | R6/R8: the close passes over the children one by one and resumes; the order of the boundary stays (RECONCILIATION-RULINGS.md#r8). Q1. `RunningManager\item_to_int\close` (manager_running.lm2:19-33): join failure returns INVALID before the cursor reset (29-32) |

## dev/pointer_forms/sonnet/s5/src/l2src/lmx_manager_running_lane.lm2 -> running_lane.lm2, running_work.lm2, platform.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lane_ended (win, L:9) | not carried | changed | B1 pt 4: `WaitForSingleObject(lane, 0)` replaced by the atomic `finished` flag (`RunningWork\item\running`, running_work.lm2:10-16; PORTING.md:330); invalid record read as not running (running_work.lm2:11-12): record accessor |
| pause_ms (win, L:16) | not carried | carried | `Platform\ms\milliseconds` win branch (platform.lm2:19-24, `c.Sleep(ms)`) |
| thread_start (win, L:20) | not carried | changed | R1: the added start refusals (arena zero, started or finished state, handle or callback zero) are removed where no mechanism needs them (PORTING-RECONCILIATION-SITES.md, G6). Q3. Entry `c.lmx_mgr_work_entry` becomes the method `RunningWork\payload\begin` through `sys\c\callback(bridge; item)` (running_work.lm2:91): REPLACED function row; CreateThread in `Platform\carrier_callback\start` win (platform.lm2:33-37, B2); open checks at running_work.lm2:72 |
| thread_running (win, L:23) | not carried | changed | B1 pt 4: `WaitForSingleObject(handle, 0) = WAIT_TIMEOUT` replaced by the atomic `finished` flag (running_work.lm2:10-16; PORTING.md:330); REPLACED record accessor (running_work.lm2:11-15) |
| thread_join (win, L:30) | not carried | changed | R6: a refused join keeps the handle and answers nonzero; a successful join of a thread that itself failed answers 0; a refused launch frees what it created (RECONCILIATION-RULINGS.md#ask-opus-s35, ASK-1b). Q1. `RunningWork\item\join` (running_work.lm2:33-53) -> `Platform\carrier\join` win (platform.lm2:41-52, B2) |
| thread_id (win, L:37) | not carried | carried | `Platform\size_t\id` win branch (platform.lm2:6-9, `c.GetCurrentThreadId()`); used by post.lm2:150, 170 |
| lane_ended (posix, L:43) | changed | changed | B1 pt 4: mutex read of `finished` replaced by the atomic flag (running_work.lm2:16); REPLACED record accessor (running_work.lm2:11-15); `RunningLane\schedule\ended` (running_lane.lm2:5-9) |
| pause_ms (posix, L:54) | changed | carried | R3 restored: one nanosleep without a retry, result 0; zero milliseconds yields once on both branches (the former header: zero yields once). Q2. `Platform\ms\milliseconds` default (platform.lm2:84-97): zero-millisecond yield (85-86), EINTR retry (92-96) and return 1 (94) are open; the move itself is B2 |
| thread_start (posix, L:74) | changed | changed | R1: the added start refusals (arena zero, started or finished state, handle or callback zero) are removed where no mechanism needs them (PORTING-RECONCILIATION-SITES.md, G6). Q3. `RunningWork\item\launch` (running_work.lm2:17-32) -> `Platform\carrier_callback\start` default (platform.lm2:106-108, `c.lmx_callback_posix`); entry method and arena record as in the win row (running_work.lm2:71-97) |
| thread_running (posix, L:91) | changed | changed | B1 pt 4: mutex read replaced by `c.__atomic_load_n` acquire (running_work.lm2:16); REPLACED record accessor (running_work.lm2:11-15) |
| thread_join (posix, L:103) | changed | changed | R6: a refused join keeps the handle and answers nonzero; a successful join of a thread that itself failed answers 0; a refused launch frees what it created (RECONCILIATION-RULINGS.md#ask-opus-s35, ASK-1b). Q1. Mutex dropped and box released: B1 pt 4 and REPLACED (running_work.lm2:48-52); pthread_join in `Platform\carrier\join` default (platform.lm2:112-114, B2) |

## selfbuild/src/l2src/lmx_schedule.lm2 -> schedule.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_schedule_init (S:4-14) | changed | changed | R3 decided: a schedule record lives in its thread's arena, which is its band; there is no band 0 and the explicit `arena = 0` test is removed (RECONCILIATION-RULINGS.md#ask-opus-s35). Q6, Q7. REPLACED header-field row: in-place slot becomes an arena record (`Schedule\arena_owner_limit\create`, schedule.lm2:11-28); owner test is NEVER address-range row plus REPLACED TypeRef row (schedule.lm2:14). Open: arena-0 refusal (schedule.lm2:12) and null-record refusal (12-18, 27) |

## selfbuild/src/l2src/lmx_turn.lm2 -> turn.lm2, thread.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_turn_outcome (T:8-15) | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. Q10. `Turn\item\successful` (turn.lm2:5-11): atomic flag reads are B1 pt 4; the encoding -1 / 0 / 1 has no listed rule |
| lmx_turn_cycle_reading (T:17-18) | not carried | dropped | R5 (Opus ruling, RECONCILIATION-RULINGS.md#r5): no caller in the draft, and the only former callers are tests of the stopped line. Q11. No draft caller: `Turn\item_now_body_status\finish` takes `now` directly (turn.lm2:14, 17) |
| lmx_turn_end (T:20-21) | not carried | dropped | R5 (Opus ruling, RECONCILIATION-RULINGS.md#r5): no caller in the draft, and the only former callers are tests of the stopped line. Q12. Not in the draft. Former callers are sandbox selftests only (dev/l2src_sandbox/tests: lmx_app_poll_stale, lmx_app_reroot_forbidden, lmx_child, lmx_poll); none in selfbuild/src |
| lmx_turn_end_status (T:26-102) | changed | changed | R7: `Turn\item_now_body_status\finish` checks the publication or the discard before the post box changes; the boundary order stays (RECONCILIATION-RULINGS.md#r7, #r8). Q13, Q14, Q15, Q16. `Turn\item_now_body_status\finish` (turn.lm2:17-54). Atomic stores (40, 45-46) are B1 pt 4 (T-D9). Arena source equal: `Thread\item_to_ref_KernelArena\arena` (thread.lm2:71-78) returns the slot arena or 0, as former T:54-58 |

## selfbuild/src/l2src/lmx_thread.lm2 (TLS cell) -> thread_tls.lm2, thread.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| TLS cell `lmx_thread_current_slot` (LmxThread@, zero; declared at build.lm2:1918) | changed | changed | REPLACED row "A declaration printed as text by the build tool": `tls:` group and `sys\c\tls:` receiver (thread_tls.lm2:1-3). Z7 (CORE §7: equal prefix addresses do not make a Message a Thread; the draft test is `Message\item_to_int\is_thread` in `Thread\item_to_ref_ThreadFields\fields`, thread.lm2:21-24; the cell gets only what `Thread\item_to_int\enter` accepted, thread.lm2:287-300). Restore writes are Q28, not this row |

## selfbuild/src/l2src/lmx_thread.lm2 (thread_mail items) -> thread_mail.lm2, thread.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_thread_mail_api (LT:145-149) | changed | carried | R3 restored: `mail_api` is bound at the creation of the thread, not at bind. Q24. REPLACED header-field row: table pointer stored in the record field (`\fields\mail_api := @ThreadMail\API`, thread.lm2:148, in `Thread\arena_item_graph_mail_schedule_view\bind`); `ThreadMail\API` DATA group (thread_mail.lm2:7-11) |
| lmx_thread_mail_accept (LT:498-502) | changed | changed | R1: the model and admit refusals are removed; `arena = 0` stays only on the inbox lane (a) (PORTING-RECONCILIATION-SITES.md, G6). Q25. `ThreadMail\arena_item_target_donor_queue\accept` (thread_mail.lm2:19-30). Inbox target and donor: Z7 (CORE §7: "An inbox item carries its target and donor arena together"); inbox/outbox split: Z7 (outbox stays distinct). Outbox donor refusal (27-28) open |
| lmx_thread_mail_take (LT:504-511) | changed | changed | Z7 (CORE §7: owner-local staging/outbox "remain distinct from the inbox monitor"): `ThreadMail\item_queue_to_ref_lmx\take` (thread_mail.lm2:35-47). Arena source equal: `Thread\item_to_ref_KernelArena\arena` (thread.lm2:71-78) gives the slot arena or 0 as LT:507-510. Other queues -> 0 (thread_mail.lm2:47) belongs to the A1 post row |
| lmx_walk_mail_take (PRIM, LT:1045-1059) | changed (A9) / moved (A1) | changed | A9's count stands: the body is `ThreadMail\item\take`, the current Thread is passed in and the former PRIM argument checks are gone. Q26. A1 and A9 disagree on this item (review line 473). Body now `ThreadMail\item\take` (thread_mail.lm2:70-78) |
| lmx_walk_receive_if (PRIM, LT:1065-1133) | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. Q27. Predicate: NEVER bullet "A type told by an address range" (former `lmx_range_classify`) and REPLACED TypeRef row (`Records\value\type_of`, `Types\arena_to_ref_lmx\structure(arena)`, thread_mail.lm2:113-115). Admission injected (79-84, 119). Status changes open (96-97, 103-104, 120-122) |

## selfbuild/src/l2src/lmx_settle.lm2 -> settle.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_settle_ready (S:9-14) | changed | changed | B1 pt 4: `Settle\item\ready` (settle.lm2:9-13) reads the flags with relaxed atomic loads; the Thread and its Message prefix are one record (PORTING.md:134) |
| lmx_settle_close_one_level (S:16-78) | changed | changed | R1/R7/R8: the added refusals are removed; the pair operation checks every later step before its first change and closes the mail first; the pass over children is resumable per child (RECONCILIATION-RULINGS.md#r7, PORTING-RECONCILIATION-SITES.md, G6). Q17. Covered: B1 pt 4 (`handoff_ready` atomic store, settle.lm2:43); B2 (`Platform\ms\milliseconds(1U)`, settle.lm2:56); REPLACED argument row (service and manager no longer passed, settle.lm2:41, 47-50). Open: arena refusal (settle.lm2:23-24) and orphan resets (37-39) |
| lmx_settle_one (S:80-152) | changed | changed | R1/R7/R8: the added refusals are removed; the pair operation checks every later step before its first change and closes the mail first; the pass over children is resumable per child (RECONCILIATION-RULINGS.md#r7, PORTING-RECONCILIATION-SITES.md, G6). Q18. `Settle\parent_parent_arena_child_now\one` (settle.lm2:64-113): added entry checks (71), result ownership check (74), lane join (79-80), mail skip (89-91), child's own service registry (92-93), restores after release or handoff failure (100-112). Covered: REPLACED argument row; close deadline read `Thread\item_to_size_t\read` (settle.lm2:85; thread.lm2:325-329) |
| lmx_settle_children (S:154-189) | changed | changed | R1/R7/R8: the added refusals are removed; the pair operation checks every later step before its first change and closes the mail first; the pass over children is resumable per child (RECONCILIATION-RULINGS.md#r7, PORTING-RECONCILIATION-SITES.md, G6). Q19. `Settle\item_arena_now\children` (settle.lm2:119-144): unused manager parameter dropped (REPLACED argument row); poll result check (125-126) open |
| LMX_SETTLE_CLOSED = 3 (header 54) | not carried | dropped | R5 (Opus ruling, RECONCILIATION-RULINGS.md#r5): no caller in the draft, and the only former callers are tests of the stopped line. Q20. Not in settle.lm2:3-5 (ok, invalid, deferred only) |
| LMX_SETTLE_LIVED = 4 (header 58) | not carried | dropped | R5 (Opus ruling, RECONCILIATION-RULINGS.md#r5): no caller in the draft, and the only former callers are tests of the stopped line. Q20. Not in settle.lm2:3-5 |
| prototypes of the four functions (header 64-82) | not carried | dropped | REPLACED row "A declaration printed as text by the build tool": the four functions are LMX groups (settle.lm2:9, 19, 64, 119); no C prototype is printed |

## dev/pointer_forms/sonnet/s5/src/l2src/lmx_process_deadline.lm2 -> process_deadline.lm2, layout.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_process_deadline_arm (PD:7-8) | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. Q21. `ProcessDeadline\arena_deadline\arm` (process_deadline.lm2:9-44). Covered: B2 (`Platform\ref\create` at 27; `Platform\carrier_callback\start` at 37); B1 pt 4 (`signaled` flag, 23); REPLACED caller record -> arena item (16-24). Open: return item not int, arena-ready test (10), wait_ms not reset on failure (38-42) |
| lmx_process_deadline_disarm (PD:10-11) | changed | carried | R2/R3: disarm has no refusal; an unarmed deadline is done, 0, and the close does not check the result. Q1, Q22. `ProcessDeadline\item\disarm` (process_deadline.lm2:48-69): release store of `signaled` (60) is B1 pt 4; join failure return (61-62) is Q1; null, storage and length returns (49-59) are Q22 |
| lmx_process_deadline_body (PD:13-14) | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. Q22, Q23. `ProcessDeadline\payload\watch` (process_deadline.lm2:80-98): wait on the atomic word with a 10 ms pause (86-95; B1 pt 4, B2); payload return (82-83) is Q22; fatal path `ProcessDeadline\int\expire` (72-76) is Q23 |
| struct LmxProcessDeadline (header 29-34) | changed | changed | B1 pt 4: mutex and condition not carried, event replaced by the atomic `signaled` (layout.lm2:248-253 has thread, callback, wait_ms, signaled, armed); REPLACED header-field row: caller record -> arena item (process_deadline.lm2:16-24) |

## dev/pointer_forms/sonnet/s5/src/l2src/lmx_platform.lm2 (clock and deadline items) -> platform.lm2, process_deadline.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |
| lmx_platform_clock_read (win, PL:13-15) | not carried | carried | `Platform\uint64_t\read` win branch (platform.lm2:15-18, `c.GetTickCount64()`); used by clock.lm2:5, 9, 13 (wide, ticks, word) |
| lmx_platform_deadline_start (PL:101-104) | changed | changed | B2: `Platform\carrier_callback\start` default (platform.lm2:106-108, `c.lmx_callback_posix`). REPLACED function row: the start is a callback of `ProcessDeadline\payload\watch` (process_deadline.lm2:30-37) |
| lmx_platform_deadline_arm (win, PL:16-46) | not carried | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. Q21. B1 pt 4: CreateEventW event dropped (no event field, layout.lm2:248-253); B2: CreateThread in `Platform\carrier_callback\start` win (platform.lm2:33-37); arm logic open as in the posix row |
| lmx_platform_deadline_arm (posix, PL:105-165) | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. Q21. Same as the process_deadline arm row |
| lmx_platform_deadline_disarm (win, PL:47-60) | not carried | carried | R2/R3: disarm has no refusal; an unarmed deadline is done, 0, and the close does not check the result. Q1, Q22. B1 pt 4: SetEvent and WaitForSingleObject dropped; release store at process_deadline.lm2:60 |
| lmx_platform_deadline_disarm (posix, PL:166-186) | changed | carried | R2/R3: disarm has no refusal; an unarmed deadline is done, 0, and the close does not check the result. Q1, Q22. Same as the process_deadline disarm row |
| lmx_platform_deadline_body (win, PL:61-76) | not carried | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. Q22, Q23. B1 pt 4: event wait replaced by the atomic loop (process_deadline.lm2:86-95) |
| lmx_platform_deadline_body (posix, PL:187-223) | changed | changed | R2 (Opus ruling, design/plan-first-item/RECONCILIATION-RULINGS.md#r2): 0 done, nonzero refusal, a refusal kind is a named value only where a caller tells kinds apart; when a later stage brings such a caller (for example memory exhaustion reported to the program) that kind returns as a named value. Q22, Q23. Same as the process_deadline body row |
| fatal message (win PL:72; posix PL:202, PL:219) | changed | changed | R3 decided: the texts and the flush stay as the draft wrote them (PORTING-RECONCILIATION-SITES.md, G6). Q23. Text identical at process_deadline.lm2:73 |

## dev/pointer_forms/sonnet/s5/src/l2src/lmx_clock.lm2 -> clock.lm2

| прежний пункт | статус в обзоре | расположение | где / правило / этап и причина |
| --- | --- | --- | --- |

