# Kernel 221 before its whole table

`kernel.patch` is the state of the join of 221 on Windows (`worktrees/join221`), 26 December, over kernel 220 (`700447ced0`): methods in fields, the block `L2:`, copy and merge, satisfies, the pointer records, the operations. It is for reading and for laying a share of 222 over it on another machine:

    git apply dev/k3-work/opus/join221/kernel.patch

in a clean copy of `700447ced0`, never in the shared checkout. The tests and rows are not in it. It is not proven yet; the kernel on main replaces it, and then this folder goes.

**Look that it was laid.** In a folder that is itself inside a repository `git apply` skips every file outside that folder and still ends with 0. Use `patch -p1 < kernel.patch` in the copy, or `git apply --directory=PATH`, and then `grep -c aimed_methods lmx-dev/kernel-3/kernel/layout.lm2` must give more than 0.
