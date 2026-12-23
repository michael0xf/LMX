# Reproduction of fifth's refusal (haiku, 23 December 2026)
Base: main 97f9f1ea9 kernel (lmx-dev/kernel-3). Two edits, as fifth described:
1. arena_chains_group.patch — kernel/arena.lm2: the group arena_chains (fifth's text, arena_chains_group_fifth.lm2), before arena_to_ref_KernelPages.
2. ownership_splice_call.patch — kernel/ownership.lm2, Ownership splice: four locals donor_first..donor_eternal_last before the links, and the line Arena\arena\reindex(destination) replaced by Arena\arena_chains\adopt(destination donor_first donor_last donor_eternal_first donor_eternal_last).
Translating the kernel (product 1, generation 1, shared translator 97f9f1ea9) with both edits gives exit 11 and the message:
  the unit as the walk left it is refused by L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice
  at the name cast
With only edit 1 (the group, no call): product 1 and product 2 exit 0, equal (the group alone does not refuse).
