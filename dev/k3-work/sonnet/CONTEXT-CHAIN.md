# The chain A → B → C of `context:`: the true mend (sonnet, 24–25 December; written)

**Written** (walk, layout; cases `context_forward`, `context_chain_through`, `context_chain_line`; 48 of 48 pass, generations equal). The two cases `refused_context_chain(_line)` and their rows
leave the tree: the chain now answers. **Open:** a place of a generic TYPE (`x :T`) handed on through a method that cannot see `T` does not build (TinyCC); the closure takes a
method by the name of its holder, so it may hand on a name too many (one unused argument); no case for a call by address of a method with a context input.

The plan as it was:

**Stands today** (join203 with `b2a3068ce`): a call whose method has no place of a name, while a caller further up declares it, is refused (15). No wrong value.

**The way** (fable_pc, book 17.3.4): the closure at translation, over DIRECT calls, is the optimisation the book allows; a call by address or row of a method that takes such a place
answers «not written yet» (its row has `takes` bit 2 already); the run-time search stays owed for those.

1. **The names a group takes** = the union, over all groups reachable from it by direct calls (itself included; a breadth-first walk, no fixed point needed as nothing is
   subtracted), of: the `context:` lines with no value in its methods' bodies; the `context:` places of owners that its methods need. Every such name is a formal
   `lm_cx_x :@T` of the group, with T spelled from the declaration that brought the name in. A formal that a path does not use costs one argument.
2. **At a call**, for a name the callee's group takes: the caller's own place of the name reached before the call (`@x`), else the caller's own formal `lm_cx_x`, else 0.
   For an owner's place the value handed is the chosen one if not 0, else the owner's place as today (a pointer local before the statement).
3. **The write** to a place declared without `context:` stays refused where it is seen; through a chain, where a caller further up declares the name without `context:` and the
   callee writes it, refused (15) until the lookup exists.
4. The refusal of today (`supplied_above`) goes; the case `refused_context_chain` turns into a passing one (A's `x` becomes 9), `refused_context_chain_line` into 21.

**Cases:** the two above; B with its own `x` before the call (C gets B's); B declaring `x` after the call (C gets A's); no caller has it (the failure where the use is reached);
recursion in the calls.
