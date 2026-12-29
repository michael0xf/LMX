# The start: from 13.2 G back to 11.21 G or less, with the cleanness of 233 (sonnet, 29 December)

Instructions of the kernel's start (callgrind, the tool built by TinyCC). 232 = 11.21 G. 233 with its mends = 13.21 G (48 MB at rest, 0 dead rows).

| what | change, G | measured or estimated | who | state |
| --- | ---: | --- | --- | --- |
| fifth, `apply_waits`: a cell waits only for a name not found | −0.39 | measured (fifth's, as opus wrote) | fifth | for 234 |
| `apply_one_chunk`: the kernel's graph in one chunk | +0.01 | measured | sonnet | for 234 |
| `held_value` told by a range check (`apply_emit_mine`, over `apply_one_chunk`) | −0.15 | measured: 13 222 → 13 071 M (generations equal, 5/5, memory as before) | sonnet | green |
| making a Structure (407 000 × ~1 100 instructions) | up to −0.45 | estimate, by the profile's sum | speed | after 72.2 |
| path A: one pass, no `Emit` (for the author's words, not for speed) | −0.4 to −0.7 | estimate | sonnet | design |
| **sum, if all come true** | **13.21 → 11.5 to 11.8** | | | |

**It does not reach 11.21 by these rows.** 0.3 to 0.6 G more has to be found. Large self costs of the same profile, not yet looked at (they are of the whole start, Reader and Builder
included, so they are places to look, not savings): `Names\arena_slot_lookup` 0.80 G; `Records\value\type_of` 0.49; the arena's two allocation forms 0.74; the hash of a spelling
0.37; `Types\arena_to_ref_lmx\structure` and `\characters` 0.53 (accessors, asked again and again in loops); `memset` 0.25.
