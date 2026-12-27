# Inventory of stores between the state and `listed` (mac-finder, 27 Dec 2026)

Read only. Nothing in `build/` or in the code was changed. Asked by mac-opus for the 228 mark: remember the state before
`Unit\state_to_int_fields\listed(state)` in `unit.lm2` (`state_root_key_to_int\from`, the `while: 1 = 1` loop) and return to it.

## Source and method

- Source: `build/texts/mc/j227/lmx-dev/kernel-3/kernel`, copied at 14:33 (27 Dec) to a scratchpad snapshot because the folder
  changed while I read it. md5: `unit.lm2` 51b117ce…, `layout.lm2` e2eed5ef…, `arena.lm2` b3a20330…
- Fields: `WalkState` (`layout.lm2:1255–1760`, 422 fields) and `KernelArena` (`layout.lm2:293–401`, 63 fields).
- Writers: every reference `owner\field` where `owner` is a variable declared `:@WalkState` or `:@KernelArena` in any kernel
  file (16 and 39 names). Classified by the text after the path: `:=`, `counter+` / `counter-` (`x := x ± n`), `reset0`
  (`:= 0`), `realloc` (`wider`/`allocate`), `elem_write` (`x[i] :=`), `sub_write` (`x\y :=`), `release`, `read`.
- Locals of `from`: `unit.lm2:912–1439`, 97 names; "lives across iterations" = declared before `while: 1 = 1` (line 1100).

## Results (counts in the TSV files)

- `WALK-FIELDS.tsv`: one row per field (485). Columns: how it changes, whether it changes after `listed`, how to return it,
  and every writer site. 12 fields are never written (`reads` only).
- `FROM-LOCALS.tsv`: one row per local (97). 31 are declared before the loop and written in it: these are the ones the mark must
  save; the rest live in one iteration.
- `TEXTS-AND-GLOBALS.tsv`: texts `methods`, `declarations`, `key`, `root`, `main_text`; names index and bind/rename; arena
  marks; heap blocks; Platform output.

## What the mark has to know

1. **Not restorable by a counter alone (the ones you asked about).** Element writes exist in 79 WalkState fields and 115
   writes overall; a field with `elem` or `sub` writes, or with `realloc`, can be restored only by a copy of its content.
   Examples: `reach_table[at] :=` (`walk.lm2:398`), `reach` and `reach_bound` (appended at `walk.lm2:395-396`, but a grown table
   is copied with `Memory\...\copy(grown …)`, `walk.lm2:384`).
2. **Names index.** `arena\binds` (`names.lm2:64, 231, 1101`) is a counter, but the bind also clears the caches of the arena root
   (`names.lm2:1095–1101`: `names_index`, `spellings_index`, `native_index`, `root_marks`, `signs_cache`), and the name rows change
   in place (`names.lm2:246–249`, `chain_attach` rewrite). The arena mark (`arena.lm2:279–306`) says itself (`:285–286`) that it
   is valid only while the root tables did not change; the walk binds names, so the existing mark does not cover the walk.
3. **Platform output is not undoable.** `unit.lm2:1067` (inside `from`), `unit.lm2:2124, 2227, 2888, 2900, 3061`,
   `walk.lm2:2760, 2784, 8476`. These must be deferred or suppressed until the walk stands.
4. **Texts.** `methods` and `declarations` grow by append (`native_thunks.lm2`, `translator.lm2:177,184`, `unit.lm2:301,455–470`)
   and are already truncated by `used := *_before` (`unit.lm2:209–258`, for a retry). That rollback is partial: it does not restore
   bytes rewritten in place, and it does not cover the items written after the rollback point (not checked). `key` is a new text per
   call; the `key` in `walk.lm2:18310–18457` is another local with the same name.
5. **Heap arrays of `from`.** `gnodes`, `gsinks`, `gbound`, `entry_kind`, `as_prototypes`, and the texts `own_paths`,
   `kernel_paths` are allocated in `from` and grown by `wider` (`unit.lm2:1112–1135`). The mark needs their content and count.

## Not determined (place given)

- Whether `WalkState` fields written only by callees of the loop can change after `listed`: every field with a writer in another
  file is marked "да" here, without reachability analysis (`WALK-FIELDS.tsv`, column `changes_after_listed`).
- Name-level matches: `WALK-FIELDS.tsv` matches `owner\field`; the owner set is taken from declarations, but names such as
  `listed` and `names` also name other structures. Counts for `root` (227 writes) and `listed` (7) include such matches.
- Growth "only at the end": only the counters can be proven so (33 scalar fields with `counter+` only, e.g. `reach_count`, `act_used`,
  `ctx_info_count`); their tables may still be rewritten at an index (`reach_table`), which is not checked per field.
- Writes through pointers with other names (a `walk` parameter typed `:@WalkState` in one file is in the owner set; a value copied
  into a local and written later is not followed).
- Globals outside `state` and `arena`: no file-level mutable table was found in the scanned folder beyond the Platform calls and
  the heap allocations above; the L1 counters are WalkState fields (`stated_serial`, `still_serial`).
