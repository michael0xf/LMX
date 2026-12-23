# A join indexes only the joined chunks (23 December)

Lies ON TOP of kernel-3/ (the arena): kernel/ownership.lm2 here replaces that one. `Ownership` splice called `Arena\arena\reindex(destination)`, which
entered every page of every chunk the receiver held, at every join. Now it gives each chunk of the donor to `Arena\arena_chunk\add`.
