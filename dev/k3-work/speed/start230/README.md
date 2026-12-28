# The start alone (the tool of 230 with no arguments; 28 December; `run.sh`, callgrind)

5.37 G instructions, 2.95 s, 194 308 KiB. `Stub load_graph` is the whole of it: Reader 3.66 G (68 %), `Builder root_from_graph` 1.21 G, rows of machine code 0.45 G.
Self, largest: `arena_slot lookup` 9 %, the arena's allocation (`owner_behind`, two symbols) 9 %, `root_from_graph` 4.5 %, `list_name_to_ref_sign row` (a linear walk of the table of signs, 780 k asks) 3.4 %.
No cause of the kind of the join (the same work done again) was found: the reader pays per token and per record. A large gain is the graph not being read at all (TOOL-START-COST, road C).
