# instance-own: an element of `xs :[2]Model` is a reference, and no declaration makes a Structure for it

The author, 29 December 2026: «Это пример не двух Model, а массива указателей на совместимые с Model структуры» (docs/DECISIONS.md#array-of-structure-holds-references; plan item 64). The rule in full by fable_pc:
a place without a source has no target, the step through it stops by the words of the null pointer on both roads; `sys.resize` adds such places; `[]Model` and `[]@Model` mean the same, `type` answers the
TYPE as written; `xs[1] := @Other` turns the reference, `xs[0] := Other` writes the fields by position into the target; Structures of its own the program writes itself, `merge(@Model, ())`.

**Kernel 232, this part.** `python3 apply.py KERNEL` over the joined tree (dev/k3-work/opus/base232). The hidden copies of the kernels up to 231 stay for flat Models; where the Model holds a Structure of data or
an Array, whose storage every copy would share with the Model silently, the one maker (arrays.lm2 `instance_owner_to_ref_lmx\bare`: declarations and growth, both roads) stops the program by words. No program
of the table, the libraries or the applications has such a Model in an Array without a source (45 declarations, mac-finder 97e0086d5); only the drafts of docs/runtime_server/sljit write one.
`contract.py ROOT`: the paragraph «An Array of Structures» (fable_pc) and the debt of the kernel, in one commit with the kernel.

**Kernel 233, item 64.** Places without a target, the check of the step in compiled code (its price counted), `xs[1] := @Other` on both roads, one road for `[]Model` and `[]@Model` (31 branches:
dev/k3-work/finder/ELEMENT-INSTANCES-232.tsv), our programs rewritten, the makers gone. A bare name of a declared Structure in a list, `[Model Model]`: decided by fable_pc after the count.

State: being proven.
