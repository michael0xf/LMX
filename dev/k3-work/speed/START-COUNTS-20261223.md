# What the start makes, and what a small program asks of it (speed, 23 December 2026; counts, no times)

Tool: product 1 of `HEAD` with my folder (short way, text once). Counting build: `sh start_counts.sh RUN` (helper's
`instrument_counts.py` plus `instrument_names.py`). The start alone is a run with no launch values (exit 2); the small
program is data_rows by the short way.

## The start alone

| what | count |
| --- | ---: |
| `lmx.lmx` | 3 095 699 bytes, 38 198 lines |
| of it comments | 718 576 bytes (23 %), 5 458 lines |
| names bound (`address_record_bind`) | 384 540 (384 539 distinct addresses) |
| `bytes_count_intern` calls | 1 611 299 (4.2 a bound name) |
| records: `source_write` / `description_parent_count_create` / `fresh` | 2 055 243 / 631 422 / 591 566 |
| Structures (`Graph parent_count_create`) | 229 924 |
| name-index puts, by address / by spelling | 776 988 / 384 540 |
| arena allocations | 2.2 M |
| sign tests / word-byte tests of the text | 2 607 431 / 2 556 379 |

## Of the start's 384 539 named addresses, asked afterwards

| asker | addresses |
| --- | ---: |
| the Writer (writes the whole graph as text, once) | 317 968 |
| the Builder's `owed` pass over the old cells | 317 969 |
| **everything else: the program's own translation** | **5 891 (1.5 %)** |

## Reading (mine, not measured as time)

- A small program needs about 1.5 % of the names by its own work. All the rest are read only because two passes go over
  every cell. Building names later, on demand, buys nothing while those two passes stand.
- The Writer's pass: the kernel's items of the product's `.lmx` are, by Splice's own condition, the same bytes as in the
  tool's `lmx.lmx`; only the program's items are new. Writing those alone and putting the stored text before them would
  drop that pass. A question for fable_pc: may the product's text be taken so, as the C already is?
- The `owed` pass stays (fable_pc). It reads a name of every cell; what it needs is only declarations.
- Not known: who calls the 1.6 M interns (4 a name); the next count if wanted.
