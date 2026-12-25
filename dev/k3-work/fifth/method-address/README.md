# `@(S\method)` of a method whose machine code takes the graph (bit 1): facts (fifth, 24 December; no code)

**Compiled: no way.** addr_bit1.lm2 (`get` reads `S\n`; `p :@GetSignature @(S\get)`; tool 72a6c2f31 over main 4481d146d) is refused 15:
«the address of a method that reads the program graph is taken: it cannot be handed the pointer to the graph». A general entry (`<m>_lm_entry`) is written
only where the method's signature is one of the two kernel signatures (`Calls\body_data`, `Calls\host_data`: walk.lm2 `state_entry_to_int\shaped`); for any
other there is no thunk that brings the graph.

**Interpreter: the same.** `Interpreter\arena_method_to_ref\coded` gives the row's entry only where `takes = 0`; with any bit it gives 0. So an input of a
signature holding such a method: the CALLEE is interpreted instead (`by_row`, «codes = 0»); a place whose TYPE is lost (`@`): «the address of a method that
has no machine code here cannot go where its TYPE is lost».

**So both owe the same**, and it is point 2 of COMPILED-CODE-AND-THE-GRAPH («a reference to a method holds the Structure's address; the call takes the entry
from the row»): with the address in the place, the caller by the row hands the owner (the Structure's parent) and nothing needs a thunk. It waits on
coder's store and call by the row. parser_service and running stop on exactly this (mac-opus's count; not re-run by me).
