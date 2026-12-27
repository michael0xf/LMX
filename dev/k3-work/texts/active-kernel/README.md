# The kernel's text calls no method of the program (mac-opus, 26 December 2026)

Over `../active-once`; `layout.lm2`, `unit.lm2`, `walk.lm2`. The question «does a method of this owner reach the caller» is asked for a caller of the program. The text of the kernel that a program carries unchanged is older than the program, so none of its methods calls one of the program's:

- an owner in that text: the answer is no, and nothing is read;
- an owner in the program: the calls that the kernel's groups make are not read.

Where the walk does not know the kernel's part of the root (a tool of the first generation, the kernel's own translation), nothing changes.

Cost by `tools/lmx_dev/translate_cost.sh`, instructions against 223, macOS M1:

| Program | 224 | active-once | with this |
| --- | --- | --- | --- |
| astra_mcp | 17.75 | 1.32 | 1.06 |
| Commander | 16.74 | 1.16 | 1.08 |
