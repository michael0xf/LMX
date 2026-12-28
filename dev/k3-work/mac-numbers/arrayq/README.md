# arrayq: the five queries of an Array (228)

`ArrayActualType\get`, `ArrayRank\get`, `ArrayAxis\get`, `ArrayExtent\get`, `ArrayDenseStride\get` in the kernel's own library (`kernel/arrays.lm2`), as `fable_pc` ruled (D, 27 December, last section of `dev/k3-actors/fable/ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md`). No port and no public field name. `helpers.lm2` goes into the group `Arrays`, `queries.lm2` after it.

    python3 -B inputtype/apply.py TREE && python3 -B arrayq/apply.py TREE

Base: release 227 (`7098bae00`). The open-input check of the test needs `inputtype/` first.

**How a program writes it.** The source is `@a` or a pointer to an Array. Every query can fail, so the caller catches or declares it:

    r := (cast: (int) ArrayRank\get(@a))
    catch:
        reason :@char
        ArrayQueryError:
            r := -1

`ArrayAxis\get` gives `@ArrayAxisConstraint` (`known :int`, `extent :size_t`), a new record each time. `ArrayActualType\get` gives the description as a value of TYPE `lmx`.

**What fails:** a source that is no Array (null among them); an axis the Array does not have; in `ArrayExtent\get` an extent that neither the description nor the length fixes (two unwritten axes); in `ArrayDenseStride\get` the same for an axis after the asked one, or a stride over `size_t`. An address that is no record of the kernel is not told apart from one that is: the source has to be an admitted Array, as the catalogue says.

**The interpreter** answers the same: a method it runs (asked by a letter) calls the queries natively and reads `known` and `extent` of the answer by name, so the cells of the answer are named (`array_queries_letter*.lm2`: 0, 90, 90).

**Not done:** `docs/core_catalog/types/array_descriptors/` still describes the draft with a port.

Proved on macOS, 27 December: generations 2 = 3; 133 of 133 rows (the five rows here, the four of `inputtype`, the four rows of `start:`, 120 rows with Arrays). The full table was not run.

**Over release 228** (`6a9eb0ed1`): `condplace/`, `condinterp/`, `inputtype/` are in it; apply `arrayq/`, `strides/`, `autoarray/`, `mathlinear/` in this order. Proved over 228 on macOS, 28 December: generations 2 = 3; 214 of 214 rows (20 of the four folders). The full table was not run.
