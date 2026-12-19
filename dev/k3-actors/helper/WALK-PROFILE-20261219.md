# The profile of the closure walk (helper, 20 December 2026)

Ordered by Opus: why Sonnet's flat walk takes 849 s (S192) where the aim is seconds. Measurement only; no
fix started. The binary: Sonnet's `output.c` for `s198_flat_driver`, rebuilt with the pinned TinyCC plus
`-g` (his compile line; 26 589 symbols — his published binary has no symbol table). The sampler: a ptrace
program (fork + `PTRACE_SEIZE`, then a loop of `PTRACE_INTERRUPT` every 10 ms, `PTRACE_GETREGS`, resume;
v2 reads the rbp chain to 30 frames with `PTRACE_PEEKDATA`), built with the same TinyCC, the walk as its
child, Sonnet's exact command line and limits. Three instrument notes: tcc runs no `__attribute__((constructor))`,
so an `LD_PRELOAD` sampler cannot install; tcc's `_init` is generated and cannot be defined twice; the
published tcc binary has no symtab. Two slice kinds: rip-only (own time) and chains (inclusive time).

## Slice 1 — own time (13 635 rip samples, a 150-second slice)

| # | Method | Share | What it does |
| --- | --- | --- | --- |
| 1 | `Walk\lmx_text_to_int\among` (walk.lm2:206) | 9.3 % | name-membership against the constant strings (":= .: += -= …", "const context required …"), up to ten spelling comparisons in a row per Frame cell (walk.lm2:267–285, one per cell at :660) |
| 2 | `Names\name_index_address\find` | 7.7 % | the name-table probe: hash chains of {address, name} rows, spellings compared per hit and miss |
| 3 | `lm_data` | 5.7 % | the activation cell accessor, on the path of every method call |
| 4 | `Records\value\type_of` | 3.6 % | |
| 5 | `Names\arena_address\lookup` | 3.4 % | |

The name-service neighbourhood together (`find` + `lookup` + `hash` + `name_index_addresses` + `row_find`)
is ~19 % of own time. The profile is flat (9 % at the top): no single sink. 62 016 P-steps in ~534 s is
8.6 ms a step — something walks the same thing again and again, and own time cannot name the holder.

## Slice 2 — inclusive time (11 401 chains, ~115 s of samples)

The chain per sample: the leaf and its callers to 30 frames. The deepest Walk method per chain:

| Holder (deepest Walk method in the chain) | Share of chains |
| --- | --- |
| `Walk\state_slot_name_to_ref_lmx\exposed` | **47.8 %** |
| `Walk\state_slot_limit_to_int\headed` | 13.5 % |
| `Walk\state_holder_name_to_ref_lmx\level` | 11.5 % |
| `Walk\state_container_limit_to_int\scan` | 3.6 % |
| `Walk\lmx_text_to_int\among` | 1.2 % |

The nest above the holder: `level` (60.4 % inclusive) → `structure` (52.7 %) → `scan` (50.5 %) →
`Printer\arena_place\field` (47.6 %) → `exposed` (48.9 %). The repeat-typing of calls and paths
(`state_slot_out_to_int\type`) does not appear in the holder list.

## The reading

**`exposed` holds 47.8 % of the walk — and it does not climb.** It serves `import: @layout`: for each
name it reads ALL ROOTS to find the module, then all cells of the module, and asks the expensive
`Printer\field` before the cheap name comparison. The correction of Opus (read in the source): the
remedy needs no remembered name set — Sonnet turns the order round (the name first) and finds the root
once. Own-time levers stand corrected as well: `among` is answered by interned-name address comparison
or the operator row (no text memo); no second name table (the author's one-table rule) — `find`'s cost
is the table itself (chain length, load, the address hash). Limits of the instrument: rip-only gives
own time, not calls or totals; the chain slice gives inclusive time to 30 frames; a sampler counts
samples, not calls. A further slice after Sonnet's change answers the next holder.

## The raw artifacts

/tmp/walkprof-rips.txt (slice 1), /tmp/walkprof-chains.txt (slice 2), /tmp/flat_driver_g.exe (the -g
binary), /tmp/walkprof-ptrace and /tmp/walkprof-chain (the samplers, built by the pinned TinyCC), the
sources /mnt/c/Users/mtkra/.lmx-helper/walkprof-ptrace.c and walkprof-chain.c, the post-processing
k3-walkprof-post2.py and the inline inclusive script of the session.
