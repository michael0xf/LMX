# The class alone, and who asks a cell's name and TYPE (helper, 23 December 2026, current translator)

For Opus and fable_pc. Tool: the shared tool `/home/mtk/k3-tool` (COMMIT 1af02713a, lmx sha256 3a5c2f57…). The class is
the first pass's output of `graph_tool` + `unit` (n) and that text + `reader` (2n); the second pass translates the class and
the methods the program uses. Acceptance: gclass_n PASS, gclass_2n PASS (exit 0).

## Time of the second pass (the class alone), user time, two runs each

| | commands | class bytes | C written | user, s | wall, s | max RSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | 20 749 | 1 254 897 | 4 279 551 | 13.78, 14.17 | 14.0, 14.4 | 243 MB |
| 2n | 40 253 | 2 471 101 | 5 775 565 | 29.80, 32.46 | 30.2, 33.1 | 353 MB |

Commands ×1.94, user time ×2.2: close to linear (exponent about 1.2 on two points). The 15 MB class of 325 628 commands
would be about 4–7 minutes at this rate. That is an estimate, not a measure. With the old translator (walks the kernel's
methods) the same two passes took 91–105 s and 124–129 s; the kernel's walk was most of it.

## Who asks, per cell (n, one counted pass; 618 796 cells)

Counts: cells and calls of every function (the counting build walks all functions); the caller lines of the five targets
only at their own call sites and at the call sites of their level-one callers.

- Name by address (`Names_name_index_address_find`): 96.2 M calls, 155.5 per cell (old translator 453.7).
  Asked through `Names_arena_slot_lookup` → `Names_arena_address_lookup`: 128.5 per cell. Of those, from:
  - the cell record fill `Graph_cell_asked_fill`: 52.9 per cell (41 %);
  - `L1Graph_cell_name_lookup`: 28.9 per cell (22 %);
  - `Walk_state_step_modified_to_int`: 8.2; `Builder_arena_place_named_declared_to_ref`: 4.9.
- The cell fill is called 52.9 times per cell; from:
  - the printer's `Printer_arena_place_field`: 33.6 per cell (64 %);
  - `Walk_arena_named_to_ref_ref_found`: 9.1; `Walk_state_name_to_ref_lmx_aliased`: 7.2.
  The walk's `occurrence` calls the fill 0.8 per cell now (old translator: 301).
- TYPE reads, per cell:
  - `Records_value_type_of`: 491 (old 2 917), from `Printer_arena_name_word_equals` 146 (30 %; of it, the modifiers' word test 98),
    `Types_value_to_ref_lmx_family` 55 (the fill 53), the fill 53, `Admission_arena_value_number` 49, `Admission_arena_value_spelled` 46;
  - `Types_arena_to_ref_lmx_structure`: 203 (old 1 331), from the fill 76.5 (38 %), `Graph_cell_asked_kind` 43.5, the printer's
    name composite 28;
  - `Types_arena_to_ref_lmx_characters`: 209, from the printer's word test 146 (70 %), `Builder_arena_place_named_declared_to_ref` 28.

## Reading

- The largest repeat is the printer's `place_field`, which calls the cell fill about 34 times per cell. Each fill call asks
  one name (one lookup), one TYPE (`value_type_of`) and about 1.5 structure reads. So the cell's name and TYPE are asked on
  every field visit, not once per cell.
- `L1Graph_cell_name_lookup` is the second asker of the name by address (29 per cell); its callers are not in this pass.
- The one-visit fix (a cell asks its name and TYPE once and hands them on, as `head_known` did) belongs at the fill and at
  the printer's place_field on main, not at `occurrence` (its share is gone). Not changed yet.

## Caveats

- One counted pass, on the second pass of n only; 2n was not counted. The counted build is instrumented: its times are not used.
- The kernel's names are those of commit 1af02713a; the functions named here are the ones this commit's C names (hash suffixes
  as in the tool's C).
