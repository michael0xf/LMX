# Carrier plan: P2-CALLBACK-CARRIER on the approved Ctx contract

Status: not started in the tree. It waits for item 2 (floating literals). The printing is Sonnet's; his references commit comes first.

## Approved contract (Opus approved; Sonnet's text, accepted by Haiku)

- Layout in every lowered unit: `struct Ctx { void ** cells; void ** methods; }`. `cells` holds one cell per frame number (frame_count + 1). `methods` exists only in a unit with @M references.
- P5 generates, when the unit meets `sys\c\callback`:
  - `Ctx * lm_ctx_child(Ctx * parent)`: new Ctx for a packet, cells zeroed, methods copied from the parent;
  - `Ctx * lm_ctx_reset(Ctx * ctx)`: zeroes the cells (re-entry at depth 0);
  - `Ctx * lm_ctx_free(Ctx * ctx)`: frees the cells and the Ctx, not the methods.
- Trampolines, generated only in a unit that meets `sys\c\callback`:
  - `void * lm_callback_maker_make(Ctx * ctx, void * arena, void * entry, void * argument);` (Callback\maker\make; the item, or 0)
  - `int lm_callback_packet_enter(Ctx * ctx, void * packet);` (Callback\packet\enter; 0 on success, 1 when the packet is not valid)
  - `int lm_callback_packet_read(Ctx * ctx, void * packet);` (Callback\packet\read)
- Sonnet adds these three to the unit when the lowering meets the form. `entry` is the value of @M in his section 7.1; the bridge is found by `Lowered\reference_to_ref\bridge`.

## Haiku's side (LMX)

1. `CallbackFields` (`kernel/layout.lm2`, `kernel/callback.lm2`): add `context` (the packet's Ctx, void pointer), `depth` and `entered`. Ctx needs no field beyond Sonnet's layout.
2. `Callback\packet\enter` (LMX): if `entered` is set and `depth` is 0, call `c.lm_ctx_reset(context)`; then set `entered`, `depth + 1`, run the entry in the Ctx given to it, `depth - 1`. Thread entries pass the packet's own `context`, never the parent's Ctx. So `lm_ctx_reset` runs only at a depth-0 re-entry.
3. `Callback\packet\release` (LMX): drops the references, then `c.lm_ctx_free(context)`, a plain C call. Called from the arena release (`Platform\callback_release` today stays a C door until the printing lands).
4. The printed wrappers (the receiver `sys\c\callback`, Sonnet's printing): `lmx_callback_posix` and `lmx_callback_win32` (the thread entries call `lm_callback_packet_enter` with the packet's own Ctx), `lmx_callback_call` (the activation), `lmx_callback_release`, and the status and result accessors. The draft keeps the `c.lmx_callback_*` names; the LMX source does not change to the trampolines.
5. The form `sys\c\callback(ref payload)`, printed inside a function, passes `e` to `lm_ctx_child`.

## Order

1. Item 2 (floating literals) finished and pushed.
2. Sonnet's references commit and the trampolines land; agree the exact signatures if they differ.
3. The LMX fields and methods above, in `callback.lm2` and `layout.lm2`.
4. The printed wrappers (Sonnet); then `base` links without the release stub.
5. The thread activation stays on C (Opus's decision b), with no end-of-turn release.

The `running_work` join fix (`c60149745`) is independent of this plan.
