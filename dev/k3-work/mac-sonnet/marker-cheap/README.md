# marker-cheap (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 216 (db1799ad2a): `interpreter.lm2`, one place (`is_type`).

`is_type` is asked for every cell of a group and its search classifies every cell: in a group of hundreds of methods that is nearly all of the
time (`family_types` by 216's own tool: 73 s of processor, 97 % of the samples in `is_type`). It now first asks cheaply whether a declaration
of the group bears the name at all: `family_types` 8 s, `family_types_control` 9 s, their values 0 and 1 as the rows ask.

**Proven on macOS over 216, together with `../second-count-3` and `../iterate-native`**: generations equal, interpreter_check 0 failed,
MAIN SAME, 38 of 38 cases of the build's checks, 119 of 119 refused_* and interpreter_* rows, the own count without a wrong value and with no
program past its 20 s.

**Calls of translating the kernel** (one tool, the sources differ): this change alone over 216: 2320861149 → 2323272881 (+0.10 %). In the run
with all three shares: 2319638294 → 2330814021 (+0.48 %), where the two other shares alone had given −0.04 % in the run before. Two counts of
the same sources by the same tool differed by 0.05 %; the rest of the difference I have not explained.
