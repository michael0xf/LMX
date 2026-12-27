# The memory sites of the places table, kernel 225 (677f60eed)

Reading only, checked by hand against the walk and the C of the 225 tool (build/mac/tool225/3/lmx.c).

- The allocator: Memory\count_size\allocate is calloc (lmx.c:19824 to 19827). state_places_get allocates the table with calloc(64, 8) (walk.lm2:7576), a row with calloc(1, sizeof(PlaceList)) (7588), and grows it by doubling with no cap (state_places_grow, 7609 to 7630; the growth helper address_size_to_ref\wider, walk.lm2:11885 to 11897).
- get returns 0 for container 0 (7572 to 7573), and when an allocation fails (7577, 7589, 7580).
- The binary build/mac-haiku/tool225/lmx is ad hoc signed (flags 0x20002), with no hardened runtime, and links only libSystem. A DYLD_INSERT_LIBRARIES interposer could therefore replace calloc. Not tested.
- The four sites: the ensure call at 7688 (get returned 0), the ensure call at 7703 (view build), the names ensure at 7770 and 7779, and the note's own text allocation (7749). Every one of them is reached only when an allocation fails.
- The places-short sites (asks and rooted in state_to_int, read_apart in state_read_to_int) are silent today: they set places_short and return 1 with no words. The mend gives them words.
- A legal program cannot exhaust 8 GiB: by hand, about 33 million places in one container, which needs a source of at least 54 to 67 MB. The largest source in the logs is 5.9 MB. This is an estimate, not a measurement.
- What speaks without any memory: the note for container 0. On the unpatched 225 tool it prints "places : no memory for the list of places" for a fault (seen in build/mac-haiku/silent14-rows/unpatched225-S-A-plain_control.out and unpatched225-M_ddmin_minimal.out). The mend gives that route its own words.
- Verdict per site: reachable only by an injected allocation failure. Not done: an injected run with a test-only interposer, which would produce one row per site. That needs a decision.
