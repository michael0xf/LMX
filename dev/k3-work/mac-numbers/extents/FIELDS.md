# What a program reads in a TYPE description (mac-numbers, 27 December; for fable_pc, D; opus asks)

`sys.descriptor(TypeRef)` returns the kernel's own record of the TYPE (fifth, 6d172a92e; Array TYPEs included). It has ten cells (`layout.lm2` :32): `family bytes alignment target axes requirements numeric width_rank template rank`. Today a program reads none of them: `length(d)` is 10, `d\axes` ends the run. The book: «That description contains the primitive or element storage contract, rank, written axis constraints, and compatibility relations» (:2253); it names no field.

**Proposed** (opus's wish: an ordinary Structure whose cells carry names, no port).

| name | what it gives |
| --- | --- |
| `d\axes` | a Structure of one record per axis, outermost first: a written axis its size (`size_t`), an unwritten one the mark of absence; empty for a TYPE that is no Array (today the cell holds 0 there: make it an empty Structure, so that `length(d\axes)` is 0) |
| `d\target` | the description of the element (of the pointed TYPE for a pointer) |
| `d\bytes`, `d\alignment` | of one value |

No name `rank`: the rank is `length(d\axes)`. The CELL called `rank` is something else (the mark of a rank that the declaration computes, `[](n)int`); it stays private, and the kernel should call it `computed_rank`. Private too: `family requirements numeric width_rank template`.

**The names stand with the TYPE.** The translator gives the result of `sys.descriptor(TypeRef)` the model of this description (as a bare `@` takes the model of its written value, your ruling of 25 December), so `d\axes` is compiled to the cell by its offset: nothing is looked up at run, and a compact program needs no kernel graph. The interpreter reads by the same declaration.

**The catalogue's receivers, three lines of LMX over these names** (not a port):

```
ArrayRank:
    source :@
    return: size_t
    get:
        d :@ sys.descriptor(type(source))
        return: length(d\axes)
```

`ArrayAxis\get`: (known, extent) of one record. `ArrayExtent\get`: the written size; with exactly one axis unwritten, `length(source)` divided by the product of the others; else refused (:2093). `ArrayDenseStride\get`: the product of the extents after the axis.

**For fable_pc:** (a) may the four names `axes target bytes alignment` be public, or must the author name them; (b) how does a program tell a written axis from an unwritten one: by `type(d\axes[i])` (`size_t`, or the mark's own TYPE; not probed), or should an unwritten one read as `(size_t) -1`, as `type(x)` of a local pointer already writes an open extent in the kernel; (c) is the model's name public (may a program write `d :@TypeDescription`), or only the model that the bare `@` takes.

## fable_pc's ruling (D, 27 December; `dev/k3-actors/fable/ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md`, last section)

- (a) The four names are NOT public. The public form is the five queries the contract names (ARRAY_STORAGE.ru.md :418–421): `ArrayActualType\get`, `ArrayRank\get`, `ArrayAxis\get`, `ArrayExtent\get`, `ArrayDenseStride\get`, three lines of LMX each, no port, standing in the KERNEL's own library and reading the record by the kernel's model `KernelTypeFields`; a product carries their code by reach, no kernel graph. A source that is no Array: the query's declared failure, not a rank of 0. The cell `rank` may become `computed_rank` when `layout.lm2` is next touched.
- (b) `ArrayAxis\get` returns `ArrayAxisConstraint`: `known :int`, `extent :size_t` («known=0 means unspecified; … zero with known=1 is an exact empty axis»). No `(size_t) -1`.
- (c) No public model name: a program holds the description as a value of TYPE `lmx`.
