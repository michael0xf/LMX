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

**Not done:** the interpreter (these are calls of kernel methods from an interpreted program, not tried); `docs/core_catalog/types/array_descriptors/` still describes the draft with a port.

Proved on macOS, 27 December: generations 2 = 3; 160 of 160 rows (the two rows here, one of them `start: compact`, the four of `inputtype`, the four rows of `start:`, 150 rows with Arrays). The full table was not run.
