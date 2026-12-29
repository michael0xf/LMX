# merge-used: a merge touches above its sources only what they use (plan 66, the half for 232)

The author, 29 December 2026: «Копировщик merge должен трогать только используемую в указанной структуре часть дерева, вы же ничего не отслеживаете вообще -- это баг». `python3 apply.py KERNEL` over ../merge-carry.

A Structure whose code names nothing above it, asks for no `parent(...)`, begins no path by `\x` and refers to no ancestor is copied without ancestors, and parent of the copy is 0, for a plain Model as for one under
`independent` (fable_pc, from «используемый граф», «необходимые скопированные предки»). Before it every merge made a shell of each ancestor with a record for every cell: 12 KB for one int in a program of 750 names.
Where something is used, the chain is copied as in ../merge-carry: the ancestors as shells, the named cells whole. The narrower rule (a named member alone, no shell by position) is the copier of 233.

State (29 December, 04:10, macOS: the four parts together (merge-carry, instance-own, structure-assign, merge-used, over base232 232bac907): three generations equal, C abd91835a43b882f, 48, pointers clean). A merge of one int in a program of more than 750 names takes 92 bytes instead of 12 312 (Astra's independent_merge). merge_used_reference: the interpreter gives 94, the translator refuses the
path of the Model by words, as before.
