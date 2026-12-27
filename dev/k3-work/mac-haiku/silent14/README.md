# silent14: the silent stop of kernel 225 and its mend (over 677f60eed)

Line numbers are those of the unmended walk.lm2 of 677f60eed (git show 677f60eed:lmx-dev/kernel-3/kernel/walk.lm2).
The silence: in state_step_out_to_int, advance, a callee reached through a path (through != 0) gets its signature asked of its label group when that group differs from the call's group (24796, 24801).
The label group is the owner of the shape the path found (24718 to 24727). When that owner is 0, the ask is ensure(0), the places of container 0; the debugger showed this on kernel 224 (advance calls ensure with container 0 at lmx.c:133763).
ensure(0) finds nothing for container 0 (7572 to 7573), writes "places ...: no memory for the list of places" (7686 to 7689) and returns 0. The call binding then returns 1 with no words (24802 to 24803): the silent stop.
The steps that set out\container to 0 (24486, 24496) are a different thing: the ask uses the label group, not the container.
The mend (five blocks): no ask for a label group of 0 (24796 gets label_group != 0). The argument is then read as the value it is and gives its own words (a field with no value behind a pointer). The places-short returns and the note give words: a true want of memory for real places, a fault of the translator for container 0.
The mend adds no ask and changes no refusal rule. The returns still give 1, and the note keeps only the first form it is given (6636 to 6638).
Apply: python3 -B apply.py KERNELFOLDER (the folder holding walk.lm2). It refuses unless walk.lm2 has the sha256 of 677f60eed, writes nothing on refusal, and prints "applied 5 of 5 blocks".
Checked: on a fresh archive of 677f60eed the result equals the patched copy (walk.lm2 sha256 7878a9e8...); a second run refuses. Evidence: rows/rows-225.tsv, neighbours-225.tsv, build/mac-haiku/lldb-case/.
The four memory places (asks, root, apart, and the note's own text) are reachable only when an allocation fails, that is, only when memory runs short; no legal program reaches them (memory-sites.md).
Four neighbours (interpreter_signature_field, interpreter_signatures, path_through_root, root_method_bare) carry the kernel text in their lmx.lmx; their first difference is the first block of the mend, so they differ only by the version of the kernel text.
