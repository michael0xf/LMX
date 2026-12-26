# Root as an owner of places (plan 33; coder; for kernel 225)

Rule (opus, 26 December): a place goes down to a method as a hidden formal when some statement changes it after its declaration (assignment, `@`, `++`, a store through it). Alike for every owner; no split of the root into the program's and the kernel's. A place nobody changes is read as today.

## The fault
`q :int 5` at the root, a method `get` returns `q`, root code `q := 9`, then `get` again: 5 (due 9). `get` begins with its own copy `lm_w_q`, read from the graph; R0 holds `int q`. A write by a method (`put: q := 7`) is not seen by the root. Five programs: scratch `prg/ro_read|write|nested|shadow|array.lm2` (to be laid in `kernel-3/programs/`).

## Where the root is left out (line numbers of 223)
- `unit.lm2:1807` header: `while: up != 0 && up\parent != 0 && up != state\code_root`, per owner `Walk\state_holder_up_text_to_int\hidden`.
- `walk.lm2` call writer `hidden:` (`while: above != 0 && above\parent != 0`), context lines (`above != state\code_root`), method reference (`owner_above\parent != 0`).
- The program root has `parent = 0`, so dropping `code_root` conditions alone changes nothing: the root must be named (`above = state\code_root`).
- `walk.lm2` `state_root_places_to_int\opened` and the `lm_w_` naming: a place handed as a hidden formal must not get a copy, and the body must reach it as an owner's place (`lm_q@`).

## What was tried
Including `code_root` in the call writer for every place: the new kernel's own translation ran 30 minutes and was stopped. The kernel's root then handed down thousands of places. With the rule above the kernel's root has no changed place (to be checked; if it has one, its name goes to opus), and the loops must go over the list of changed places, not over all places of the root.

## Plan
1. One cached question "is this place of this owner changed": `state_node_text_size_to_int\writes` already finds `:=` and its family and `++`/`--` on a name; add `@name`. Cache as `read_only` caches (`read_names`/`read_answers`).
2. For `above = code_root`: go over the changed places only.
3. Header, call, context, method reference: the same filter.
4. Name writing inside a method: a changed root place is an owner's place, no `lm_w_`.
5. Entries (letters) and another Thread keep the copy.
6. Rows: the five programs, a `const` of the root unchanged, both roads (if the interpreter cannot run a root, say so).

With the same work: `r :@Calc 0` and input `:@Calc` refuse by words (`apply_modelrefuse.py`); the model with `return:` is a separate page later (plan 29, semantics 7.5).
