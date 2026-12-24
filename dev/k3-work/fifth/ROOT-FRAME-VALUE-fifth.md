# fifth's part of coder's page ROOT-FRAME-VALUE.md (interpreter and made Thread; 24 December; reading only — facts by finder,
# dev/k3-work/finder/ROOT-FRAME-VALUE-FACTS.md, not re-read by me; the rest is D)

**Who turns the written declaration into a record today.** Only the builder, before anything runs or is copied: builder.lm2:105-116, `owed` (:203-240,
`name :@Model 0`) and `aimed` (:271, `name :@T @path`). Where it cannot, the declaration stays as written already.

**The interpreter.** It reads a pointer place by the RECORD in the cell (interpreter.lm2:793, :390-402); it evaluates no written `@(…)` anywhere. So once
the builder stops, the interpreter has nothing that reads such a place: its root/method entry needs what coder proposes for compiled code — the own
place of the declaration filled at the head from the cell, a written declaration giving its initializer's value, a record (after `\x := v`) its value.
D: one rule for both, filled once per activation; anything else gives two values of one place.

**The copier.** graph_transfer.lm2 copies cells by index as they are (:528-537); it has no re-aiming of its own. A written declaration is then copied as
written — nothing to add, and `owed`/`aimed` have no twin to lose there. A cell holding a record with a Structure's address is a reference: today
the copier treats it as any pointer record (what it keeps or re-aims when the target is copied, I have NOT read).

**What the copy changes (D, to be decided, not tried).** A written path is resolved where it is read: in a made Thread it resolves in the COPY's graph.
If the path's target is inside the copied part, the copy gets its own — which is what a graph as written says. If it is outside, the copy has no such
cell and the read must refuse by words, never read an absent cell. No case for either exists yet.

**References to methods** (point 2 of COMPILED-CODE-AND-THE-GRAPH) wait on this page: the cell as written holds a path; the Structure's address appears
only in a frame, or in a record after an explicit store.
