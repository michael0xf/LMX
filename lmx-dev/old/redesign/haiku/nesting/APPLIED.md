# Nesting applied to the kernel draft

Scope: the 59 candidate group names of [REPORT.md](REPORT.md) (60 declarations: one name has two os branch variants),
applied in one pass to 22 files of `lmx-dev/kernel-draft/kernel` and `lmx-dev/kernel-draft/tests`. Nothing else changed.
The 9 module-level roots stay (decision of the lead). Applying waits for nothing else; П3 may now start.

## What was done

- Each candidate declaration moves into its sibling caller of the same parent block and os: branch, as the nested group
  before that caller's first block child. Its lines are re-indented to the caller's child level; its text is unchanged
  otherwise. Calls from the caller's methods come after the declaration (no forward reference).
- Calls from the caller sibling to a moved group: written as a path from the caller (`<group>\<rest>`), 224 call
  positions (the rows of `calls-moved.tsv`, with the renamed groups adjusted).
- Rule 8 (a group name never repeats a DATA name of its parent): three names collide with a declared name of their
  caller and take the rule-4 suffix from their result type:
  `MemoryCheck\arena` -> `MemoryCheck\arena_to_size_t`, `Service\letter_arena` -> `Service\letter_arena_to_int`,
  `Turn\item` -> `Turn\item_to_int`.
- Three calls are written as absolute paths (the full name), because a local or DATA name of the calling scope shadows
  the first segment of the relative path: `collection.lm2:33` (`state`), `reparent.lm2:450` and `:452` (`context`).
  The first case was found by the translator (`collection.lm2:297`: "C layout 'lmx' has no field 'finish'"); the same
  check then found the two `reparent` calls, before the final rebuild.
- Absolute references written with a moved group's old full name (calls inside the moved groups and non-call
  references) are rewritten to the final names.

## Proofs

1. Resolution diff (`resolution_diff.py`): the same worker (`graph_worker.py`, phase `static`, target `linux`, the current
   bootstrap) exports the pre-nesting HEAD sources and the nested sources.
   - References: 17286 before, 17286 after.
   - Declarations (name, role, type, names mapped by the nesting): 4506 before, 4506 after, no difference.
   - Transitions, indirect references, formed, value, door: no difference.
   - Atom references: 25 keys differ, 1 to 1. Each is a segment of a rewritten path: the segment that used to name the
     module (or the old name of a renamed group) now names the moved group. Examples: `reparent.lm2:446` `scratch_moved_proposed_home_view_external\create`
     (was `Reparent\scratch_moved_...`); `service.lm2:262` `letter_arena_to_int\release(letter_arena)` (was `Service\letter_arena\release`).
   - No other change: no reference of the old state resolves to a different declaration.
2. P0 (`bootstrap/syntax.py` `parse_source`) accepts all 53 files in the final state.
3. The closure translates: the graph worker in phase `translate` passes for target `linux` and for target `win`
   (both analyses and the backend compile, 0 diagnostics).

The catalogue was rebuilt on the nested state (`catalogue_build`, phase `static`: passed, 53 files, all fresh).

## Not done here

- `WSL` full self-build: for the lead's run.
- The relative resolution from nested scopes (lexical outward lookup) is what the draft already relies on; the
  translator check above is the evidence for it on this closure.
- `apply_nesting.py` reads the catalogue snapshot taken at `8c5001769` before the moves (its path is set in the script); `resolution_diff.py` compares two worker exports.
