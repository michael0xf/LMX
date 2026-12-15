# Сверка Г: решения по местам (R1, R3, R6)

Приложение к [PORTING-RECONCILIATION.md](PORTING-RECONCILIATION.md). Решения Opus по классам —
[RECONCILIATION-RULINGS.md](../../design/plan-first-item/RECONCILIATION-RULINGS.md) (`292105c75`): R1 — ядро не добавляет
защитных проверок; остаётся проверка, если (a) от неё зависит механизм, (b) это исход протокола, по которому вызывающий выбирает
путь, (c) её требует записанный договор; R3 — прежнее поведение восстанавливается, если изменения не требует норма или решённое
правило; R6 — отказ ничего не меняет и возвращает не 0.

Каждая таблица — решения Haiku-читателя по одному месту, проверенные Sonnet при применении; номера строк — HEAD `292105c75`
(до применения). Решения: `REMOVED` — защитная проверка убрана; `KEPT (a|b|c)` — оставлена по причине; `RESTORED` — прежнее
поведение возвращено; `CHANGED-KEPT` — изменение держится нормой или решённым правилом; `FIXED` — частичный прогресс при отказе
исправлен; `ASK-OPUS` — восстановление выглядит неверным, место не изменено, решает Opus; `NEEDS` — правка в файле другого читателя.

## G1: post, deliver (mail test)


Base: HEAD 292105c75. The three owned files were unchanged since the first review (a081b94ba). Line numbers below are HEAD line numbers. Edited copies: kernel/post.lm2, kernel/deliver.lm2 and tests/mail.lm2 in this folder. thread_mail.lm2 is not written (G6); its sites are in the NEEDS section.

file:line | class | decision | reason

### kernel/post.lm2

post.lm2:63 (arena = 0 or fields = 0) | R1 | KEPT (a) | Inherited from former lmx_post_init `if arena = 0 or box = 0` (lmx_post.lm2:283); the arena and the box are the operands of the ring and of the private arena.
post.lm2:63 (\fields\inbox != 0 or \fields\inbox_arena != 0, already open) | R1 | REMOVED | Opening an open box is the caller breaking the open condition; the former init had no such test. No test asserts it.
post.lm2:83 (arena = 0 in close) | R1 | REMOVED | Close no longer uses the arena (the node pool that needed it is gone); the former close tested only box = 0.
post.lm2:83-84 (fields = 0 in close) | R1 | KEPT (a) | Inherited: former close `if box = 0` → INVALID; fields is the reference of the box.
post.lm2:150-152 (self = 0U, thread id) | R1 | KEPT (a) | Zero is the "no owner" word: monitor_owner is stored 0U at open (line 42) and at the last leave (line 176). With self = 0 an unowned box takes the reentrant branch and skips the lock. The former comment promised a nonzero id; the draft enforces it. Zero means none, so (a).
post.lm2:153-155 (monitor depth = (size_t) -1 → FULL) | R1 | REMOVED | The former increment was unchecked (lmx_post.lm2:119). A wrap after 2^64 nested entries is not a protocol outcome the caller acts on.
post.lm2:188 (arena = 0 in grow) | R1 | REMOVED | The private arena is set whenever the ring is; grow runs only after transfer.accept has checked the ring (post.lm2:245). The former grow had no arena.
post.lm2:188 (\fields\inbox_count > old\length) | R1 | REMOVED | A mailbox invariant, not a caller condition. The former grow checked no count against the length.
post.lm2:188 (old = 0 or old\storage = 0 or old\length = 0U) | R1 | RESTORED | Former grow (lmx_post.lm2:222): `box\inbox_count != 0U and (slots = 0 or capacity = 0U)` → INVALID. The line is now that test, count first. A test would need a zero-length ring, which open never creates; no test added.
post.lm2:222 (arena = 0 in admission check) | R1 | REMOVED | Former lmx_post_admits passes the arena unchecked to lmx_domain_kind (lmx_post.lm2:252-260).
post.lm2:222 (target = 0) | R1 | KEPT (b) | Former lmx_post_admits `if target = 0` → REFUSED (lmx_post.lm2:252-255); Post\status\refused is a protocol outcome the caller acts on.
post.lm2:222 (Arena\arena_address\owns_value(arena; target) = 0) | R1 | KEPT (a) | It replaces the former range test: lmx_domain_kind = lmx_range_classify (lmx_implements.lm2:41-42) refused any address outside the arena's ranges. Admitting a letter from an arena that does not own it is the same condition as ExecutorMail\arena_sender_payload\create (payload belongs to the arena).
post.lm2:234 (arena = 0 or box = 0 or target = 0 in transfer.accept) | R1 | KEPT (a) | Inherited from former lmx_post_accept_transfer `if arena = 0 or box = 0 or target = 0` (lmx_post.lm2:422); the arena and box are the operands of the admission and of the slot write. Note for R2/R3, not this round: a plain inbox accept with target 0 gave REFUSED through lmx_post_accept (admits); transfer.accept now gives INVALID for it.
post.lm2:301-302 (staged_count = (size_t) -1 → FULL) | R1 | REMOVED | The former staged increment was unchecked (lmx_post.lm2:407). A 2^64 wrap is not a room condition the caller acts on. No test asserts it.
post.lm2:391-392 (outbox_count + staged_count overflow → FULL) | R1 | REMOVED | The former publish added the counts unchecked (lmx_post.lm2 publish). The test that asserted only this refusal is removed from tests/mail.lm2 (code 37).
post.lm2:491 (cursor length in cursor_value.next) | R1 | REMOVED | The argument is a cursor of type @c.lmx; a foreign record is the caller breaking the call condition. Typed arguments are checked by the interpreter and L3, not by compiled L2 (semantics 9.3.2; B4 point 6). See ASK-OPUS A3.
post.lm2:491 (cursor = 0 in cursor_value.next) | R1 | KEPT (a) | Inherited: former cursor_next `if cur = 0` → return 0 (lmx_post.lm2:705-735); zero means no cursor, so no next item.
post.lm2:518 (cursor length in cursor_owned.take) | R1 | REMOVED | Same as post.lm2:491.
post.lm2:518 (cursor = 0 in cursor_owned.take) | R1 | KEPT (a) | Inherited: former cursor_take `if cur = 0` → return 0 (lmx_post.lm2:738-745); zero means no cursor.
post.lm2:572-573 (cursor length in cursor_state.close) | R1 | REMOVED | Same as post.lm2:491.
post.lm2:572 (cursor = 0 → invalid in cursor_state.close) | R1 | RESTORED | Former cursor_close is a no-op on NULL (lmx_post.lm2:815-817). The method now returns status ok for NULL. tests/mail.lm2 code 55 asserts this; it fails on the draft (invalid).
post.lm2:671-672 (cursor length in cursor_relay.send; NOT in the U1 list) | R1 | REMOVED | Same class as post.lm2:491. Not judged here, lead to assign: post.lm2:671 (cursor = 0 → invalid), 673-675 (open, has_current and box state checks), and the monitor_pair and relay.send guards (HEAD 580-663). These are new-only code.
post.lm2:81-119 (close: partial progress; U3) | R6 | FIXED | Close released the donors one by one with no check first; a failing release left earlier entries cleared and the inbox still set. Now: the fields and the inbox structure are checked, the mailbox monitor is entered, every donor and the private arena are checked with Ownership\arena\preflight (no mutation), and only then the release loop runs, which cannot fail. A refused check leaves the box unchanged and returns invalid. Needs ownership.lm2 (NEEDS N1). Test: tests/mail.lm2 closing, code 46 (two entries, the second donor refused; the count must stay 2; the old close gave 1).
post.lm2:81-119 (close holds the monitor; U4) | R6 | FIXED | Close takes the same monitor as accept and take (the monitor is the only lock); monitor\leave is called before every return. The inbox needs no quiescence precondition any more. The outbox and staged lanes are owner-local (CORE §7) and the owner closes its own mailbox, so the former quiescence comment is not carried. Test: tests/mail.lm2 closing (codes 41-49).
post.lm2:108-110 (close reset of monitor_owner, monitor_depth, monitor_held) | R6 | FIXED | Removed: close now holds the monitor, so the reset would break the leave. monitor\leave releases the monitor (owner and held words are cleared at depth 0, lines 176-177).

### kernel/deliver.lm2

deliver.lm2:29-30, 34-38 (cycle guard in Deliver\postman_destination_to_ref_lmx\child) | R1 | REMOVED | The walk is restored to the former loop (lmx_deliver.lm1:12-16). A cycle in the parent chain is excluded by the adoption contract (CORE §7 "a refused adoption preserves the hierarchy"; Thread\arena_parent_child\add runs Reparent\child_proposed\preflight, thread.lm2:232-247), so the walk needs no guard. No test asserts it.
deliver.lm2:56-57 (Message\item_to_int\is_thread guards in Deliver\postman_destination_to_int\step) | R1 | REMOVED | The former guard checked 0 only (lmx_deliver.lm1:28-29).
deliver.lm2:56-57 (postman = 0 or destination = 0 → invalid) | R1 | RESTORED | The former null test (lmx_deliver.lm1:28-29). For 0 the draft's is_thread test gave the same INVALID, so no test distinguishes it; no test added.
deliver.lm2:76-77 (arena != Thread\item_to_ref_KernelArena\arena(next) → invalid in Deliver\arena_postman_letter_destination_donor\send) | R1 | REMOVED | The former hop passes the caller's arena straight to the accept (lmx_deliver.lm1:39-72); the schedule slot is not a condition the accept needs. Deliver\arena_postman_letter_destination_donor\send has no caller or test (the gap is queued stage-5 in the first review).

### tests/mail.lm2

mail.lm2 code 37 (publish with outbox_count = (size_t) -1 must give FULL) | R1 | REMOVED | Asserted only the publish overflow guard removed at post.lm2:391-392. The block is removed; codes 38-40 are unchanged.
mail.lm2 closing (codes 41-49, new) | R6 | FIXED | Tests the refused close: a letter with a releasable donor and a letter whose donor is a child arena under a parent (Ownership refuses that release). The refused close must keep both entries (46). After the parent link is removed, the close succeeds and releases the donor arenas (48, 49). Fails on the draft (count 1 at 46).
mail.lm2 selection, code 55 (new) | R3-class restore | RESTORED | Post\cursor_to_int\close(0) must return ok (former no-op). Fails on the draft.

### NEEDS (other files)

NEEDS kernel/ownership.lm2 (N1): in group `arena` add a method `preflight:` with the DATA of `release` (`@c.KernelArena: arena`, `return: int`). Its body holds the refusal checks of `release` (HEAD lines 164-186) with no mutation: arena = 0 → status ok; the root-thread refusals (schedule lane, parent, prepared, children, state turn); the execution_roots refusal; valid_chain() = 0 → status invalid; then `return: status\ok`. `release` then starts with `if: preflight() != status\ok` and `return: preflight()`, followed by `Arena\arena\release(arena)` and `return: status\ok`. post.lm2 close calls `Ownership\arena\preflight(...)`; the copy does not translate until this edit is applied, because the method is not in the tree now.

NEEDS kernel/thread_mail.lm2 (G6; what I would do, not written here):
- thread_mail.lm2:27-28 (incoming.accept outbox: donor != 0 and donor != arena → REFUSED) | R1 | REMOVED. The former outbox path had no donor (lmx_thread.lm2 mail accept); outgoing.stage ignores the donor, so the refusal only refuses a caller.
- thread_mail.lm2:40-41 (outgoing.take: `arena = 0 → return 0`) | R1 | REMOVED for the arena value; the former no-schedule-slot return stays. Thread\item_to_ref_KernelArena\arena returns 0 both for a missing slot (thread.lm2:71-79) and for a slot whose arena is 0. The former test is `if t\slot = 0 → return 0` (lmx_thread.lm2:507-508). G6 should test the schedule slot itself, then call receive.take with a possibly 0 arena: receive.take already refuses a donor-bearing letter when arena = 0 (post.lm2:336), as the former did.
- thread_mail.lm2:96-97 (`arena = 0 or model = 0 or admit = 0` → invalid in receiving.select) | R1 | REMOVED for `admit = 0` only. `arena = 0 or model = 0` is inherited (lmx_thread.lm2:1086-1087) and stays. `result = 0` at 93-94 is the inherited out-pointer test (lmx_thread.lm2:1081-1082) and stays.
- thread_mail.lm2:112 (`graph != 0 and graph\length > payload\position`) | R1 | KEPT (a). The former lmx_arena_ref_value returned 0 for a record too short for the position, and graph = 0 means no letter. No change needed.

### ASK-OPUS

A1: R6 says "every operation that changes the box holds the monitor". post.lm2 publish (box\publish), discard and outgoing.stage change only the owner's outbox and staged lanes and take no monitor, as CORE §7 requires ("owner-local staging/outbox … remain distinct from the inbox monitor"). I did not change them. Does R6 mean the inbox only?
A2: Two inbox entries may carry the same donor arena. close then releases that arena twice; the preflight passes for both. The former close had the same defect. Should a donor be exclusive to one inbox entry, or should close skip a donor already released? Not changed.
A3: The cursor parameters are declared `@c.lmx`, so a foreign record reaches the cast at post.lm2:491, 518, 572 and 671 now that the length guards are removed. Should the cursor parameters carry the cursor type, so that the typed declaration (checked by the interpreter, 9.3.2) replaces the guard?


## G2: collection (memory test)


kernel/collection.lm2:31-33 | R2 | CHANGED-KEPT (R2 accepted) | a failed mark returns 1 and skips the sweep; result values stay 0 done, nonzero refused; no code change.
kernel/collection.lm2:276-290 | R2 | CHANGED-KEPT (R2 accepted) | roots\mark returns 1 at its first failure; the status accumulator is not carried; no code change.
kernel/collection.lm2:299-301 | R2 | CHANGED-KEPT (R2 accepted) | a failed inbox snapshot returns 1 (former INVALID); no code change.
kernel/collection.lm2:485,488 | R2 | CHANGED-KEPT (R2 accepted) | state\finish returns 1 from the weak fixpoint before any change to the arena, so R6 holds; no code change.
dev/pointer_forms/sonnet/s5/src/l2src/lmx_gc_graph.lm2:29-33 (former lmx_gc_note) | R2 | CHANGED-KEPT (R2 accepted) | not carried: the draft has no site, every failure is the value 1.
kernel/collection.lm2:18-19 | R3 item 2 (thread 0) | ASK-OPUS | Restoring the refusal of 0 makes any collection of a Message that is not a Thread impossible, against CORE §7 (collection follows the live graph and Message/Thread state); the six HEAD calls with 0 (tests/memory.lm2 161, 254, 271, 279, 281; tests/ownership.lm2 240) would fail, and the root set already reads the arena's own roots\thread (collection.lm2 291), so the argument is only an extra root.
kernel/collection.lm2:20-22 | R3 item 2 (per-pass scratch arena) | CHANGED-KEPT (CORE §0.2 bullet "Code links, reset generations and invalidation of native code after an edit") | the former stamped each chunk with the pass generation (lmx_arena.h.lm1 118-123); KernelChunk has no mark field (layout.lm2 61-65) and the stamp is banned, so the per-pass sets are typed records in a scratch arena that the sweep never touches.
kernel/collection.lm2:412 | R3 item 5 (declarations, shallow) | ASK-OPUS | Deep marking would queue the interior slot address that a declaration row holds (names.lm2 structure_slot register writes it), and record\shallow would read the word before that address as a record prefix and refuse it as partial in the ordinary case (collection.lm2 183-196); the former deep mark applied to LmxSourceName.place_callable (dev/pointer_forms/sonnet/s5/src/l2src/lmx_gc_graph.lm2:389), which the draft has no field for.
kernel/collection.lm2:25 | R6 | FIXED | the scratch release on the scratch_owner exit is now the unchecked Arena\arena\release; the checked Ownership release refuses on roots copied from the canonical root (types.lm2 264-267), and a refusal here would leak the pass's scratch arena while returning 1.
kernel/collection.lm2:29 | R6 | FIXED | the same change on the state-creation exit.
kernel/collection.lm2:34-35 | R6 (item 4) | FIXED | A failed release after a completed sweep is not a refusal of the collection: the sweep has already freed the unreachable chunks, so a nonzero return would report a refused operation that changed the arena, which R6 forbids. The scratch is the pass's own arena, so its release is unconditional and the pass returns the sweep result.
tests/memory.lm2:282 (insert after; copy lines 283-292) | R6 | FIXED (test added) | A token retained on the canonical arena is copied into each scratch root (types.lm2 264-267), so the checked release refused after the sweep and collect returned 1; the new case expects 0 and releases the token. It returns 58 without the fix. Codes 56-59 are new and unique in the file.

### Counts
REMOVED 0 | KEPT 0 | RESTORED 0 | CHANGED-KEPT 6 | FIXED 4 | ASK-OPUS 2 | NEEDS 0


## G3: reparent, ownership, checkpoint, child (ownership test)

# G3 round 2 decisions

Copies are under this folder at the same relative paths. Line numbers are the edited copies unless marked HEAD (HEAD = 292105c75; the owned kernel files are unchanged since a081b94ba). Reason letters: (a) mechanism depends on it, including null means none; (b) protocol outcome the caller acts on; (c) written contract (CONTRACTS-B, CORE §7, PORTING.md, the integer contract).

kernel/reparent.lm2:43 | R1 | KEPT (a|c) | null arenas are dereferenced by the canonical lookup; canonical mismatch is CONTRACTS-B.md#b1-gate consequence 2 (one L3 context shares TypeRefs).
kernel/reparent.lm2:45-50 | R1 | KEPT (former) | former 450-458 refused a moved thread that is an ancestor of the new parent.
kernel/reparent.lm2 (HEAD 46-47, 52-56, cycle guard) | R1 | REMOVED | protective only: adoption checks ancestry before every parent link, so a parent cycle cannot be built; the former walk had no cycle guard.
kernel/reparent.lm2:309 | R1 (R2 value) | KEPT (former) | former 497-499 refused a NULL child (NOMEM); now invalid, value accepted by R2.
kernel/reparent.lm2 (HEAD 307, parent link test) | R1 | REMOVED | protective invariant; the children collection is the membership.
kernel/reparent.lm2 (HEAD 307, search\contains refusal) | R3 | RESTORED | former 472-473 silently skipped an already-seen thread; list\append (kernel/reparent.lm2:26-27) already returns ok for a duplicate, so no second walk.
kernel/reparent.lm2:301 (HEAD 306, is_message) | R1 | REMOVED | graph\scan refuses a non-message (message.lm2:157-160 returns 0; kernel/reparent.lm2:249-251).
kernel/reparent.lm2:214-217 | R3 | RESTORED (internal) / KEPT (c) (external) | former 277-281 skipped an opaque address; external mode keeps the refusal of an unknown mutable branch on the boundary (PORTING.md Reparent\arena_item_view text; tests/ownership.lm2:315).
kernel/reparent.lm2:415 (HEAD 420, is_message(moved)) | R1 | REMOVED | non-message moved is refused by graph\scan; moved = 0 kept as (a).
kernel/reparent.lm2 (HEAD 420-426, roots owner and moved-in-home test) | R1 | REMOVED | refuses only a caller who passed an arena and item that do not match; no test asserts it.
kernel/reparent.lm2:417 | R1 | KEPT (c) | home and view of one canonical context (CONTRACTS-B.md#b1-gate consequence 2; graph_transfer session create refuses the same).
kernel/reparent.lm2:418-423 | R1 | KEPT (former) | ancestry refusal in operation run, former 450-458.
kernel/reparent.lm2:415,424-430 (null and scratch checks) | R1 | KEPT (a) | null arguments and a null scratch arena are dereferenced.
kernel/reparent.lm2:352 (HEAD 357, moved = before) | R1 | REMOVED | an identity mapping cannot occur with materialize = 1 (every foreign value is copied); protective only. moved = 0 kept as (a).
kernel/reparent.lm2 (edit\append, bytes inside, before-value check, conflict on dedupe) | R1 | KEPT (former or a) | former 1107-1116 checked each slot value; former 1029-1048 compared duplicates; the home-span test keeps writes inside the owner's arena.
kernel/reparent.lm2:284 (native body) | R1 | KEPT (a) | GraphTransfer implementation carry refuses external (returns 1), so a native body cannot be carried across the external boundary.
kernel/ownership.lm2:11-12 | R1 | KEPT (former) | former 854-857 refused null, self and source-view.
kernel/ownership.lm2 (HEAD 13, ready = 0) | R1 | REMOVED | protective; a donor after attach is already defended by root = 0.
kernel/ownership.lm2:13 (root = 0) | R1 | KEPT (a) | the roots record is dereferenced at line 18.
kernel/ownership.lm2:15-16 | R1 | KEPT (c) | CONTRACTS-B.md#b1-gate point 3: attach moves records without rewriting TypeRef, so donor and destination must share one canonical context; the canonical arena holds the shared descriptors.
kernel/ownership.lm2 (HEAD 20-21, owner null and is_message) | R1 | REMOVED | owner is not used once the thread-state guards go (no test asserts it).
kernel/ownership.lm2 (HEAD 22-37, lane, handoff_ready, running or turn, parent or prepared or mail, children) | R1 | REMOVED | protective: the caller must not attach a running or linked thread; no test asserts these refusals.
kernel/ownership.lm2:19 (HEAD 38-39, execution roots, attach preflight) | R1 | KEPT (c|a) | PORTING.md ("active token refuses attach and release"); live native locals keep chunks reachable (memory.lm2:259 asserts the release refusal).
kernel/ownership.lm2 (HEAD 40-41, valid_chain in preflight) | R1 | REMOVED | protective; attach splices the chain pointers it is given.
kernel/ownership.lm2:40 | R3 | KEPT (a) | \slot\arena := 0 is kept: the donor arena struct is freed right after handoff, so the schedule slot must not keep it.
kernel/ownership.lm2:41 | R3 | ASK-OPUS | attach sets the donor thread's state to done; the former attach changed no thread state (review D-O5). PORTING.md 178-182 describes done for a finished child, but no decided rule requires it (not Б1-Б4, D1, R1 or R6). Restoring leaves the finished child in its prior state. Left as is.
kernel/ownership.lm2:144-150 (releasable, new) | R6 | FIXED | check-only method: null is ok, execution roots refuse, nothing changes. release calls it first; Child drop_prepared calls it for every row before any change.
kernel/ownership.lm2:152-158 (release: thread-state guards, HEAD 146-166) | R1 | REMOVED | lane, parent, prepared, children, turn refusals are protective; no test asserts them.
kernel/ownership.lm2:157 (HEAD 184-185, execution roots in release) | R1 | KEPT (c|a) | same reason as the preflight row; memory.lm2:259 asserts it.
kernel/ownership.lm2:158 (HEAD 186-187, valid_chain in release) | R1 | REMOVED | protective; release frees the chain it is given.
kernel/ownership.lm2:152-153 (release of null) | R3 | ASK-OPUS | former 1011-1012 returned 1 for a null arena; the draft returns ok. executor.lm2:49 passes arena 0 to cleanup, and cleanup ends with Ownership\arena\release(arena) (executor.lm2:116), so restoring 1 changes that path's result. Left as is.
kernel/checkpoint.lm2:9 (HEAD 9, arena\ready = 0) | R1 | REMOVED | protective; the snapshot does not need the ready flag.
kernel/checkpoint.lm2:9 (scratch null, scratch = arena, root = 0, last = 0) | R1 | KEPT (a) | root and last chunk are read by the snapshot; a snapshot in the reverted arena would be freed by the revert.
kernel/checkpoint.lm2:11 (HEAD 11, canonical self) | R1 | KEPT (c) | CONTRACTS-B.md#b1-gate: the canonical arena holds the shared descriptors; reverting it detaches every TypeRef.
kernel/checkpoint.lm2:11 (HEAD 11, valid_chain in mark) | R1 | REMOVED | protective.
kernel/checkpoint.lm2:41 | R1 | KEPT (a) | null arguments and the shape of the point record are read.
kernel/checkpoint.lm2:43 (HEAD 43, valid_chain in revert) | R1 | REMOVED | protective.
kernel/checkpoint.lm2:43 (canonical self, revert) | R1 | KEPT (c) | same as mark.
kernel/checkpoint.lm2:46 (saved arena identity) | R1 | KEPT (a) | a snapshot of another arena cannot be applied; chain pointers would cross arenas.
kernel/checkpoint.lm2:46 (saved root identity) | R1 | KEPT (a) | the table heads are restored into the current root record (lines 68-76); a changed root would receive the wrong values.
kernel/checkpoint.lm2:46 (saved last = 0) | R1 | KEPT (a) | last is dereferenced at line 48.
kernel/checkpoint.lm2:52-53, 59-60 (tail rollback and used bounds) | R3 | ASK-OPUS | former dropped whole blocks only (review D-K6). The porting map's mark and revert row asks for tail rollback, but no decided rule requires it, and memory.lm2:106 asserts it. Restoring deletes lines 59-60 and makes memory.lm2:106 fail. Left as is.
kernel/checkpoint.lm2:55-56 (execution roots changed) | R1 | KEPT (a) | a live token keeps chunks reachable; memory.lm2:99 asserts the refusal.
kernel/child.lm2:13 (HEAD 13, limit = 0) | R1 | REMOVED | Thread\arena_graph_limit_view\create already refuses limit 0 (thread.lm2:93); the child's copy was redundant.
kernel/child.lm2:13 (source or child arena or graph null) | R1 | KEPT (former) | former 16-17 returned 0 for null arguments.
kernel/child.lm2:44 (HEAD 44, parent arena = source arena) | R1 | REMOVED | the row lives in the source arena; a mismatch is a caller error.
kernel/child.lm2:44 (source arena = child arena) | R1 | KEPT (a) | the reservation row and the child would share an arena that the release of the child also frees.
kernel/child.lm2:46 (result not in source arena) | R1 | KEPT (former) | former create 18-22 checked result home; the check moved to reserve.
kernel/child.lm2 (HEAD 48-49, registry not owned) | R1 | REMOVED | protective; register checks its target.
kernel/child.lm2 (HEAD 77-95, Child\parent_child\bind) | R5 | REMOVED | no caller in kernel/ or tests/ (grep); reserve sets the child thread at once (child.lm2:65-66).
kernel/child.lm2 (publish, HEAD 102, arena = parent arena) | R1 | REMOVED | membership add checks its own arena.
kernel/child.lm2 (publish, HEAD 118-120, result span) | R1 | REMOVED | the result place is the caller's; the write is unchanged.
kernel/child.lm2:81-89 (publish: null checks) | R1 | KEPT (a) | a NULL thread or arena cannot join.
kernel/child.lm2:91-133 (publish: join, rollback, results) | R6 | FIXED | HEAD published rows one by one, released failed rows and returned invalid after partial progress. Now: null pass first; each row joins (membership, then registration); the first failure undoes the rows already joined (remove membership, unregister service) and returns invalid with the prepared list intact; results are written only after every row joined. Failed work is discarded by drop_prepared (CORE §7: failure discards unpublished work). turn.lm2:32 needs the drop: NEEDS below.
kernel/child.lm2:137-158 (drop_prepared: check then change) | R6 | FIXED | HEAD released rows one by one and returned invalid after partial progress. Now releasability is checked for every row (Ownership\arena\releasable) before any mail close or release. The mail close can still fail after a partial mailbox change: NEEDS post.lm2.
kernel/child.lm2:172-181 (handoff, handoff_ready) | R3 | KEPT (former) | former 181 refused a message that is not handoff ready.
kernel/child.lm2 (handoff, former graph close, HEAD 183-186) | R3 | CHANGED-KEPT (ONE-GRAPH rule 1) | the former closed the LmxGraph working graph (graph_metadata). The new kernel carries no second graph (CORE §0.1 rule 1), so nothing is restored.
kernel/child.lm2:37 and 97-102 (registry per reservation, former lmx_child_service 115-118) | R3 | ASK-OPUS | the former registered each child in the parent's own t\service (former 146-147). The draft takes registry from the executor's parent_service (executor.lm2:37-41). A parent thread's service is set only by Service\register (service.lm2:205), so restoring the getter would register no child of an executor-created parent. A restore needs an executor change (not mine). Left as is.
kernel/reparent.lm2 (selected_roots) | R5 | CHANGED-KEPT (R5: dropped) | absent from the draft; the former had no caller. No edit.
tests/ownership.lm2 (opaque group, codes 901-903) | R3 | added test | fails before the edit to edge\follow (kernel/reparent.lm2:214-217).
tests/ownership.lm2 (refused_publish group, codes 911-923) | R6 | added test | fails before the publish rewrite (rollback of the first row) and before the drop rewrite (partial release); covers the drop refusal with an execution token.
tests/ownership.lm2 | R1 | no assertion removed | grep of tests/ found no test that asserts only a removed guard (the refusals asserted are execution roots, owner_refused, external and canonical).
R2 (U1, allocation failure folded into invalid) | R2 | accepted, note only | no edit.

NEEDS kernel/turn.lm2:32: on `Child\parent_arena\publish(item arena) != 0` call `Child\parent\drop_prepared(item)` before `return: 1`, because publish no longer releases refused rows and the prepared list must be discarded (CORE §7; executor.lm2:46-47 already does this).
NEEDS kernel/post.lm2 (Post\arena_box_to_int\close, lines 81-111): check every inbox donor release and the private arena (Ownership\arena\releasable) before changing the inbox, and take the mailbox monitor as accept does (R6). Until then Child\parent\drop_prepared can stop after a partial mailbox close.

ASK-OPUS summary: ownership.lm2:41 (attach thread state done); ownership.lm2:152-153 (release of null, former 1); checkpoint.lm2:52-53, 59-60 (tail rollback, U7); child.lm2:37 and 97-102 (registry getter, U5).

counts (table rows, 63 in all):
- REMOVED: 21
- KEPT: 27
- RESTORED: 2
- CHANGED-KEPT: 2
- FIXED: 3
- ASK-OPUS: 4
- added test: 2 (opaque; refused_publish)
- no assertion removed: 1
- accepted, note only (R2): 1


## G4: graph_transfer, retention

# G4 round 2 decisions (R3 Q3, R3 Q4, R1 Q12)

Base: HEAD 292105c75. Line numbers are HEAD line numbers of the file named in the first column.
Edited copies: `edits/G4/kernel/graph_transfer.lm2` and `edits/G4/kernel/retention.lm2`.

kernel/graph_transfer.lm2:109-122 | R3 (Q3) | RESTORED | mapping\find is exact-key again, as the former lmx_copy_map_get (FA 202-217). The interval lookup with offset (`address - start < bytes`) is removed. No norm or decided rule (B1-B4, D1, R1, R6) asks for offset relocation. The one test that exercises interior relocation (tests/ownership.lm2:125-126, char array, element boundary) gives the same result under per-cell entries.
kernel/graph_transfer.lm2:208-211 | R3 (Q3) | RESTORED | The single storage-interval row for the whole Structure or Array storage is replaced by one row per physical cell (source = old storage + cell * element size, value = copied storage + cell * element size, description 0, bytes = element size). Former lmx_copy_ensure_graph (FA 2015-2031) registers the header and every physical cell before any held value is followed; the new rows sit after the header row (213) and before parent and child recursion. Description 0 keeps repair\pointers from repairing the cells a second time; the element-pointer loop (337-347) still does that work. Null-storage refusal is kept (error 1) and now also covers a null copied storage, which the former put refused as value 0.
kernel/graph_transfer.lm2:130-134 | R3 (Q4) | RESTORED | entry\append now follows former lmx_copy_map_put: a null source or a value 0 returns 1 (FA 269-270); an existing source overwrites its entry and returns 0 (FA 284-285 overwrites the value). The overwrite replaces value, description and bytes together, because the pair's description drives repair\pointers and must describe the stored value; the former kept no description, so this is the one reading I chose. No current caller reaches the overwrite: record\copy checks mapping\find before every append. The first-row-wins duplicate policy is removed with it.
kernel/retention.lm2:33-34 | R1 | REMOVED | The TypeRef alignment test was added by the draft. The former lmx_copy_leaf_description (FA 2337-2347) tested only a zero word and a short count. Records\arena_item\valid (records.lm2:46) makes the same alignment test, so the removed guard had no effect beyond it. No test asserts this refusal (tests/physical.lm2:115 asserts the layout fact only).
kernel/retention.lm2:26 | R1 | KEPT (a) | Underflow guard for the prefix subtraction on line 28. Without it the prefix address wraps and the containment test on line 29 is meaningless.
kernel/retention.lm2:28-30 | R1 | KEPT (a) | Containment of the prefix word in the arena. It replaces the former lmx_qualify_live_span chunk test; the descriptor word cannot be read safely outside the arena.
kernel/retention.lm2:35-36 | R1 | KEPT (a) | Records\arena_item\valid replaces the former short-description test (FA lmx_copy_leaf_description count < 6). The read cannot tell a TypeRef from raw bytes without it, so the mechanism depends on it.
kernel/retention.lm2:37-39 | R1 | KEPT (a) | Width containment of the value. It replaces the former used-cell test of lmx_qualify_live_span (FA 495-524). The closure reads the value's storage through this width.
kernel/retention.lm2:40-41 | R1 | KEPT (a) | Value alignment against the description. It replaces the former offset % stride test of lmx_qualify_live_span (FA 495-524); a guard inherited through the replacement, not added.
kernel/retention.lm2:168-173 | R1 | KEPT (a) | Pending-pointer test at the end of closure\collect. It replaces the former lmx_qualify_edge refusal of an unclassified target (FA 812-877: kind NONE returns INVALID). A retained branch must not reach memory outside its own closure, and the mechanism depends on that.

NEEDS tests/ownership.lm2: a test that fails without the two restores above (Q3 exact lookup, Q4 overwrite and refusal of value 0). Insert the block below after line 193 of tests/ownership.lm2 (after the `return: 0` that ends `retained\run`, before `    transition:` at line 194). It is a method of group `retained`, so it uses that group's `canonical` as `run` does. Then, in the runner (tests/ownership.lm2:505 is `result := retained\run(canonical)`), insert after line 505 these two lines at the same indentation as the chain:

```
        if: result = 0
            result := retained\entries(canonical)
```

```
        entries:
            @c.KernelArena: scratch context\plain(canonical)
            @c.KernelArena: source context\plain(canonical)
            @c.KernelArena: destination context\plain(canonical)
            if: scratch = 0 || source = 0 || destination = 0
                return: 813
            @c.lmx: session GraphTransfer\scratch_source_destination_eternal_roots\create(scratch source destination 0)
            @c.lmx: graph Graph\arena_parent_count\create(source 0 2U)
            @c.lmx: first Graph\arena_parent_count\create(destination 0 0U)
            @c.lmx: second Graph\arena_parent_count\create(destination 0 0U)
            if: session = 0 || graph = 0 || first = 0 || second = 0
                return: 814
            @byte: cell (cast: (@byte) graph\storage)
            if: GraphTransfer\context_source_value_description_bytes\append(session, cell, (cast: (@byte) first), 0, 8U) != 0
                return: 815
            if: GraphTransfer\context_source\find(session, cell + 1U) != 0 || GraphTransfer\context_source\find(session cell) != (cast: (@byte) first)
                return: 816
            if: GraphTransfer\context_source_value_description_bytes\append(session, cell, (cast: (@byte) second), 0, 8U) != 0 || GraphTransfer\context_source\find(session cell) != (cast: (@byte) second)
                return: 817
            if: GraphTransfer\context_source_value_description_bytes\append(session cell 0 0 8U) != 1
                return: 818
            if: Ownership\arena\release(scratch) != 0 || Ownership\arena\release(destination) != 0 || Ownership\arena\release(source) != 0
                return: 819
            return: 0
```

Return codes 813-819 are unused in tests/ownership.lm2 (highest existing is 812). The new method is checked in the draft's own style; the lead runs the translator. The test fails on the draft as it is (no exact lookup; overwrite appends a second row; value 0 is accepted) and passes with these edits.

### Counts

- R3 (Q3, Q4): RESTORED 3 (mapping\find; storage row to per-cell rows; entry\append)
- R1 (Q12): REMOVED 1; KEPT (a) 6
- ASK-OPUS: 0
- FIXED: 0
- CHANGED-KEPT: 0

### Notes (not decisions)

- Cost of the restore: per-cell rows make `GraphTransfer\context_source_value_description_bytes\append` scan the existing rows (for the overwrite) and `mapping\find` scan them linearly. The former used a hashed table, removed under Q1 (still undecided). A copied Array of n cells costs about n^2/2 row reads. This is a consequence of the restored put and the removed table, not a behaviour change; flagged for the lead with Q1.
- Q12 closure pending test: the former refusal of an unclassified target covers the same case, so the draft's pending list is kept as the replacement.
- The restore also changes `GraphTransfer\context_source\find` for reparent (reparent.lm2 staged build, lines 346 and 356) and for `pointer_place\repair`. Both look up exact record or cell addresses, so behaviour there is unchanged.


## G5: executor, executor_mail, service, manager, orphan

# G5 decisions (round 2: rulings R1, R3, R6). Line numbers are HEAD 292105c75 lines; copies are under edits/G5/.
# Format: file:line | class | decision | reason. Classes: R1 (protective check), R3 (changed without norm), R6 (refusal contract), R2 (result value), INH (inherited former guard), REPL (replaced carrier).

kernel/executor.lm2:19 | R1 | REMOVED | chunk_size = 0 is refused by Arena\chunk_size\create (arena.lm2:9-10) before any change (executor.lm2:21-23); a separate check adds nothing.
kernel/executor.lm2:19 | INH | KEPT (inherited) | turn_limit = 0 is former lmx_root.lm2:96 (limit = 0U).
kernel/executor.lm2:19 | INH | KEPT (inherited) | close_limit = 0 is the refusal of former lmx_root_close_limit_set (lmx_root.lm2:452), which now takes close_limit at open.
kernel/executor.lm2:19 | INH | KEPT (inherited) | close_limit >= half is the former setter refusal (lmx_root.lm2:455-458): the modular deadline test needs a window below half (Clock\deadline_now_to_int\passed, clock.lm2:42-49).
kernel/executor.lm2 (open, new, after HEAD :77 and before the root token retain at HEAD :78) | R3 | RESTORED | former lmx_root.lm2:235-236: the keep-alive wait of R0 starts at open; the draft started it nowhere. Test: tests/executor.lm2:224 depends on it.
kernel/executor.lm2:133, 150-151 (step, turn outcome) | R3 | RESTORED | former lmx_root.lm2:246-260, 278-279: a turn whose outcome is not ok returns DONE at once (named status\done, R2: the run loop tells DONE from a refusal). Later steps are not run.
kernel/executor.lm2:135-136 (step, overdue) | R3 | RESTORED | former lmx_root.lm2:283-285: overdue R0 returns DONE with no stop request (was Thread\item_now_deadline\request, E11).
kernel/executor.lm2:137-142 (step, world silence) | R3 | RESTORED | former lmx_root.lm2:294-302: the world silence age is now - stamp (raw, as former), and running is cleared before DONE (was Clock\stamp_now\read and Thread\item_now_deadline\request, E12).
kernel/executor.lm2:121-122, 135 (step signature, ticks = 0) | R3 | RESTORED | former lmx_root_cycle_at(root; ticks; now) and its ticks = 0 refusal (lmx_root.lm2:269). Callers updated: run loop uses 1U (former launch round, lmx_root.lm2:1212); tests/executor.lm2:70, 224; tests/executor_mail.lm2:106.
kernel/executor.lm2:143-144 (step, manager) | R1+R3 | REMOVED (manager != 0 guard) and RESTORED (budget = ticks) | R0 always has its manager (scheduler_open refusal fails open); budget from the caller as former lmx_root.lm2:308.
kernel/executor.lm2:176-185 (run loop) | R3 | RESTORED | DONE ends the run with ok, refusal gives invalid; the one-round versus loop question (U8) is not decided here.
kernel/executor.lm2:199-200 (owner close, refusal while R0 turn) | R1 | REMOVED | refuses only R0's own code calling close inside its turn, a caller that broke a call condition; the host calls close between steps.
kernel/executor.lm2:201-205 (owner close, deadline reuse) | R3 | RESTORED | former lmx_root.lm2:525-528 always computes the close deadline; the inherited deadline of the draft is dropped. PORTING.md:158 describes the draft's choice, not a norm in the R3 list (see report).
kernel/executor.lm2:210-212 (owner close, disarm result after terminal) | R6 | ASK-OPUS | the check returns 1 after terminal finish has changed R0 and its children; former ignored the disarm (lmx_root.lm2:595, void). Refusing after the change is partial progress; a check-first needs NEEDS process_deadline.lm2 (a check-only disarm).
kernel/executor.lm2:213-224 (owner close, state closed then three releases) | R6 | ASK-OPUS | state closed (:213) and flags cleared before three Ownership\arena\release calls; a refused second release leaves a closed root with a live arena. Needs NEEDS ownership.lm2: a check-only release precondition for all three arenas before any change.
kernel/executor.lm2:229-262 (terminal, orphan release, settle, mail, unregister, pair, token) | R6 | ASK-OPUS | refusals at :249-250, :254-255, :256-257 come after R0 is stopped, its mailbox closed and its registration removed. The whole close needs a check-first pass; settle.lm2 one_level refuses after its children changed (NEEDS settle.lm2).
kernel/executor.lm2:238-239 (terminal, stop request on R0) | R3 | RESTORED | former lmx_root.lm2:542-543 only clears running (no stamp, no deadline publish on R0); now an atomic store of running = 0.
kernel/executor.lm2:242-243 (terminal, RunningLane join) | R3 | REMOVED | former close has no lane step (E25). R0 is stepped by Executor\item_entry_ticks_now\step and no running manager holds it; the only lane start is manager_running.lm2:70.
kernel/executor.lm2:244-245 (terminal, mail close of R0 when non-zero) | INH/R1 | KEPT (a) | mail 0 means the mailbox is already closed: a legitimate none.
kernel/executor.lm2:246-248 (terminal, unregister when backref set) | R1 | KEPT (a) | backref 0 means R0 is not registered: a legitimate none.
kernel/executor.lm2:249-250 (terminal, pair contains + remove) | R3 | RESTORED | former lmx_root.lm2:567-569: remove is unconditional and refusal returns nonzero.
kernel/executor.lm2:251-253 (terminal, members of the stub must be 0) | R1 | REMOVED | a check on the executor's own stub; no caller can give the stub another child. Also a refusal after changes (R6).
kernel/executor.lm2:254-255 (terminal, parent mail when non-zero) | R1 | KEPT (a) | mail 0 is the legitimate none (closed mailbox).
kernel/executor.lm2:256-257 (terminal, service release) | INH | KEPT (inherited) | count = 0 test of former lmx_service_release (lmx_service.lm2:268-269).
kernel/executor.lm2:258-260 (terminal, token release) | R1 | KEPT (a) | an active execution token forbids releasing its arena (ownership.lm2 release refuses when execution_roots is set); the close order depends on it.

kernel/executor_mail.lm2:78-79 (arguments create, null argv entry) | R1 | REMOVED | no legitimate none in argv; former lmx_root.lm2:1167-1168 had no test. A caller who passes a null entry broke the call.
kernel/executor_mail.lm2:250-251 (host take, model build) | R6 | CHANGED-KEPT (R6) | the check runs before any change and returns nonzero; the former skip (lmx_root.lm2:1013-1016) hid a failed build.
kernel/executor_mail.lm2:255-256 (host take, message null after take) | R1 | REMOVED | an inbox item is always a Message; the refusal came after the take, so the letter was lost (partial progress).
kernel/executor_mail.lm2:259-261 (host take, token retain after take) | R6 | ASK-OPUS | the letter is taken at :253 before the token is retained; a refusal here loses the letter. Fix needs a peek of the inbox (NEEDS thread_mail.lm2) or the token before the take.
kernel/executor_mail.lm2:230-234 (output write, short fwrite) | R6 | CHANGED-KEPT (R6) | a failed write refuses and returns nonzero; the former ignored a short fwrite (lmx_root.lm2:874-881).
kernel/executor_mail.lm2:279, 282 (host take, verdict texts) | R3 | RESTORED | former lmx_root.lm2:1029 and 1031, verbatim. The fputs refusal (< 0 returns 1) is kept under R6. Test: tests/executor_mail.lm2 new cases 24-27.

kernel/service.lm2:53-57 (reserve, arena = 0 / fields = 0 / entries = 0 returns invalid) | R1 | REMOVED | draft-added; register already refuses a service without fields (fields = 0, inherited from former service = 0, lmx_service.lm2:154).
kernel/service.lm2:63-66 (reserve, capacity doubling past half the size range) | R1 (c) | KEPT (c) | the integer contract refuses an inexact capacity; without it the while loop wraps to 0 and never ends for need above half the range. This is one of the two overflow guards, kept beyond the single inexact-size guard the coordinator named (see report).
kernel/service.lm2:67-68 (reserve, byte size overflow) | R1 (c) | KEPT (c) | the integer contract: the byte size of the storage would be inexact.
kernel/service.lm2:73 (reserve, zero-fill of new slots) | R1 (a) | KEPT (a) | the Array length is the capacity and the collector walks Arrays to their length (collection.lm2:260-262); unfilled slots would be read as pointers.
kernel/service.lm2:183-199 (register, reserve order and status, duplicate test) | R3 | RESTORED | former lmx_service.lm2:164-172: reserve(count + 1) first and any failure is FULL; the duplicate test comes after the reserve; the row is built after the duplicate test.
kernel/service.lm2:201-202 (register, memmove without position check) | R3 | RESTORED | former open_room refuses at > len (lmx_service.lm2:131-132, mapped to INVALID at :174-175): restored as `at > count` returns invalid.
kernel/service.lm2:174 and 222 (Arena\arena_address\owns_value in register and unregister) | REPL | KEPT | the former classify, type, stride and home test (lmx_service.lm2:156-157) is membership in the target arena plus type; not an added guard.
kernel/service.lm2:233 (unregister, vacated slot cleared) | R1 (a) | KEPT (a) | a stale row keeps a pointer to the target; the collector follows Array entries to the length (collection.lm2:260-262), so a row whose target arena was released would be followed into freed memory.
kernel/service.lm2:237-266 (post, null thread mail returns MISSING) | R1 (a) | KEPT (a) | the mailbox is closed before the backref is cleared (executor.lm2:244-247); the caller acts on MISSING (executor_mail.lm2:111-116: the letter is released by the service).
kernel/service.lm2:240-241 (absent release, release refusal returns INVALID) | R6 | KEPT (b) | MISSING means the service released the letter arena; a failed release is a refusal that changed nothing and must return nonzero; the caller distinguishes it (executor_mail.lm2:112-116).

kernel/manager.lm2:47-52 (init) | R3 | RESTORED | former lmx_manager.lm2:11: init clears the owner (and the cursor). Owner is still set by creation and bind; no draft caller of init. Test: tests/executor.lm2:225.
kernel/manager.lm2:96-97 (take, owner 0 returns 0 without moving the cursor) | R3 | RESTORED | former lmx_manager.lm2:74-75.
kernel/manager.lm2:105-107 (take, null child returns 0 after the cursor advance) | R3 | RESTORED | former lmx_manager.lm2:84-86 (Thread\item_to_ref_lmx\schedule(0) already gives 0, so the outcome is the same).
kernel/manager.lm2:126-127 (step, poll of owner children before every turn) | R3 | RESTORED | former lmx_manager.lm2:96-119 has no poll; the poll is at turn end (settle.lm2 cycle children, kept).
kernel/manager.lm2:134-135 (step, null child returns invalid before the turn) | R3 | RESTORED | former lmx_manager.lm2:105-107.

kernel/orphan.lm2:11 (init, owner arena equality) | R1 | REMOVED | draft-added: former init has no arena test (lmx_orphan.lm2:7-12). The `arena = 0` part of the same line is a draft-added guard too, kept here because it is not in my rows (see report).
kernel/orphan.lm2:61 (adopt, limit = 0 and orphaned refusal) | INH | KEPT (inherited) | former lmx_orphan.lm2:46 and :49 (orphaned part).
kernel/orphan.lm2:58-63 (adopt, orphan message and orphan arena identity) | REPL | KEPT | the child Thread is the message and its arena is read from it (REPLACED row 1): identity holds by construction, so no check is needed.
kernel/orphan.lm2:67-68 (adopt, preflight codes) | R3 | RESTORED | former lmx_orphan.lm2:55-59: only the owner refusal maps to owner_refused, any other non-zero preflight is invalid.
kernel/orphan.lm2:75-76 (adopt, move order; arena checks at :71-74) | R3 | RESTORED | former lmx_orphan.lm2:65-71: detach from the previous parent first, then append to the owner, restore the previous parent on failure. Now Thread\parent_child\remove (thread.lm2:206) and Thread\arena_parent_child\add (thread.lm2:232) instead of Thread\child_parent\move, which appends first (thread.lm2:266-276).
kernel/orphan.lm2:73-74 (adopt, registry owned by the owner's arena) | R1 | REMOVED | draft-added; the former register had no such test (lmx_orphan.lm2:72-76). A null registry is still the legitimate none.
kernel/orphan.lm2:75-76 (adopt, FULL replaced by INVALID) | R2 | CHANGED-KEPT (R2) | result values stay 0 or nonzero; no caller distinguishes FULL.
kernel/orphan.lm2:85 (adopt, manager read from the owner, no parameter) | REPL | CHANGED-KEPT (REPLACED row 1) | former passed root\manager (lmx_root.lm2:448), the owner's own scheduler; equal by construction.
kernel/orphan.lm2:80, 88-92 (adopt, rollback after a failed registration or manager add) | R6 | ASK-OPUS | the rollback removes the child from the owner and re-adds it to the previous parent; its result is ignored, as in former lmx_orphan.lm2:70, 74, 85, 91 (the former had the same gap). The return is now invalid either way. A failed rollback cannot be undone: a decision is needed.
kernel/orphan.lm2:106-107 (reclaim, children present, lane not ended) | R1 (a) | KEPT (a) | releasing the arena of a child with children or a running lane leaves them dangling (former finish comment lmx_thread.lm2:689-695); maintain reaches reclaim only after Settle\item\ready.
kernel/orphan.lm2:109-110 (reclaim, lane join) | R6 | KEPT (R6 join) | a refused join keeps the handle and returns nonzero; the join is before any change.
kernel/orphan.lm2:114-116 (reclaim, null mail skipped) | R1 (a) | KEPT (a) | mail 0 means already closed: a retry after a partial reclaim needs the skip. The former refused (lmx_orphan.lm2:110-111).
kernel/orphan.lm2:117-119 (reclaim, registry from the thread record) | REPL | CHANGED-KEPT (NEVER bullet 4) | the root's embedded service struct is gone (review D-O12).
kernel/orphan.lm2:120-127 (reclaim, detach and flags, then arena release) | R6 | ASK-OPUS | the detach and flags change before Ownership\arena\release (ownership.lm2:160-175), which can refuse; former ignored the release result (lmx_orphan.lm2:123-125). Check-first needs NEEDS ownership.lm2 (release preconditions as a check).
kernel/orphan.lm2:146-147 (maintain, null message refused) | R3 | RESTORED | former lmx_orphan.lm2:144. Unreachable for a Thread (the child is its message), restored literally.
kernel/orphan.lm2:149-160 (maintain, stop request and stamp) | R3 | NEEDS thread.lm2 | the stop stamp of 1 at now 0 is in thread.lm2:352-355 (not my file). Former lmx_stop_request stores 0 (review D-O16). NEEDS thread.lm2: restore stopped := now, and the stop age test that goes with it.

tests/executor.lm2:70 | R3 | ADJUSTED | step call now carries ticks 1U and the real clock (R0's wait starts at open with the real clock).
tests/executor.lm2:72-80 (new, before the close) | R3 | NEW TEST, return 224 | overdue step at open + turn_limit returns Executor\status\done (restored U4 and U6).
tests/executor.lm2:79-82 (new) | R3 | NEW TEST, return 225 | Manager\item_to_int\init clears the owner (restored U13).
tests/executor_mail.lm2:106 | R3 | ADJUSTED | step call carries ticks 1U.
tests/executor_mail.lm2 (after the host take with success 0, new) | R3 | NEW TEST, returns 24-27 | the verdict text for a stopped R0 is the former text (restored U9).

NEEDS lines (other owners):
NEEDS thread.lm2: restore the R0 stop-stamp and orphan stop helper to the former (thread.lm2:352-355; review D-O16; orphan.lm2:156).
NEEDS settle.lm2: one_level refuses after its children changed (settle.lm2 closing one_level, pair.one); a check-first pass is needed for R6 at the close.
NEEDS ownership.lm2: a check-only release precondition for arenas (lane, prepared, state, execution roots, children, chain), so close and reclaim can check before they change (executor.lm2:213-224; orphan.lm2:120-127).
NEEDS process_deadline.lm2: a check-only disarm, so the disarm result can be known before terminal finish (executor.lm2:210-212).
NEEDS thread_mail.lm2: a peek of the inbox, so a letter is not taken before its refusals (executor_mail.lm2:253-261).


## G6: running_lane, running_work, manager_running, schedule, turn, settle, process_deadline, platform, clock, thread_mail, thread

# G6 decisions (round 2: R1, R3, R6 and notes)

Files are under `kernel/` unless marked `tests/`. Line numbers are HEAD 292105c75 (the copies are edited; the sites named here are HEAD lines). Rulings: `design/plan-first-item/RECONCILIATION-RULINGS.md`. Q-numbers are from round 1 (`G6.md`).

### Code decisions

| file:line | class | decision | reason |
| --- | --- | --- | --- |
| running_lane.lm2:29 `arena = 0` | R1 (Q3) | REMOVED | RuntimeRecords\arena_parent_count\create_shape refuses arena 0 itself (runtime_records.lm2:10); the check only duplicated it |
| running_lane.lm2:29 `\slot\arena != arena` | R1 (Q3) | KEPT (a) | the lane record is stored in the schedule (`\slot\lane := lane`, :39), so it must live in the schedule's arena; manager_running.lm2:70 passes the slot arena |
| running_lane.lm2:16-17 `slot = 0`, `\slot\lane = 0` | R1 | KEPT (a, former) | `slot = 0` tests the accessor result (Schedule\item_to_ref_ScheduleFields\fields); `\slot\lane = 0` is a former guard |
| running_lane.lm2:18-20 lane join refusal | R6 (Q1) | KEPT (R6) | a refused join keeps the lane pointer and returns nonzero; RunningWork\item\join returns only the platform result, so a thread that failed is not a refused join |
| running_lane.lm2:40-42 launch failure clears the lane | R6 (Q3) | ASK-OPUS | ASK-1b |
| running_work.lm2:21-22 relaunch guard (`started != 0 \|\| finished != 0`) | R1 (Q3) | REMOVED | a second launch overwrites the handle and leaks the first thread; caller breaking a call condition; no test asserts it |
| running_work.lm2:25-26 handle/callback null guard in launch | R1 (Q3) | REMOVED | prepare always sets both (:87-96); the guard refuses only a record prepare never returns |
| running_work.lm2:28-31 launch failure cleanup (`started := 0; join()`) | R6 | ASK-OPUS | ASK-1b |
| running_work.lm2:43-44 half-state guard in join | R1 | REMOVED | handle and callback are set and cleared together (:44-45); the state cannot occur |
| running_work.lm2:45-47 platform join refusal | R6 (Q1) | KEPT (R6) | a refused join keeps the handle (no release) and returns 1 |
| running_work.lm2:72-73 `arena = 0 \|\| arena\ready = 0 \|\| entry = 0` in prepare | R1 (Q3) | REMOVED | arena and ready are tested again by RuntimeRecords\arena_parent_count\create_shape (runtime_records.lm2:10); entry null is a caller error (a work needs an entry) |
| running_work.lm2:113-115 `entry != 0` in begin | R1 (Q3) | REMOVED (begin calls the entry directly) | unreachable once prepare accepts only what it builds; a null entry is a caller error |
| running_work.lm2:74-97 allocation refusals (item, complete, handle, callback = 0) | R1 | KEPT (b) | allocation failure is a protocol outcome of creation |
| manager_running.lm2:61-62 poll children before the lanes | R3 (Q9) | RESTORED (removed) | the former step never read `now` or polled (former lmx_manager_running.lm2:189-210); no norm or decided rule requires it; the poll stays in turn and settle |
| manager_running.lm2:27-28 null child in close | R1 | KEPT (former) | former M:236-237 `child = 0 -> INVALID` |
| manager_running.lm2:29-30 close join refusal | R6 (Q1) | KEPT (R6) | a refused join: invalid, cursor not reset. Partial progress of earlier joins: ASK-6 |
| manager_running.lm2:72-73 reap refusal | R6 (Q1) | KEPT (R6) | a refused join keeps the lane |
| process_deadline.lm2:58-59 `handle = 0 \|\| callback = 0` in disarm | R1 | REMOVED | arm sets both before `armed := 1` (:31-43); an armed record always has both |
| process_deadline.lm2:60-62 signal store, then join refusal | R6 (Q1) | KEPT (R6) | the signal must precede the join so the watch exits; a refused join keeps the handles and returns 1; a retry joins (the signal is idempotent) |
| process_deadline.lm2:37-42 arm launch failure | R6 | KEPT | the record is never returned to the caller, so nothing observable changes; the cleanup releases only what arm allocated |
| settle.lm2:23 `Thread\item_to_ref_KernelArena\arena(subject) != owner_arena` | R1 (Q17) | REMOVED | callers pass the subject's own arena (thread.lm2:441 `storage\arena(current)`; settle.lm2:41 `child_arena` (the recursion argument)) |
| settle.lm2:23 `subject = 0 \|\| owner_arena = 0` | R1 | KEPT (former S:27-28) | former refuses arena 0 at one_level entry |
| settle.lm2:33-34 child guard in the stop loop | R6 (Q17) | FIXED | the child fields and arena checks moved to a preflight loop (settle.lm2:25-32) that runs before any stop request; a refusal now changes nothing among the children |
| settle.lm2:37-39 orphan field resets | R3 (Q17) | ASK-OPUS | ASK-5 (writes, not checks) |
| settle.lm2:43 handoff_ready atomic store | B1 | KEPT (B1 pt 4) | atomic flag, no lock |
| settle.lm2:48-50 manager dispatch round refusal | R6 | KEPT (b) | protocol result; NOTE: the former result check is not in the review (A10 D6) |
| settle.lm2:71-72 `owner = 0 \|\| into = 0 \|\| fields = 0 \|\| child_arena = 0` | R1 | KEPT (former S:86-95, S:90 `slot\arena = 0`) | former guards |
| settle.lm2:71 `Thread\item_to_ref_lmx\parent(target) != owner` | R1 (Q18) | KEPT (c) | R6 preflight: the parent condition under which Thread\parent_child\remove cannot refuse (thread.lm2:208) |
| settle.lm2:71 `Thread\item_to_ref_KernelArena\arena(owner) != into` | R1 (Q18) | REMOVED | callers pass `into` as the owner's arena by construction; `into = 0` is refused (former) |
| settle.lm2:72-73 `\fields\mail = 0` refusal (new, before any change) | R3 (Q18) | RESTORED | former S:93-94 `child\mail = 0 -> INVALID`; exactly-once rule of mail close (LT:528-530) |
| settle.lm2:73-75 result outside `into` | R1 (Q18) | KEPT (a) | the parent arena takes the result; a foreign result would dangle after the child arena is released (ExecutorMail precedent) |
| settle.lm2:76-77 lane not ended -> deferred | R1 | KEPT (b) | deferred is a protocol outcome (Settle\status\deferred) |
| settle.lm2:78-80 lane join before release | R6 (Q18) | CHANGED-KEPT | the lane record and its native handle live in the child arena (running_lane.lm2:36, 39); release frees the record, so the handle is joined first (norm: a released arena holds no native handle); a refused join returns invalid before any change |
| settle.lm2:81-87 nested settle and stop-children deferral | former S:99-104 | KEPT (former) | |
| settle.lm2:89-91 mail close only when non-zero | R3 (Q18) | RESTORED (close always; zero refused above) | former S:107-110 closes the mail before membership acts (norm S:7-8) |
| settle.lm2:92-93 registry null | R1 | KEPT (a) | no service registry is a legitimate none |
| settle.lm2:92-94 service unregister refusal after the mail close | R6 (Q18) | ASK-OPUS | ASK-7 (partial progress); NEEDS service.lm2 |
| settle.lm2:95-98 pair remove refusal after unregister | R6 (Q18) | ASK-OPUS | ASK-7 |
| settle.lm2:99-104 release refusal with restore | R6 (Q18) | ASK-OPUS | ASK-7; the former ignored the release status (S:127), the draft restores on refusal |
| settle.lm2:105-106 result clear after success | R3 | KEPT (former S:84, 123-126 behaviour) | the order differs only; release does not read the result |
| settle.lm2:107-112 handoff refusal with restore | R6 (Q18) | ASK-OPUS | ASK-7; NEEDS child.lm2 |
| settle.lm2:123-124 `owner_arena = 0` in cycle children | R1/R3 (Q19) | REMOVED | former S:154-189 had no arena check; a zero owner arena is refused per child by pair.one (`into = 0`, former S:86-95), so the result is the same |
| settle.lm2:125-126 poll_children refusal | R1 (Q19) | REMOVED (the poll call stays, result ignored) | the former ignored the poll result (S:161); the check refuses only a broken child list |
| settle.lm2:131-132 `fields = 0` in children loop | R1 | KEPT (a) accessor result | |
| thread.lm2:212 pair.remove `children = 0 \|\| arena = 0` | R1 | KEPT (a) | refusal before any change |
| thread.lm2 pair.remove `Arena\arena_address\owns_value(arena children)` (new) | R6 (Q18) | KEPT (c) | preflight so the array edit starts only on an owned array; the resize refusal after the memmove stays: NEEDS arrays |
| thread.lm2 source\create `\fields\mail_api := @ThreadMail\API` (new, after item) | R3 (Q24) | RESTORED | former init sets the table (LT:124-125, 132-135) |
| thread.lm2:148 source_tuple\bind `\fields\mail_api := ...` | R3 (Q24) | RESTORED (line removed here) | moved to creation; source_tuple\bind is called only from source\create (thread.lm2:104) and tuple\bind (thread.lm2:119) |
| thread.lm2:147 source_tuple\bind `\fields\api := @API` | R3 | NOTE | same placement difference as mail_api (former init); not in Q24; left in bind for the lead |
| thread.lm2:441, 444, 450 TLS restore in turn | R3 (Q28) | ASK-OPUS | ASK-4 |
| thread_mail.lm2:27-28 outbox foreign donor refusal | R1 (Q25) | KEPT (a) | the outbox take attaches no arena (thread_mail.lm2:46 `Post\box_to_ref_lmx\outbox(box)`), so a foreign donor would stay unattached; the mechanism needs donor = arena |
| thread_mail.lm2:39-41 arena = 0, inbox take | R1 (G1 U1) | KEPT (a) | `Post\arena_box_to_ref_lmx\take_receive(arena box)` attaches the donor to arena (CORE §7 inbox) |
| thread_mail.lm2:39-41 arena = 0, outbox take | R3 (G1 U1) | RESTORED | the check moved into the inbox branch; the outbox take needs no arena (former passed any arena through) |
| thread_mail.lm2:93-94 result out-parameter null | R1 | KEPT (former walk shell guard `out = 0`, A9 M12) | the callee writes the out-parameter |
| thread_mail.lm2:96 `arena = 0` | R1 | KEPT (a) | `Post\arena_box_to_ref_lmx\open(arena box)` and `Post\arena_cursor\take(arena cursor)` attach the taken letter to arena |
| thread_mail.lm2:96 `model = 0` | R1 (G1 U1) | REMOVED | model is passed to admit and not dereferenced here; caller condition |
| thread_mail.lm2:96 `admit = 0` | R1 (G1 U1) | REMOVED | the admission callback is a required argument; caller condition |
| thread_mail.lm2:112 `graph != 0 && graph\length > payload\position` | R1 (G1 U1) | KEPT (a) | the read at :116 needs the length; graph null means no payload (legitimate none) |
| platform.lm2 win joining.join `held = 0` refusal (HEAD 43-45) | R1 | REMOVED | the default branch has no such guard (platform.lm2:109-114); callers join only started records (running_work.lm2:39-41); keeps both branches consistent |
| platform.lm2 win pause.milliseconds, ms = 0 (HEAD 22-24) | R3 (Q2) | ASK-OPUS | ASK-1; the win branch now yields for 0 like the default branch (platform.lm2:84-86), so both branches carry the same pending contract |
| platform.lm2 default pause, EINTR loop and return 1 (HEAD 81-97) | R3 (Q2) | ASK-OPUS | ASK-1 |
| turn.lm2:29-30 discard refusal | R6 (Q13) | CHANGED-KEPT (R6: a refusal returns nonzero) | partial progress: discard may succeed before drop refuses; NEEDS post.lm2 and child.lm2 (preflights) |
| turn.lm2:32-33 publish refusal | R6 (Q13) | CHANGED-KEPT (R6) | partial progress: post publish may succeed before child publication refuses; NEEDS post.lm2 and child.lm2 |
| turn.lm2:47-48 poll refusal after publication | R6 (Q13) | ASK-OPUS | ASK-6 |
| turn.lm2:49-51 stop refusal after publication | R6 (Q13) | ASK-OPUS | ASK-6 |
| turn.lm2:44 Clock\stamp_now\read | R3 (Q14) | ASK-OPUS | ASK-3 |
| turn.lm2:52-53 arena = 0 -> 0 (no collection) | R1 | KEPT (former T:98-101) | a zero band collects nothing |
| schedule.lm2:12 `arena = 0` | R3/R1 (Q6) | ASK-OPUS | ASK-2 |
| schedule.lm2:12 `owner = 0`, `limit = 0U` | R1 | KEPT (former `limit = 0U`; owner refused by Arena\arena_address\owns_value) | |
| schedule.lm2:14 owner test (moved from manager add) | NEVER / REPLACED | KEPT (former domain check, moved) | |

### Test edits (copies under `tests/`)

- `tests/running.lm2` (after :91, new code 19): the thread created by `Thread\arena_graph_limit\create` has `mail_api` set. Fails without the restore (bind-only placement leaves the table 0 at creation).
- `tests/thread.lm2`: new `settle_mail` (codes 80-82): a child with `mail = 0` is refused by `Settle\parent_parent_arena_child_now\one` (invalid), and nothing changes (`\fields\parent` kept). Fails without the restored refusal (the old code settles the child).
- `tests/thread.lm2`: new `settle_check` (codes 83-85): a second child with slot 0 (zero band) makes `Settle\item_arena_deadline\one_level` refuse before the first child is stop-requested (`\first_fields\stopped` stays 0). Fails without the preflight loop.
- No test asserts the removed refusals (running_work relaunch, handle and entry guards; running_lane arena; process_deadline disarm; thread_mail model and admit; settle arena equality and poll result), so no refusal-only test is removed.

### Notes (R2 result values, R5 dropped, no code change)

- R2 Q7 | schedule.lm2:12-18, 27 | NOTE | null record versus LMX_SCHEDULE_INVALID: kept as changed.
- R2 Q10 | turn.lm2:5-11 | NOTE | outcome encoding -1 / 0 / 1: kept as changed.
- R2 Q16 | turn.lm2:52-54 | NOTE | raw Collection result: kept as changed (any nonzero fails the boundary).
- R2 Q21 | process_deadline.lm2:10-11, 37-42 | NOTE | return item instead of int: kept as changed. The arena tests at :10 are the Q3 class; the R1 reasoning that removed the arena tests at running_work.lm2:72 applies there too (shape refuses). Not edited here (R2 row); lead to confirm.
- R2 Q22 | process_deadline.lm2:49-59, 82-83 | NOTE | null, storage and length returns: kept as changed (the disarm half-state guard is removed above under R1).
- R2 Q27 | thread_mail.lm2:103-104, 120-122 | NOTE | Post\status\full at cursor failure and the raw admit status: kept as changed.
- R5 Q11 | turn identity helper lmx_turn_cycle_reading | NOTE | no draft caller; stays not carried.
- R5 Q12 | lmx_turn_end | NOTE | not in the draft; callers in dev/l2src_sandbox/tests (at least lmx_app_poll_stale, lmx_app_reroot_forbidden, lmx_child, lmx_poll); stays dropped.
- R5 Q20 | settle constants LMX_SETTLE_CLOSED / LIVED | NOTE | unused in both former sources; stays dropped.
- Q26 (no ruling in the file) | thread_mail lmx_walk_mail_take | NOTE | the A1/A9 count disagreement is left to the lead.
- Q23 | process_deadline.lm2:73-74 stderr and fflush | CHANGED-KEPT (norm: no L1 in L2 code; the former `c.l1_stderr()` is the L1 wrapper returning the C stderr FILE*; `c.stderr` is that stream; `c.fflush(c.NULL)` equals `fflush(0)`) | the wrapper's body was not re-read.
- Q5 and Q8 are manager.lm2 (G5): see NEEDS.

### ASK-OPUS (restoring looks wrong or needs a design decision)

- ASK-1 (Q2; platform.lm2 default pause, and the win zero-yield): the former posix pause is one nanosleep that returns 0 (former lmx_manager_running.lm2:51-57). The seed header comment for pause_ms says "Zero yields once". The draft adds an EINTR retry, return 1 on other errors and a zero-millisecond yield (platform.lm2:84-97). Restoring the single nanosleep lets a signal cut a wait short. Which contract stands?
- ASK-1b (R6; running_work.lm2:28-31 and running_lane.lm2:40-42, launch failure): a refused launch calls join(), which releases the callback and handle, while R6 says a refusal changes nothing. Keeping the handles instead leaks the callback packet, because running_lane.lm2:40-42 drops the record. Keep the cleanup or keep the handles?
- ASK-2 (Q6; schedule.lm2:12): restoring a zero band needs the record's allocation arena separate from the band. `Schedule\arena_owner_limit\create(arena owner limit)` uses one argument for both, and `RuntimeRecords\arena_parent_count\create_shape` refuses arena 0. Add a band argument, or keep the refusal?
- ASK-3 (Q14; turn.lm2:44, clock.lm2:30-37): the former age is `reading - mark`; with mark 1 and reading 0 it wraps to a huge age, so a child stamped at reading 0 is overdue at once. The draft returns 0 for that case. Keep the draft's value or restore the wrap?
- ASK-4 (Q28; thread.lm2:441, 444, 450): restoring the former (no restore of the previous TLS value) makes tests/running.lm2:55 fail, since after a child turn the current thread must be the parent, and makes Thread\int\escape and abort (thread.lm2:408-419) read 0 inside a nested turn. The nested path exists: Thread\item_entry_now\turn (thread.lm2:441) -> Settle\item_arena_deadline\one_level (settle.lm2:55 dispatch) -> Manager\item_ticks_now\run -> Manager\item_now\step (manager.lm2:135) -> Thread\item_entry_now\turn of a child. Left as is.
- ASK-5 (Q17; settle.lm2:37-39): the orphan resets on every child before the lane test; the former never wrote them. Removing them may leave orphan marks from an earlier pass on a settled child, and orphan.lm2 reads them. Keep or restore?
- ASK-6 (R6; manager_running.lm2:29-30 close; turn.lm2:47-54; settle.lm2:81-87): a refusal after earlier joins, polls or stops has already changed the earlier children. The boundary order (publish, then poll, stop, collect) fixes that order, and a join cannot be checked without being performed. Accept partial progress across children, or change the order?
- ASK-7 (R6; settle.lm2:89-112): the mail close must come first (norm: former S:107-110 and S:7-8, "mail closes before membership acts and before any arena transfer"). The unregister, pair removal, release and handoff steps after it can refuse, and a refusal after the mail close is partial progress. The fix needs preflights in service.lm2, ownership.lm2, child.lm2 and arrays (NEEDS below), or a change of the mail-first norm. Which?
- ASK-8 (R2 result; running_lane.lm2 body, running_work.lm2:107-118): the former lane body returned 0U and nothing read it (former lmx_manager_running.lm2:133-147). The draft's begin stores the status that RunningWork\item\result reads (tests/running.lm2:117 for works). Restoring "no result" for lanes needs a second entry path. Keep the single mechanism (invalid 1 for a missing slot), or restore 0?

### NEEDS (other readers' files; no edit made here)

- NEEDS kernel/post.lm2 (G1): Post\box_to_int\discard and Post\box_to_int\publish check everything before any change (Q13, turn.lm2:29-33); Post\arena_box_to_int\close takes the mailbox monitor (R6); a full box refuses before the change.
- NEEDS kernel/child.lm2 (G3): preflights for Child\parent\drop_prepared and Child\parent_arena\publish (Q13). Q15 RECOMMENDATION (not edited): the arena test at child.lm2:102 should refuse only when reservations exist to publish; with nothing reserved, return OK as the former did (former LC:120-161, A8 T-D5). Preflight for Child\parent_arena_child_arena_message\attach (Q18).
- NEEDS kernel/service.lm2: a preflight for Service\service_target\unregister (Q18, settle.lm2:92-94).
- NEEDS kernel/ownership.lm2: a preflight for Ownership\arena\release (Q18, settle.lm2:99-104).
- NEEDS kernel/arrays.lm2: the refusal conditions of Arrays\arena_item_count\resize for the shrink in Thread\parent_child\remove (thread.lm2:212-224), so the memmove is not left half done.
- NEEDS kernel/manager.lm2 (G5), Q5 RESTORE: `Manager\item_to_int\init` clears the owner before the cursor reset, as the former did (former lmx_manager_running.lm2:153, `m\owner := 0`); add and bind rebind it.
- NEEDS kernel/manager.lm2 (G5), Q8 RESTORE: an unbound take returns 0 without the cursor reset (former lmx_manager.lm2:74-75): add `if: owner = 0` returning 0 before `Thread\item_to_size_t\count` (manager.lm2:94-107).
- NEEDS tests/mail.lm2 (G1): (a) no test asserts the removed ThreadMail\arena_item_model_admit_result\select refusals for model or admit = 0 (grep: tests/mail.lm2:209 is the only call to select, and it passes an admit); (b) an outbox take of a zero-band thread now returns the letter (restored); no test asserts the old refusal (grep: none). No edit made by me.

### Counts (code decisions, one per site line in the table above; the NOTE rows are counted separately)

- REMOVED 14; KEPT 31 (KEPT (a), (b), (c), (R6) and KEPT (former)); RESTORED 6; CHANGED-KEPT 3 (plus Q23 in the notes); FIXED 1; ASK-OPUS 14 (ASK-1, 1b, 2, 3, 4, 5, 6, 7, 8 across sites); NOTE 1 in the table (thread.lm2:147) plus 10 notes below (Q23 is CHANGED-KEPT, listed with the notes).
- Total code rows in the table: 70.

# Второй круг (S37, S38): решения Opus по местам ASK-OPUS, правила R7 и R8

Решения Opus — [RECONCILIATION-RULINGS.md](../../design/plan-first-item/RECONCILIATION-RULINGS.md#ask-opus-s35); R7 «проверка, затем изменение» (проверка без изменений, следом изменение без проверок; одна форма проверки на операцию; без отката), R8 «проход по детям» (возобновляемая последовательность по ребёнку). Исчерпание памяти внутри шага изменения заранее не проверяется и откатом не закрывается; такие места названы в строках ниже. Имена форм: проверка `<глагол>able`, изменение — отдельный метод группы, составная операция сохраняет прежнее имя (`Ownership\arena\releasable` + `Arena\arena\release` = `Ownership\arena\release`).

## HA: pause, process_deadline, возраст метки, schedule


Paths are relative to ``. Line numbers are those of the working tree before this round.
Copies in this folder: `kernel/platform.lm2`, `kernel/process_deadline.lm2`, `tests/running.lm2`.
`kernel/schedule.lm2` and its callers are not copied: ASK-2 is open (see the ASK section).

Counts: RESTORED 1, REMOVED 1, CHANGED-KEPT 2, FIXED 0, NOTE 9, ASK 9 lines (ASK-2: 8 lines; ASK-3 age: 1 line).

file:line | rule | decision | reason

### ASK-1: pause

kernel/platform.lm2:80-96 (pause, default branch) | ruling ASK-1, R3 | RESTORED | One `c.nanosleep(@interval; c.NULL)` and `return: 0`. The EINTR loop, `remaining`, and `return: 1` are removed. Former: `lmx_manager_running_pause_ms` (posix) in selfbuild/src/l2src/lmx_manager_running_lane.lm2:54-61, `c.nanosleep(pause, 0)` then `return: 0`. The brief named `lmx_platform_pause_ms`; that name does not exist at HEAD.
kernel/platform.lm2:84-85 (ms = 0 yields once) | ruling ASK-1 | NOTE | Not a change: `running\yield()` stays on the default branch. The win branch (platform.lm2:22-25) already yields for ms = 0 and is unchanged.
kernel/platform.lm2:62 (`include: "<errno.h>"`) | R1 | NOTE | Nothing in platform.lm2 uses errno after the restore. Left in place; removable with no effect.
kernel/process_deadline.lm2:92 (`Platform\ms\milliseconds(...) != 0` then break) | R1 | NOTE | Can no longer fire, because pause returns 0 always. Not part of the ruling; not changed. Opus to decide whether to drop it.
tests/running.lm2:107, 118, 166 (pause calls) | ruling ASK-1 | NOTE | The results are ignored. No test asserts the EINTR retry or a nonzero pause result. tests/thread.lm2 has no pause call.

### ASK-2: schedule band 0 (open; no edit made)

kernel/schedule.lm2:12 (`arena = 0` refusal in create) | ruling ASK-2, R1 | ASK | See ASK-2 below. Not edited.
kernel/schedule.lm2:14 (`Arena\arena_address\owns_value(arena; owner)` check) | ruling ASK-2 | ASK | This is the placement condition; it needs the holder as an argument. Not edited.
kernel/schedule.lm2:16 (allocation in `arena`) | ruling ASK-2 | ASK | The holder cannot be derived from `owner`. Not edited.
kernel/schedule.lm2:21 (`fields\arena` band) | ruling ASK-2 | ASK | Band 0 was legal in the former (selfbuild/src/l2src/lmx_schedule.lm2:8). The field is unchanged, pending ASK-2.
kernel/thread.lm2:70-78 (`Thread\item_to_ref_KernelArena\arena` returns `\slot\arena`) | ruling ASK-2 | NOTE | It reads the band, not the holder. It is 0 for a thread with no schedule yet, which is the case at create (thread.lm2:103, before bind at :108). Readers listed below.
kernel/thread.lm2:145 (bind: `\slot\arena != arena` refuses) | ruling ASK-2, R1 | ASK | Refuses a band-0 schedule. The check holds only if band = holder, which the ruling separates. Not edited.
kernel/running_lane.lm2:29 (lane start: `\slot\arena != arena` refuses) | ruling ASK-2 | ASK | Same refusal for band 0. Lanes are stored in the schedule (`\slot\lane`) and must live in the schedule's arena (PORTING-RECONCILIATION-SITES.md:352). Not edited.
kernel/manager_running.lm2:68 (passes `\slot\arena` as the lane arena) | ruling ASK-2 | ASK | A band-0 schedule would start its lane in arena 0. Not edited.
kernel/ownership.lm2:44 (attach writes `\slot\arena := 0`) | ruling ASK-2 | NOTE | Band 0 is already the "detached" marker here. A band-0 thread reads as detached to the readers below.

Caller of `Schedule\arena_owner_limit\create` (the only direct call in the draft):
kernel/thread.lm2:103 (in `Thread\arena_graph_limit_view\create`) | ruling ASK-2 | ASK | Passes `arena` as both the allocation arena and the band. A holder argument would be added here.

Callers of `Thread\arena_graph_limit_view\create` (non-zero arena; nothing refuses them today | NOTE | no change):
kernel/thread.lm2:86-114 (called from `Thread\arena_graph_limit\create` at :85), kernel/child.lm2:25, kernel/child.lm2:60, tests/ownership.lm2:359.

Callers of `Thread\arena_graph_limit\create` (non-zero arena | NOTE | no change): kernel/deliver.lm2:228, kernel/executor.lm2:34, tests/mail.lm2:35, tests/ownership.lm2:26 and :357, tests/running.lm2:89 and :142-143, tests/thread.lm2:196 and :251. No test asserts that create refuses arena 0.

Readers of `Thread\item_to_ref_KernelArena\arena` (band read as holder | NOTE | no change): 28 in kernel/ (deliver 5, graph_transfer 1, orphan 4, reparent 9, settle 3, thread 4, thread_mail 1, turn 1) and 9 in tests/ (executor 1, executor_mail 2, ownership 2, running 2, thread 2).

### Q21: process_deadline arena test

kernel/process_deadline.lm2:10 (`arena = 0 || arena\ready = 0 || deadline = 0U`) | R1, Q21 | REMOVED | The arena part is removed; the line is now `if: deadline = 0U` with `return: 0`. The working tree still had the test (the first round had not removed it). `RuntimeRecords\arena_parent_count\create_shape` (runtime_records.lm2:10-11) refuses arena 0 and an unready arena with `return: 0`; process_deadline.lm2:17-18 then returns 0 for item = 0, so the result is the same. The deadline part is former: selfbuild/src/l2src/lmx_platform.lm2:112 (`if d = 0 || deadline = 0U`). Callers: executor.lm2:213 (gets 0 either way); tests/running.lm2:115 and :162 pass real arenas. No test asserted the arena refusal, so no test was removed.

### ASK-3: age of a stamp

kernel/clock.lm2:34-37 (`Clock\stamp_now\read`, the `stamp = 1U && now = 0U` case) | ruling ASK-3, R3 | CHANGED-KEPT | The special case stays. Former defect: a stamp at reading 0 is stored as 1 (turn.lm2:41-43; former lmx_turn.lm2:68-70). At now = 0 the unsigned difference wraps and the child is overdue at once. The method is `now - stamp` in unsigned arithmetic and wraps for stamp > now. That wrap is intended: tests/running.lm2:83 (HEAD) asserts `read(-1; 0) = 1`. The method does not guarantee stamp <= now, so no non-wrap test was added.
tests/running.lm2:85-86 (new test, return 28) | ruling ASK-3 | CHANGED-KEPT (test added) | `if: read(1U; 0U) >= 100U || read(1U; 1U) >= 100U` returns 28. A reading-0 stamp is not overdue at limit 100 at reading 0 or 1. This is the comparison used at turn.lm2:48 and thread.lm2:383 and :400. Without the special case, read(1; 0) = 2^64 - 1 and the test returns 28. Code 28 is unused in the file (the last was 27).
kernel/clock.lm2:35-37 (age of a reading-0 stamp) | ruling ASK-3 ("the age is the time since the stamp") | ASK | Reading-0 stamps are stored as 1, so every later reading is one tick young: `read(1U; 1U) = 0`, while the time since reading 0 is 1. The special case fixes only the wrap at reading 0. The new test asserts "not overdue", so it holds under either value. Opus to choose: accept a one-tick undercount (limits are in ms), or change the stamp encoding (for example store reading + 1 at turn.lm2:41-44 and subtract at read). The encoding change is not in the ruling. Not changed here.

### ASK-2 detail

The ruling wants the record in the arena that holds `owner`, band 0 legal, and the band a separate field. The draft does not offer that:

1. `Thread\item_to_ref_KernelArena\arena(item)` (thread.lm2:70-78) returns `\slot\arena`, the band. At create time (thread.lm2:103) the thread has no schedule yet; bind (thread.lm2:108) sets `\fields\slot` later. So the holder cannot be read from `owner`.
2. No helper maps an address to its holder arena. `Arena\arena_address\owns_value` and `Arena\arena_address_count\owns` test membership in a given arena (arena.lm2:120-161). The records keep no back-pointer.
3. The holder must therefore arrive as an argument, or be stored. Storing it adds a record field, which the brief forbids. As an argument, the signature changes from `create(arena; owner; limit)`; `Arena\arena_address\owns_value(holder; owner)` then refuses holder 0 by itself, so no special arena-0 check is needed.
4. Band 0 meets the band readers. `Thread\item_to_ref_KernelArena\arena` is read as the holder in the places counted above, and it is also the detached marker: attach writes 0 (ownership.lm2:44), and tests assert 0 after detach (tests/thread.lm2:165-169, tests/ownership.lm2:489). A band-0 thread reads as detached to all of them.
5. Band 0 meets the bind and lane checks. Minimal example: `Schedule\arena_owner_limit\create(holder; 0; owner; limit)` with `owner` in `holder` succeeds, and then `Thread` bind on that schedule returns `status\invalid` at thread.lm2:145.

Former reference: `lmx_schedule_init` (selfbuild/src/l2src/lmx_schedule.lm2:4-14) stored the band only and allowed 0 ("Zero arena explicitly means this record's turn boundary collects nothing", :8). Former callers allocated the slot in the same arena they passed as the band: lmx_root.lm2:174-175 and :199; lmx_root.lm2:969 and :976; l2_driver.lm2:3003 and :3015. No former caller passed 0.

Questions for Opus, before any edit:
(a) How does the holder reach `create`: as a second argument (and which one is the band), or as a stored field?
(b) Does `Thread\item_to_ref_KernelArena\arena` keep meaning the band (0 = detached), or does it become the holder?
(c) May a band-0 thread bind and run a lane? If yes, in which arena does the lane go? If no, are the checks at thread.lm2:145 and running_lane.lm2:29 the rule?


## HD: post, publish и discard


Base: the working-tree kernel/post.lm2 (721 lines), read at the start of this item.
Result: no edit. The three operations (publish, discard, outgoing stage) have no refusal after their first change, so no copy of post.lm2 is written here, and no test was changed.
Rulings applied: (1) the monitor guards only the inbox, so publish, discard and stage take no monitor; (2) R7 for discard and publish; the R7 composite form; R1 (no new protective check); R6 (refusal changes nothing).

Format: `file:line | rule | decision | reason`. Lines are the working-tree lines of kernel/post.lm2 unless another file is named.

kernel/post.lm2:395-412 (`box publish`, check at 397-398) | R7 composite, R1 | NOTE: already check-then-change | The only refusal is `fields = 0` (397-398), before the first change at 401. The early return at 399-400 changes nothing. Lines 401-411 cannot refuse. The count-overflow guard the draft had was removed in round one under R1 (PORTING-RECONCILIATION-SITES.md:37); nothing is restored here.

kernel/post.lm2:395-412 (`box publish`, "a full box refuses before the change") | R7 NEEDS, R1 | ASK | The NEEDS line (PORTING-RECONCILIATION-SITES.md:458) says a full box refuses before the change. In publish, no full refusal exists in the draft: the overflow guard was removed in round one (SITES:37, test code 37 removed), and the former lmx_post_publish had no FULL outcome either (selfbuild/src/l2src/lmx_post.lm2:586-603 at HEAD). Restoring it would add a protective check, which R1 forbids, unless the author rules that the count overflow is a protocol outcome (R1 lists Post\status\full as one). Not decided here; the ordering would be check-first if restored.

kernel/post.lm2:413-428 (`box discard`, check at 415-416) | R7 composite, R1 | NOTE: already check-then-change | The only refusal is `fields = 0` (415-416). The loop at 417-424 and the resets at 425-427 cannot refuse. No monitor (ruling 1).

kernel/post.lm2:307-327 (`outgoing stage`, checks at 309-312) | R7, R6, A1 | NOTE: already check-then-change for the box | The fields check (309-310) and the admission check (311-312) precede the first change, `nodes\take` at 313. The lane writes at 316-326 cannot refuse. No monitor (ruling 1). The one refusal after an arena write sits inside `nodes\take`; see the next line.

kernel/post.lm2:283-301 (`nodes take`, helper of stage; completeness check at 299-300) | R7, R6, R1 | ASK | In the create path, `RuntimeRecords\arena_parent_count\create_shape` (293) writes an arena record, and the completeness check (299-300) refuses after that write when a field could not be allocated. The box lanes are unchanged on that refusal, so the box holds check-then-change. R6 says the refusing operation frees what it created before it returns, but arena records have no individual release (former header: "A pool never takes a node back", selfbuild/src/l2src/lmx_post.lm2:41 at HEAD). No check can move before the allocation without a new probe (R1 forbids it), and the completeness check reports arena exhaustion, so it is functional and stays. Question for Opus: is the unlinked arena record left by this refusal accepted (R6 read as box state only), or does R7 require a different form? Not edited.

kernel/post.lm2:395-412, 413-428, 307-327 (monitor) | R6, CORE 7, ruling (1) | NOTE | publish, discard and outgoing stage take no monitor, as ruled. No change made.

kernel/turn.lm2:29-37 (outside this output; owner turn.lm2 / child.lm2) | R7, R8 | NOTE: partial progress at the composite, not edited | Line 29: `Post\box_to_int\discard` (no refusal on the post side) is followed by `Child\parent\drop_prepared`, which can refuse after discard has changed the staged lane. Line 32: `Post\box_to_int\publish` moves the staged lane into the outbox; line 34: `Child\parent_arena\publish` can then refuse; lines 35-37 return 1 with the letters already in the outbox. The post side has no refusal after its change, so the fix is in the order of the composite (child checks first, then the post changes without a check) and in child preflights (NEEDS child.lm2, already in the rulings table). Not in this item's output.

### Counts

RESTORED 0 | REMOVED 0 | CHANGED-KEPT 0 | FIXED 0 | NOTE 5 | ASK 2
Tests: none changed (no code change). Files written: this DECISIONS.md only.


## P: формы проверки и изменения (thread, service, ownership, child, turn)


Files (edited copies, repo-relative paths under this folder): `kernel/{thread,service,ownership,child,turn}.lm2`,
`tests/{thread,mail,ownership}.lm2`. `kernel/arrays.lm2` is unchanged (not needed). Nothing was translated or run.
Format: `file:method | rule | what changed | why`.

### Sites

- thread.lm2:Thread\parent_child\remove | R7, ruling "NEEDS arrays.lm2" | no allocation: finds the index, memmove of the tail, `children\length := children\length - 1U`, vacated slot cleared (`values[length] := 0`), `\fields\parent := 0`, ok. Refuses (invalid) only if the child is not a member (`fields = 0`, `\fields\parent != parent`, no children array, not found). The `storage\arena`/`Arena\arena_address\owns_value` conditions and the `Arrays\arena_item_count\resize` call are gone | the shrink cannot fail; callers check membership with `Thread\parent_child\contains`. Nothing else read the arena argument there (the arena was only fed to `owns` and to `resize`). Side effect that is not a defect: a parent whose schedule slot arena is 0 no longer blocks the removal (test thread.lm2 code 96 fails on the old method)
- thread.lm2:Thread\arena_parent_child\addable | R7 | new pure check = every refusal that sat before the `resize` of `add`: `fields = 0`, `parent = child`, `\fields\parent != 0`, already a member (invalid); `Reparent\child_proposed\preflight(child; parent)` (owner_refused, the written adoption contract CORE 7); `arena = 0`, no children array, `Arena\arena_address\owns_value(arena; children) = 0` (the resize needs it); length overflow `children\length = (size_t) -1` (integer contract, was the left half of the `||` before the resize) | one check form per operation
- thread.lm2:Thread\arena_parent_child\append | R7 | new, no checks: resize by one, store the child, `\fields\parent := parent`. The result of the resize is still tested, but only because a failed growth must not be followed by a store into storage that was not grown (memory exhaustion, see below) | the change form
- thread.lm2:Thread\arena_parent_child\add | R7 | now `addable()` then `append()`; same results as before for every refusal (invalid / owner_refused / ok) | composite
- thread.lm2:Thread\child_parent\move | R7 | the rollback `Arrays\arena_item_count\resize(arena; children; count)` after a refused `pair\remove(previous; child)` is deleted; the call stays as a statement without a test of its result | the checks above it (`\fields\parent = previous`, `pair\contains(previous; child)`) make `remove` unable to refuse; the old rollback was only reachable through the removed arena condition of `remove`. The other conditions (children/arena ownership, length overflow) are the same ones as in `addable` and stay inline: `move` has a member child, so `addable` cannot be used (see UNDECIDED U5)
- thread.lm2:Thread\item_now_deadline\children, Thread\item_now\poll_children | R8 | unchanged | already a resumable per-child pass (`stop\request` keeps the first stamp, `cycle\close` is idempotent); not turned into check-all-first
- service.lm2:Service\arena_service_target_target_arena\registrable | R7 | new pure check = today's conditions of `register` before its first change: `arena/fields/target/target_arena` zero, `Arena\arena_address\owns_value(target_arena; target)`, `is_thread`, `\thread\service` already set (duplicate if it is this service, invalid otherwise), count overflow (full), `key\row(service; target) != 0` (duplicate) | the duplicate-by-row test used to run AFTER the growth `allocation\reserve`: a refused registration could grow the registry. Test mail.lm2 code 113 (a registry of exactly full capacity) fails on the old method (entries length 8 instead of 4)
- service.lm2:Service\arena_service_target_target_arena\place | R7 | new, no checks: `allocation\reserve` growth (first change), `point\lower`, row creation and fill, insert with memmove, `count + 1`, `\thread\service := service`. The test `at > \fields\count` is dropped | `point\lower` returns an index <= count by construction (kernel invariant, R1). The refusals left (`status\full`) are memory only (see below); `allocation\reserve` is not split: its other refusals are arithmetic impossibilities of the doubling, and it is the first step of `place`
- service.lm2:Service\arena_service_target_target_arena\register | R7 | now `registrable()` then `place()` | composite
- service.lm2:Service\service_target\unregister | R7 | unchanged | it does not allocate; presence = `key\row`
- ownership.lm2:Ownership\destination_source_to_int\splice | R7 | new, unchecked: the body of `attach` after its `preflight` (chain appends, schedule slot arena := 0 for a thread owner, chunk lists, root words cleared) | the change form; `preflight` untouched (still holds `arena\valid_chain` on both arenas)
- ownership.lm2:Ownership\destination_source_to_int\attach | R7 | now `preflight()` then `splice()` | composite
- child.lm2:Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve | R3 registry restore | DATA line `@c.lmx: registry 0` removed; `entry\registry := ...` removed. Signature now `(parent; source_arena; child_arena; result; graph; eternal_roots; limit)` | the child registry is the parent's own `Thread\item_to_ref_lmx\service(parent)`. `entry\registry` is written nowhere; agent C removes `ReservationFields.registry` from layout.lm2 (until then `RuntimeRecords\item\complete(row)` finds the unwritten `registry` slot null and `reserve` returns 0: layout.lm2 and this file must land together)
- child.lm2:Child\parent_arena\publishable | R7 | new pure check: parent fields and arena (as before); for each prepared row: the child record usable and the child arena set (the first loop of the old `publish`), `Thread\arena_parent_child\addable(arena; parent; child)`, and when `Thread\item_to_ref_lmx\service(parent)` is not 0 `Service\arena_service_target_target_arena\registrable(arena; registry; child; child_arena)`. Between rows it checks only that no child stands twice (loop over the later rows by identity) | each row is checked against the state before the first row; two rows touch each other only through the same child. Memory exhaustion is not checked. The duplicate-row loop is kept as the brief says although `reserve` makes a fresh child per row (U2)
- child.lm2:Child\parent_arena\commit | R7 | new, no checks and no rollback: per row `Thread\arena_parent_child\append`, `Service\arena_service_target_target_arena\place` into the parent's registry if it is not 0, the child's `result` is written, the row is unlinked from the prepared list. The old rollback (unregister + remove for the first `joined` rows) is deleted | the only refusals are the memory refusals of `append`/`place`; they are returned (`status\invalid`) so that no caller goes on as if published; the rows done before are already unlinked, the others stay prepared (resumable, no partial row except `place` after `append`, see below)
- child.lm2:Child\parent_arena\publish | R7 | now `publishable()` then `commit()` | composite
- child.lm2:Child\parent\droppable | R7 | new pure check: parent fields; every row's arena `Ownership\arena\releasable` (the first loop of the old `drop_prepared`) | the mail close of each row has no pure check form: U1
- child.lm2:Child\parent\discard | R7 | new, no checks except the result of the mailbox close: per row `ThreadMail\arena_item\close(arena; child)` (refuses before it changes anything), `Arena\arena\release(arena)`, row unlinked | `Ownership\arena\release` (check + release) replaced by `Arena\arena\release`: `droppable` already did the `releasable` check
- child.lm2:Child\parent\drop_prepared | R7 | now `droppable()` then `discard()` | composite
- child.lm2:Child\parent_arena_child_arena_message\attachable | R7 | new pure check: `fields` ok (arena 0 / message fields), `handoff_ready` set, `Ownership\destination_source_to_int\preflight(parent_arena; child_arena)` (any refusal maps to invalid, as before) | the checks of the old `attach`
- child.lm2:Child\parent_arena_child_arena_message\hand | R7 | new, no checks: `Ownership\destination_source_to_int\splice`, `Arena\arena\release(child_arena)`, ok | the old trailing `Ownership\arena\release(child_arena)` could not refuse: `preflight` already refused a source with execution roots and `splice` clears `source\root`; its status is therefore always ok
- child.lm2:Child\parent_arena_child_arena_message\attach | R7 | now `attachable()` then `hand()`; always returns 0 or invalid (was 0, invalid, or the release status) | composite
- turn.lm2:Turn\item_now_body_status\finish | R7 | success path: `Child\parent_arena\publishable(item; arena)` (return 1 on refusal), then `Post\box_to_int\publish(mail)`, then `Child\parent_arena\commit(item; arena)` (return 1 on refusal). Discard path: `Child\parent\droppable(item)` (return 1), then `Post\box_to_int\discard(mail)`, then `Child\parent\discard(item)` (return 1). The call `Child\parent\drop_prepared(item)` after a refused publish is deleted. The results of `Post\box_to_int\publish/discard` are not tested (they refuse only for a null/malformed box and `\fields\mail != 0` was checked on entry). Boundary order publication, poll, stop is unchanged | a refused boundary changes nothing; the letters are no longer published before the children refuse. See U3
- kernel/arrays.lm2 | - | no change | `Thread\parent_child\remove` needs nothing from it

### Where the only possible refusal is memory exhaustion (out of scope for R7, no code added)

- Thread\arena_parent_child\append: `Arrays\arena_item_count\resize` (growth of the children array)
- Thread\child_parent\move: the same resize (it is the first change, before `pair\remove`)
- Service\arena_service_target_target_arena\place: `allocation\reserve` (growth of the entries, plus the arithmetic limit of the doubling), `RuntimeRecords\arena_parent_count\create_shape` of the row, `RuntimeRecords\item\complete(row)`
- Child\parent_arena\commit: through `append` and `place`. A row is unlinked from the prepared list only after both succeeded; if `place` fails after `append` of the same row, the child is a member but not registered, the row stays prepared, and a retry of `publish` is refused by `addable` (already a member). This is the only partial state left, and only on memory exhaustion
- Child\parent\discard: none from memory; see U1 for the mailbox close

### Remaining notes

- After `Thread\parent_child\remove` the array keeps its allocation; the recorded capacity (`reserve` table) is not updated because that would allocate. If no reserve row existed the capacity read by `Arrays\arena_item_result\read` is the new, smaller length, so the next growth reallocates once. Correct, only conservative.
- Tests that call a changed signature and are in agent C's files: `tests/executor.lm2` lines 37 and 58 pass `(cast: (@c.lmx) \fields\service)` before `1000U` to `Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve`; with the new signature that argument must go.
- Callers in agent C's kernel files of methods whose behaviour changed: `executor.lm2:45` (`reserve`, registry argument), `executor.lm2:115, 253` and `orphan.lm2`, `settle.lm2` (`Thread\parent_child\remove`: no longer refuses when the parent's schedule arena is 0 or the arena does not own the children array; it still refuses a non-member), `settle.lm2:115` (`Child\parent_arena_child_arena_message\attach` returns 0/invalid only).

### Tests

- tests/ownership.lm2 refused_publish: the two `reserve` calls lose the `registry` argument. Added: `Child\parent_arena\publishable` refuses and `publish` changes nothing (the children array keeps `storage` 0 and length 0; the old rollback allocated it) (916, 917); `Child\parent\droppable` refuses while a token is held and the mail of the first row stays open (919).
- tests/ownership.lm2 registered_publish (new, codes 931-944): `publishable` refuses a prepared list in which one child stands twice (935), refuses when a child is already registered in the parent's registry (937, nothing changes: no membership, population 2); `publish` then registers every child in `Thread\item_to_ref_lmx\service(parent)` (941), in prepared order (940).
- tests/ownership.lm2 handoff (new, codes 951-961): `Child\parent_arena_child_arena_message\attachable` refuses (flag 0, execution roots held, same arena, arena 0) and `attach` changes nothing (953, 955, 956); `hand` and `attach` move the message into the parent arena (958, 959); `Ownership\destination_source_to_int\splice` after `preflight` (960), then `Ownership\arena\release` of the emptied source (961).
- tests/thread.lm2 shrinking (new, codes 90-100): `Thread\arena_parent_child\addable` refuses self, arena 0, a foreign arena and a member, changes nothing; `append` and `add`; `Thread\parent_child\remove` shrinks in place (same `storage`, `length - 1`, slot cleared, child's parent 0), works with the parent's schedule slot 0, refuses a non-member without a change.
- tests/mail.lm2 registry (78, 79, 104) and full_registry (new, 110-118): `registrable` is pure and gives ok / duplicate / invalid; a refused `register` in a full registry does not grow it (113); `place` grows it by one doubling (115).
- Not tested separately: the `owner_refused` branch of `addable` (it is the same `Reparent\child_proposed\preflight` expression that `Thread\child_parent\move` already exercises in tests/ownership.lm2 transition, codes 307, 312).

### UNDECIDED

- U1 `Child\parent\droppable`: there is no pure check form for the mailbox close. `Post\arena_box_to_int\close` checks every inbox donor and the private arena with `Ownership\arena\releasable` under the mailbox monitor and refuses before it changes anything, but it has no separate form and the monitor is taken inside it; `ThreadMail\arena_item\close` is its caller. I did not invent a second form. `droppable` therefore checks only the row arenas; `discard` calls `ThreadMail\arena_item\close` per row as the first change of that row and returns its refusal (rows before stay dropped and unlinked, the others untouched, like R8). The question: should `Post` get a pure `closable` (donors + private arena, monitor held only for the reading), or is the refusal of a prepared child's mailbox an invariant (a prepared child was never published, so its inbox is empty and its private arena has no execution roots) that is not checked?
- U2 `Child\parent_arena\publishable` duplicate-row loop: the brief asks for it; by construction `reserve` creates a fresh child for each row, so a row twice is a corrupted list, which R1 treats as an invariant (tests check invariants). Kept and tested (935). Remove it (and test 935) if R1 is to win.
- U3 `Turn\item_now_body_status\finish`: the ruling table row "NEEDS turn.lm2:32 - on a refused publish `drop_prepared` is called (CORE 7)" is replaced as the brief says: a refused publish changes nothing and the prepared list stays on the parent. Who discards it afterwards? Today nothing in the boundary does; the parent's close (`drop_prepared` by the executor/settle) would. If CORE 7 "failure discards unpublished work" is meant for a refused publication too, the discard has to be the caller's decision after the refusal, not a part of `finish`.
- U4 `Child\parent_arena\commit`: whether a memory refusal in the middle should return a status at all (done: `status\invalid`, rows before are unlinked) or be ignored like the brief's "do not add code for it". I returned it because ignoring the result of `append` would continue after a failed growth.
- U5 `Thread\child_parent\move` repeats the arena/children/overflow checks of `addable` (they were repeated before this round too). One shared check would need a method that is not in the naming contract (for example `membership\room(arena; parent)`); not added.


## C: executor, orphan, settle, реестр детей


Paths are relative to ``. Line numbers are those of the working tree before this round.
Copies in this folder (full files, started from the working tree): `kernel/executor.lm2`, `kernel/executor_mail.lm2`,
`kernel/orphan.lm2`, `kernel/settle.lm2`, `kernel/layout.lm2`, `tests/executor.lm2`, `tests/executor_mail.lm2`,
`tests/ownership.lm2` (orphan cases only), `tests/thread.lm2` (settle cases only). No CR, no tabs. Nothing was translated or run.

Methods this round calls that P provides (exact names and argument orders of the naming contract): `Thread\arena_parent_child\addable(arena parent child)`,
`Thread\arena_parent_child\append(arena parent child)`, `Thread\parent_child\remove(parent child)` (in place), `Service\arena_service_target_target_arena\registrable(arena service target target_arena)`,
`Service\arena_service_target_target_arena\place(arena service target target_arena)`, `Child\parent_arena_child_arena_message\attachable(parent_arena child_arena message)`,
`Child\parent_arena_child_arena_message\hand(parent_arena child_arena message)`, `Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve(parent source_arena child_arena result graph eternal_roots limit)`.
All other callees exist today (checked by name): `Service\service_address_to_ref_lmx\find`, `Thread\parent_child\contains`, `Ownership\arena\releasable`, `Arena\arena\release`,
`Service\service_target\unregister`, `Service\service_to_int\release`, `ExecutionRoots\arena_token\release`, `Orphan\ledger_to_int\release`, `Settle\item_arena_deadline\one_level`,
`ThreadMail\arena_item\close`, `ProcessDeadline\item\disarm`, `Service\arena_service_target_target_arena\register`, `Manager\item_schedule\add`, `Schedule\item_now\wait`.

file:method | rule | what changed | why

### C1. Registry restore

kernel/layout.lm2:ExecutorFields (79) | G3 child registry, R3 | field `parent_service` removed | the stub is registered nowhere; one registry per runtime, as the former `root\service`
kernel/layout.lm2:ReservationFields (93) | G3 child registry, R3 | field `registry` removed | the registry of a child is its parent's own, read by `publish` from `Thread\item_to_ref_lmx\service(parent)` (P)
kernel/executor.lm2:configuration\open (41-45) | R3 | the stub's `Service\arena\create(parent_arena)` and its null test go; `reserve(parent parent_arena arena 0 parent_graph 0 turn_limit)` has no registry | the former open created one service, in R0's arena
kernel/executor.lm2:configuration\open (59-65, new) | R3 | after `service` and `orphans` exist, `Service\arena_service_target_target_arena\register(arena service thread arena) != Service\status\ok` runs `cleanup\allocation` and returns 0 | former `lmx_root_open_graph` 217-225: `lmx_service_open` then `lmx_service_register(@root\service, root\thread, @root\arena)`, right after R0 became the stub's child
kernel/executor.lm2:configuration\open (70) | R3 | the write of `fields\parent_service` goes | the field is gone
kernel/executor.lm2:cleanup\allocation (103-126) | R3 | NO CHANGE | it unregisters through the thread's own backref `\fields\service`, which is now R0's own service; the one registry needs no other path
kernel/executor_mail.lm2:settings\post (109) | R3 | `Service\service_address_letter_letter_arena\post((cast: (@c.lmx) \fields\service), ...)` instead of `\fields\parent_service` | R0 is found in the service it is registered in; `MISSING` still means the service released the letter's arena (111-113 unchanged)

### C2. Executor\item_to_int\close

kernel/executor.lm2:owner\close (212-231) | R7 | `Ownership\arena\releasable` for parent_arena and canonical stand BEFORE `arm` (nothing has changed); for R0's arena it stands after `terminal\finish` and before `state := closed`; then `Arena\arena\release` x3 without checks, `return: 0` | the ruling: check before `closed`, then release without checks. R0's arena is releasable only after the finish releases the root token (an earlier step establishes it), so its check cannot come earlier (see UNDECIDED U4). parent_arena and canonical are not touched by any earlier step, so their checks come first
kernel/executor.lm2:owner\close (218-219) | R2, R3 | `ProcessDeadline\item\disarm(watchdog)` is a statement; the result is not read | ruling G5 executor:210-212: disarm has no refusal; the former disarm was void. Disarm is also called on the refusal path of the finish, as before
kernel/executor.lm2:owner\close (215-217) | R7 | `arm` stays | `watchdog = 0` refuses before anything changed

### C3. Executor\item_deadline\finish

kernel/executor.lm2:terminal\finish (checks) | R7 | `Service\service_address_to_ref_lmx\find(service thread) = 0 || Thread\parent_child\contains(parent thread) = 0` return 1 before anything changes | the presence checks of the unregister and the remove below, which have no checks of their own. The former guard `\thread_fields\service != 0 &&` (R0 not registered is a legitimate none) goes: R0 is registered at open (C1), so not registered is a broken state and refuses
kernel/executor.lm2:terminal\finish (changes) | R7, R8 | order: `Orphan\ledger_to_int\release`, R0 `running := 0`, `Settle\item_arena_deadline\one_level` (R8, may refuse at child k, resumable), stub mail close, R0 mail close, then only forms without checks: `Service\service_target\unregister(service thread)`, `Thread\parent_child\remove(parent thread)`, `Service\service_to_int\release(service)`, `ExecutionRoots\arena_token\release(arena token)`, `\fields\root_token := 0` | the brief's order, with one difference: the stub's mailbox closes before R0's (see UNDECIDED U2)
kernel/executor.lm2:terminal\finish (`Orphan\ledger_to_int\release`) | R7, R1 | kept as the first change, no pure check form added | its refusals are `fields = 0` (the executor's own ledger) and a member of R0's children that is not a Thread record: both kernel invariants (R1, R7 exemption). It is a pass over the children that only clears marks: a refusal at child k leaves earlier children cleared, and the next call clears them again (R8 shape). Not UNDECIDED, listed for confirmation
kernel/executor.lm2:terminal\finish (`Service\service_to_int\release`, `ExecutionRoots\arena_token\release`) | R7 | called without reading the result | their only refusals are `count != 0` of the service (established by the earlier steps: every child unregistered by settle, R0 unregistered just before) and a token that is not in the arena's chain (a kernel invariant). "Release possibilities" therefore need no check. The `token != 0` guard stays (token 0 = already released: a legitimate none)
kernel/executor.lm2:terminal\finish (`Service\service_to_int\release(parent_service)`) | C1 | goes with the stub's service | one registry

### C4. executor_mail host take

kernel/executor_mail.lm2:host\take (255-257) | R1 + R7 | NO CODE CHANGE; the question is UNDECIDED U3 | the token retain refuses for two reasons only: a broken invariant (arena without root, the letter not owned) and a failed allocation of the token record (out of R7 scope). It does not refuse a broken caller, so R1 does not remove it. Retaining BEFORE the take is impossible with the mechanism: `ExecutionRoots\arena_value\retain` requires `Arena\arena_address\owns_value(arena letter)`, and for a letter with a donor arena (every reply, `ExecutorMail\item_code_output_output_count_error_error_count\send`) the take is what attaches the donor into `arena`

### C5. orphan.lm2

kernel/orphan.lm2:adoption\adopt (72-103) | R7 | all checks first: arena and child_arena non-null, `Thread\parent_child\contains(previous child)`, `Thread\arena_parent_child\addable(arena owner child)`, `Service\arena_service_target_target_arena\registrable(...)` when `registry != 0 && \thread\service = 0`; then the changes: `Thread\parent_child\remove(previous child)`, `Thread\arena_parent_child\append`, `Service\arena_service_target_target_arena\place`, `Schedule\item_now\wait`, `Manager\item_schedule\add`, the orphan marks. `previous_arena` and the whole rollback (77-99) go | no rollback: the checks stand before the child leaves its previous parent
kernel/orphan.lm2:adoption\adopt (`Manager\item_schedule\add`, `Schedule\item_now\wait`) | R7 | called without a check before and without reading the result after | read: `Manager\item_schedule\add` only validates and binds the manager's owner: it refuses when the manager or slot record is bad, when the child has no parent, when the manager is bound to another owner, or when the child is not a member of its parent. After `append` the child IS a member of the owner (established by the earlier step); the manager is the owner's own (`Thread\item_to_ref_lmx\manager(owner)`, bound at creation); the schedule is valid because `child_arena` was read through it. `Schedule\item_now\wait` refuses only a bad slot record (the same fact)
kernel/orphan.lm2:adoption\adopt (`Reparent\child_proposed\preflight`, 67-71) | R3 | kept | the explicit call keeps the mapping the former had (owner refusal = `owner_refused`, anything else = `invalid`). `Thread\arena_parent_child\addable` repeats the same preflight inside (contract of P): a second scan of the graph, no behaviour difference
kernel/orphan.lm2:reclamation\reclaim (108-136) | R7 | checks first: null arena, `Thread\parent_child\contains(owner child)`, `Ownership\arena\releasable(arena)`, `Service\service_address_to_ref_lmx\find(registry child)` when `registry != 0`; then the changes: lane join, mail close (when `mail != 0`: first irreversible step after the join, refuses before it changes), `Service\service_target\unregister`, `Thread\parent_child\remove`, the three marks, `Arena\arena\release(arena)`, counter | the ruling: `releasable` before the detach and the flags. The join stays the first change: it is the exit stage and idempotent (`\slot\lane` is 0 after it); `children count` and `lane_ended` stay as the readiness conditions
kernel/orphan.lm2:cycle\maintain | R3 | NO CHANGE | ruling: the restored null message refusal stays. Per orphan it is a pass (R8): a refused reclaim returns invalid and leaves earlier orphans reclaimed
kernel/orphan.lm2:owner\release | R8 | NO CHANGE | see C3

### C6. settle.lm2

kernel/settle.lm2:closing\one_level (43-45) | ASK-5, R3 | the three orphan-mark resets are removed | settle writes no orphan marks; only adoption and reclaim write them (the former `lmx_settle_close_one_level` has none). Consequence below (N2)
kernel/settle.lm2:pair\one (96-119) | ASK-7, R7 | checks first, all after `success` is read: `registry != 0 && Service\service_address_to_ref_lmx\find(registry target) = 0`, `Thread\parent_child\contains(owner target) = 0`, then `Ownership\arena\releasable(child_arena)` on the success path or `Child\parent_arena_child_arena_message\attachable(into child_arena target)` on the other; changes: `ThreadMail\arena_item\close(child_arena target)` FIRST (refuses before it changes), then `Service\service_target\unregister`, `Thread\parent_child\remove(owner target)`, `Arena\arena\release(child_arena)` plus the `result` reset, or `Child\parent_arena_child_arena_message\hand(into child_arena target)`. All restore / re-register / `Thread\arena_parent_child\add` rollback code goes | the ruling: the mail closes first among the changes. The join of the lane and the settling of the child's own children stay before the checks: they are the exit stage and an R8 pass (idempotent per child), not part of the transfer
kernel/settle.lm2:cycle\children, closing\one_level | R8 | NO CHANGE: both are resumable per child | `children`: a refusal at child k returns at k; children before k are settled and out of the array, the others are untouched; the next call polls again (stop requests are idempotent: `stopped` is kept, the deadline is published once) and continues. `one_level`: a refusal at child k leaves children before k stopped, recursed and `handoff_ready`; the next call repeats the stop (idempotent), the recursion (a settled level has no members left) and the flag store. A joined child is not joined again: `RunningLane\schedule\join` returns ok when `\slot\lane = 0`. In `pair\one` the refused steps leave the child joined, which is the idempotent state

### C7. Tests (cases that fail without the change)

tests/executor.lm2:R0 (lines 37, 58) | registry | both `reserve` calls lose `(cast: (@c.lmx) \fields\service)` | the signature
tests/executor.lm2:R0 (new, return 240) | registry | after open: `service` found for R0, `\thread\service = service`, stub's `service = 0`, population 1 | R0 registers itself in its own service; the stub nowhere
tests/executor.lm2:R0 (new, 241, 242, 243) | registry | the published child is in R0's service (population 2, backref); after each settle the population is back to 1 | children follow their parent into one registry with no registry argument
tests/executor.lm2:R0 (new, 246-248) | R7 | R0 unregistered by hand: `Executor\item_to_int\close` returns nonzero, state still `opened`, both mailboxes open, R0 still in the stub, root token still held, `running` unchanged; then R0 registered again | the former code skipped the unregister (service backref 0) and closed everything; the new finish refuses before it stops R0
tests/executor.lm2:R0 (new, 244, 245, 249) | R7 | a token held in the parent arena: close returns nonzero before the watchdog or the finish, nothing changed; then the token is released and the final close returns 0 (223) | the former close ran the whole finish and then refused at the release of the parent arena
tests/executor_mail.lm2:run (new, 28-31) | registry | R0 found in `\fields\service` and its backref set; R0 unregistered: `ExecutorMail\item_argc_argv\post` returns nonzero, the inbox stays empty; R0 registered again | the post goes through R0's own service (`parent_service` would not notice R0 leaving `service`)
tests/thread.lm2:suite\settle_refused (new, 86-92) | R7 | a finished child with a token held in its arena: `Settle\parent_parent_arena_child_now\one` is invalid, the mail is still open, the child is still a member of the parent; the same for a service backref without a row; with nothing refusing the pair finishes and the parent has no members | the former `one` closed the mail first and then unregistered, removed and tried to release, restoring by hand
tests/ownership.lm2:orphan\run (new, 720-722) | R7 | token held in the orphan's arena: `Orphan\ledger_now\maintain(ledger 110U)` is nonzero, the orphan is still a member, still registered, mail open, marks set, counters unchanged; token released, the original reclaim assertion (710) follows | the former reclaim detached the child, cleared the marks, closed the mail and then refused at the release
tests/ownership.lm2:orphan\run (new, 723-728) | R7 | two children of `previous`; the first is given a registry row by hand so its registration is a duplicate: `adopt` is nonzero and the child is still at index 0 of `previous` (index 1 is the other), the owner has no members, the ledger counts 0, no mark | the former rollback appended the child at the END of `previous`. DEPENDS ON U1
tests/ownership.lm2:refused_publish (536, 537) | registry | NOT edited here: `reserve(..., 0, 1000U)` must lose one `0`; P's file region | P changes `reserve`; the lead merges
ASK-5 | none | no dedicated test | with marks left on a child, `one_level` does not end (`cycle\children` skips orphans), so a test of "settle leaves the marks" cannot terminate; the existing test 713-715 (release first, then `one_level`) stays the baseline

### Notes (not decisions)

N1. Places where an allocation inside a change step remains the only possible refusal (out of R7 scope, no code added): `Thread\arena_parent_child\append` (resize of the children array), `Service\arena_service_target_target_arena\place` (growth, row), `ExecutionRoots\arena_value\retain` in `host\take` (token record), `ProcessDeadline\arena_deadline\arm` (record, thread; refuses before any change), every allocation in `Executor\chunk_size_turn_limit_close_limit\open` (its cleanup stays: a failed open frees what it built). I/O: the fwrite of `output\write` in `host\take` (after the letter is taken).
N2. `Settle\item_arena_deadline\one_level` on an owner whose children still carry orphan marks does not terminate (`cycle\children` skips orphans, the level never empties). `terminal\finish` clears the marks first (`Orphan\ledger_to_int\release`), as the former close did. The other caller, `Thread\item_entry_now\turn` (stopped branch), does not; the former `lmx_thread.lm2:738` called it the same way. Only R0 owns an orphan ledger. Not changed.
N3. The refusal tests of C7 hold a token with `ExecutionRoots\arena_value\retain(arena, (cast: (@byte) held))` where `held` is a record of that arena, the pattern of tests/executor.lm2 line 32-33.

### UNDECIDED

U1. `Thread\arena_parent_child\addable` vs adoption (CONTRADICTION in the contract, minimal example). The contract gives `addable` the refusal `\fields\parent != 0` (today's `add`, thread.lm2:237). In `Orphan\ledger_child_registry_now_limit\adopt` the child's parent at check time is `previous` (not 0): the adoption leaves `previous` as a CHANGE (`Thread\parent_child\remove`, which sets the parent to 0) that stands after all the checks. So `addable(arena owner child)` called in the check phase refuses EVERY adoption (tests/ownership.lm2 703 and 712 would fail). The condition "the child has no parent" is established by the earlier step `remove` of the same operation, which R7 does not check. Proposal (P's file, the lead decides): `addable` does not test `\fields\parent`; the composite `Thread\arena_parent_child\add` tests it itself before calling `addable` (publish rows are parentless by construction). Until then adopt is written as the brief says and cannot pass.
U2. Two mailbox closes in `terminal\finish` (the stub's and R0's). Neither has a pure check form (`Post\arena_box_to_int\close` checks its donors under the monitor and changes in the same call; no `closable`), and the brief lists only one irreversible step. I could not put both before every other change. Chosen order: stub's mail first, then R0's; each refuses before it changes anything, `mail = 0` is "already closed" and skipped, so a refusal of either leaves a state that a second `close` completes (R0 is still registered and a member, so the finish checks pass again). The brief's order (R0's mail, unregister, remove, stub's mail) would leave a stub-mail refusal after R0 is unregistered and removed: the retry then refuses forever at the presence check. QUESTION: add `Post\arena_box_to_int\closable(box)` (post.lm2 or thread_mail.lm2, owner: nobody this round) so both closes are checked before R0 is stopped, or accept the order above?
U3. Host take: retaining the token before the take (ruling G5 executor_mail:259-261). Contradiction: the ruling asks for "retain before the take, release if the take fails", but `retain` needs the letter owned by the arena, and the take is what makes it owned (donor attach). A peek (`Post\arena_box_to_ref_lmx` or `Post\arena_box_parent\inbox`) gives the address, not the ownership. Options: (a) leave as is: the only refusal left is the allocation of the token record (R7 note: out of scope, listed in N1); (b) a new pair in execution_roots.lm2, `reserve` (allocate an unlinked token record before the take) and `bind` (link it with the value after the take, no allocation): then the letter is never lost. I made no change; the lead decides between (a) and (b).
U4. `Executor\item_to_int\close`: R0's arena `releasable` stands AFTER `terminal\finish`, because the finish releases the root token (an earlier step establishes it). If a foreign token is held in R0's arena, the close refuses after R0 has been closed and unregistered, and a second `close` refuses at the finish check (R0 is not registered): a stuck executor. Only a broken caller can do it (the host closes between steps; the tests release their tokens). A pure form "releasable if the executor's own token went" (the chain is exactly the root token) would remove it, but it is a second check form of the same operation (R7). Followed the ruling literally.
U5. Two places where the brief asks for a check that I did not add because R7 exempts it, for confirmation: (i) `Manager\item_schedule\add` / `Schedule\item_now\wait` in adopt (see C5); (ii) the "release possibilities" of the service and the token in finish (see C3).

# Третий круг (S39): выделение памяти первым изменением, сброс списка после отказа, метка остановки

Решения Opus — [RECONCILIATION-RULINGS.md](../../design/plan-first-item/RECONCILIATION-RULINGS.md#s39), уточнение R7: выделение памяти — первое
изменение операции; резерв видимого состояния не меняет; где выделение не может идти первым, место перечислено ниже; отката нет.

| Место | Решение | Что сделано |
| --- | --- | --- |
| Публикация ребёнка: рост массива членов и реестра | первое изменение — резерв ёмкости | `Child\parent_arena\provide(parent arena)` резервирует ёмкость массива членов (`Arrays\arena_item_count\reserve`) и реестра (`Service\arena_service_need\reserve`) на все строки. и готовит запись регистрации каждой строки со всеми полями (`Service\arena_service_target_target_arena_to_ref_lmx\prepare`; запись ждёт в поле `registration` строки `ReservationFields`). `publish` = `publishable` + `provide` + `commit`. `commit` ничего не выделяет: `Thread\arena_parent_child_row\append` присоединяет готовую запись (`Service\service_row\attach`), отказывать нечему (A2) |
| Перенос при усыновлении | то же | `Thread\child_parent\move`: проверки (`Thread\arena_parent_child\addable`), затем всё, что перенос выделяет: ёмкость и реестр у нового родителя вместе с записью регистрации (`Thread\arena_parent_child_to_ref_lmx\prepare`) и строка ёмкости массива прежнего родителя (`Thread\parent_child\keep`); затем `Thread\parent_child\remove` и `Thread\arena_parent_child_row\append`, которым отказывать нечему. `Orphan\ledger_child_now_limit\adopt`: все проверки, затем то же выделение (первое изменение), затем `remove`, `append`, `Schedule\item_now\wait`, `Manager\item_schedule\add`, метки сироты (A2) |
| «`reserve` массивов» | в `arrays.lm2` метода, обеспечивающего ёмкость, не было: была только запись ёмкости `Arrays\arena_item_capacity_count\put` | `Arrays\arena_item_count\reserve(arena item count)` — ядерный аналог `sys\reserve(S, n)`: ёмкость динамического массива не меньше `count`, длина и элементы не меняются. Рост в `Arrays\arena_item_count\resize` идёт через него. Внутри группы `size` имя `reserve` — этот метод, поэтому путь к группе записи ёмкости записан полностью (`Arrays\arena_item_capacity_count\put`); проверено на маленькой программе: короткий путь перехватывался методом |
| После отказа publish | сбрасывает turn | `Turn\item_now_body_status\finish`: при отказе `publishable` или `provide` вызывает `Child\parent\drop_prepared` и возвращает 1, как `executor.lm2`. Сам `publish` при отказе ничего не меняет. Провизия идёт до публикации ящика, поэтому письма не уходят в `outbox`, когда публикация детей отказала. Тест `refused_turn` (tests/ownership.lm2, коды 971–978) |
| Удержание токена до взятия письма | без изменений | см. список ниже |
| Метка остановки в `thread.lm2` | остаётся форма черновика (метка + 1), `changed` | остановка при показании 0 читается как «остановлен»; тест уже есть: `zero_time` (tests/thread.lm2, коды 70–77, проверка метки — код 74); тот же дефект, что в ASK-3 (`Clock\stamp_now\read`, тест tests/running.lm2 код 28) |
| `Post\arena_box_to_ref_lmx\take_nodes` | без изменений | после отказа выделения поля остаётся запись без связей; на неё ничто не ссылается, сборщик её освобождает, видимое состояние не меняется |

Тесты: `tests/arrays.lm2` (коды 26–30: резерв не меняет длину и элементы, рост внутри резерва ничего не выделяет), `tests/ownership.lm2`
(`registered_publish`: `provide` ничего видимого не меняет, `commit` не перевыделяет массив членов и записи реестра, коды 945–946; `refused_turn`).

## Выделение, которое не может идти первым (перечень по R7)

- `ExecutorMail\item_out_err_code\take`: запись токена `ExecutionRoots\arena_value\retain` создаётся после взятия письма, потому что токен требует письма, которым уже владеет арена
  (`Arena\arena_address\owns_value`); отказ возможен только из-за нехватки памяти на запись токена.
- Снято в A2: запись о регистрации (`Service\arena_service_target_target_arena_to_ref_lmx\prepare`) больше не создаётся посреди прохода. `Child\parent_arena\provide`,
  `Thread\arena_parent_child\add`, `Thread\child_parent\move` и `adopt` делают её со всеми полями до первого изменения, `commit` и `Thread\arena_parent_child_row\append` только
  присоединяют готовое. Тест `run_refused_allocations` (tests/ownership.lm2, коды 1100–1300) отказывает по очереди каждое такое выделение: арене оставляют
  0, 8, 16, … байт и не дают новой порции, пока присоединение не завершится.
- `Post\arena_box_to_ref_lmx\take_nodes`: запись без связей после отказа выделения поля (принято: её освобождает сборщик).
- `Executor`, очистка после неудачного создания (`canonical_parent_arena_arena\allocation`): `Thread\parent_child\remove` вызывается без подготовки строки ёмкости (`keep`), потому что очистка уже
  идёт после отказа выделения (R6: очистка остаётся); обе арены освобождаются следом.
- Остальные места, где отказ возможен только из-за памяти (`Service\arena_service_target_target_arena\place` в `register`, одношаговые формы, `Thread\parent_child\remove` отдельно от составной
  операции), выделяют до видимой записи; их отказ ничего не меняет. Составные операции с `remove` (`move`, `adopt`, `reclaim`, завершение ребёнка в `Settle`, остановка R0 в `Executor`) готовят строку ёмкости
  массива, который сжимается, — `Thread\parent_child\keep` — до первого изменения (A7 внутри A2).
