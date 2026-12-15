# Review of all 24 examples under the new sequence and Pattern rules

**2026-11-22.** The basis is the current uploaded archive and its root tasks.
This review does not restore an older delivery over the user's current files.
The earlier implementations, expectations, and meaningful fields are retained.
Code-length selection is over complete eligible source, including declared
failure names; neither source review nor character counting is execution.

## Results

The 2026-11-23 revision separates real-library usage from standalone implementation
comparisons. LMX reusable functions are proposed core entries. Foreign clients
use actual packages/operators; no custom comparison module is imported.

R01 uses derive with width, height and depth unchanged. Its one-line merge spelling
is a note, not a second full program. H04 similarly keeps bindFields with a short
merge-equivalence note. V03 keeps local sample reuse and describes the two changed
lines without repeating the whole test.

H09 calls the core iterateUntilStop and retains the live declaration/body protocol.
Its complete finite failure handling needs the explicit AE01 receiving-activation
bridge; this is documented, not disguised as an already executed implementation.
V02 calls core between; Haskell uses Data.Ix.inRange. All eleven ASCII/invalid-input
cases remain. The Pattern matcher is a distinct approach, not a substitute for the
inclusive-range comparison. H07 raw/prepared occurrence tests remain distinct from
lazy value caching. All typed heads retain current @T/[]T syntax.

## Individual decisions

`copy` creates distinct result slots containing the stored addresses; addressed records and their parents remain shared. `merge` instead constructs a deep graph composition through one common copy map, preserving internal sharing and cycles and remapping copied internal parents under its existing independent/immutable rules. The receiving DATA is not an implicit merge source. Independent mutable state uses fresh declarations or explicit multi-source `merge`; repeated same-level declarations require explicit occurrence selection from the repetition onward. [Storage and assignment](../ARRAY_STORAGE.en.md).

These examples are mostly semantic probes, not collection-processing workloads.
It is appropriate for many to remain direct. The new general algorithms and
dense/reference cases have their own
[prepared sequence fixtures](../patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx),
where their full behavior can be exercised without weakening these probes.

## Reproducibility and preserved material

[variants.json](variants.json) contains complete source only for different approaches.
The [deduplication decisions](validation/dedup_decisions_20261123.json) identify small
variants compacted to notes. The current [style index](haskell_comparision/comparison_index.json) and [client review](OPTIMIZATION_REVIEW.md) publish both complete LMX styles for every scenario. The earlier optimization decisions below do not authorize removing either style because of length. A documented same_minimal_form uses one shared source and two equal metric entries. The historical selection script [select_variants.py](tools/select_variants.py) is not the authority for dropping a required style.
[expected_results.json](expected_results.json) preserves scenario observations.

The client [Cabal component](haskell_comparision/lmx-examples.cabal) depends on base, array and
monad-loops, and deliberately excludes comparison modules from its source path.
[Implementation comparisons](libraries/README.md) retain the foreign and LMX
algorithms, with complete source and explicit kernel integration boundaries.
No LMX/GHC runtime receipt is claimed. The 23 GoF controls retain their original
primary programs; only near-identical explanatory LMX copies in 12, 20 and 21
were compacted to notes.
