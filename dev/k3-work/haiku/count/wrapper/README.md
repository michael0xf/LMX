# The wrapper of the interpreted count, with mac-opus's three changes (haiku, 24 December 2026)

Copies of `dev/k3-work/mac-haiku/acceptance/acceptance_run.lm2` and `build_wrapper.sh`; the originals in mac-haiku's folder are not changed
(the owner decides where they land). The changes, as asked by mac-opus:

1. `acceptance_run.lm2`: after `root :@KernelLmx (cast: (@KernelLmx) root_read)` the line
   `NativeRows\arena_root_from_to_to_int\bound(arena root 0U length(root) length(root))` (the way a normal run starts, Stub begin).
2. `build_wrapper.sh`: the recipe says `components: kernel` and, on its own line, `packages: test`.
3. `build_wrapper.sh`: the root line is `AcceptanceRun.launched\run(Thread.item_to_ref_lmx\launch(Thread.ref_lmx\current()))`.

The environment of every run of the wrapper must be the one of the acceptance driver's run (tools/lmx_dev/acceptance_by_tool_wsl.sh, the
run line with LMX_KERNEL_TEST_ROOT and LMX_KERNEL_TEST_MODULES): without LMX_KERNEL_TEST_ROOT and LMX_KERNEL_TEST_MODULES some tests return 1.
The count made before these changes ran without that environment and without the line in 1, so its refusals are not final; see RESULT.md.
