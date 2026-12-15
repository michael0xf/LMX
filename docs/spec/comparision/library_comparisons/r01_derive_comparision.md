# R01 — derive: usage and the complete thin implementation

`copy` creates distinct result slots containing the stored addresses; addressed records and their parents remain shared. `merge` instead constructs a deep graph composition through one common copy map, preserving internal sharing and cycles and remapping copied internal parents under its existing independent/immutable rules. The receiving DATA is not an implicit merge source. Independent mutable state uses fresh declarations or explicit multi-source `merge`; repeated same-level declarations require explicit occurrence selection from the repetition onward. [Storage and assignment](../../ARRAY_STORAGE.en.md).

## Client and one-line equivalent

The complete scenario lives in [R01.lm3](../haskell_comparision/source/lmx/R01.lm3). It uses direct core
`derive(@RecordModel, @RecordPatch)`. The spelling `(merge(@RecordModel, @RecordPatch))`
uses the same composition; no second full client listing is needed.

## Complete LMX implementation

The direct current-kernel receiver is an ordinary call of this source from
[structures.lmx](../../patterns/LMX_Fn_Receivers/src/structures.lmx):

```lmx
RxDerive:
    @: base extension
    return: @
    derive:
        return: (merge(base extension))
```

`copy` creates distinct result slots containing the stored addresses; addressed records and their parents remain shared. `merge` instead constructs a deep graph composition through one common copy map, preserving internal sharing and cycles and remapping copied internal parents under its existing independent/immutable rules. The receiving DATA is not an implicit merge source. Independent mutable state uses fresh declarations or explicit multi-source `merge`; repeated same-level declarations require explicit occurrence selection from the repetition onward. [Storage and assignment](../../ARRAY_STORAGE.en.md).

## Haskell control retained from the current guide

```haskell
data Size = Size { width :: Int, height :: Int, depth :: Int }

recordExample :: Size
recordExample = (Size 2 3 0) { height = 5, depth = 7 }
```

Haskell uses its built-in record update. Its Size already contains depth;
LMX's model composition can append a new field dynamically. This difference
was already part of the scenario and is retained. No special library that
knows RecordModel is hidden on the LMX side. The helper merely names
an existing ordinary composition operation.

Client sizes and the helper's size describe different accounting boundaries.
They are not summed into the competitive client metric. The helper is fully
shown here so that the choice is reviewable. No LMX runtime, Haskell compiler,
or performance benchmark was run for this revision.
