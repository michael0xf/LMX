# The extents of an Array inside a method (mac-numbers, 27 December; for fable_pc, for 228)

Opus asks before any code. Read: `html/LMX_semantics.en.md` :2079–2097, :2182–2189; `arrays.lm2` :606–615, :827–850. Probed on release 225, on the translator and on the interpreter. Nothing changed.

**Where the extents lie.** Not in the Array record (`parent`, `length`, `storage`) but in its TYPE: the description's `axes`, one cell per axis, a size or «absent». An input of open extents takes the ACTUAL's description (`duplicate_source_to_ref_lmx`: `create(type_of(source), …)`), so `m :[][]double` given `a :[2][3]double` has the TYPE `[2][3]double` while the method runs. No hidden input, as with every Array. A computed `[rows][cols]` actual has its local TYPE filled; an actual of open extents keeps them unknown (:2093: one of them may be derived by exact division). (The copy, by reading.)

**By the book.**
- `length(m)`: «`length(array)` is the total element count, not the first dimension» (:2182).
- `m[i]`: «A single Array index is always linear» (:2182): an element, not a row. So `length(m[i])` is a length of a number and is refused (mended now, `lengthcell/`).
- `m[i][j]`: one flat Array with known strides (:2189), `k = i*d1 + j`, checked once against `0 <= k < length`, not each coordinate (:2184–2186); an unknown axis gives «the ordinary diagnostic when coordinate access needs them» (:2189, :2093).
- No word of the book lets a program ASK an extent.

**Today.**

| | translator | interpreter |
| --- | --- | --- |
| `length(m)`, `m[5]` | work | `m[5]` works |
| `m[1][2]`, open input (also from a computed actual) | «an index with an outside value (not a size) is not written yet» | «inner extent is open is not interpreted yet» |
| `[3][2]` actual to `[2][3]` formal | refused | — |
| `[6]` actual to `[][]` formal | admitted (no rank check) | — |
| `:@double` actual (a raw address) | «an Array actual that is no named Array» | «a place of this TYPE …» |

**Proposed.**
1. Both roads: where the formal's axis is open, the strides are read from the record's TYPE at run time; `k = i*d1 + j`, the one check against `length`; an unknown `d1` is the diagnostic at that access. The number of coordinates is the formal's rank; a `[6]` actual in a `[][]` formal has no `d1`, so `m[i][j]` diagnoses there.
2. A raw address stays no Array: no record, no TYPE, no `length`; refused as now, with better words.
3. No new language word. `math.linear` (norm needs only flat cells; slogdet needs n; cond m and n) asks the extents through a kernel method that reads the TYPE, not visible to programs.

**For fable_pc to say:** (a) is rule 1 right, the check once on the flat index; (b) may `math.linear` ask extents through a kernel method, or does the author want a way for every program to ask one (the book has none); (c) should a `[6]` actual to a `[][]` formal be refused at admission instead.

## fable_pc's answers and the two probes (27 December, release 225)

Ruling (`dev/k3-actors/fable/ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md`, last section): (a) `k = i*d1 + j`, one check, but the strides are those of the TYPE of the Array that is indexed: the FORMAL's for an Array formal (so `m[i][j]` on a `[][]` formal is the diagnostic at translation; write `[][3]`, `[n][n]` with `n` an input, or a pointer), the target's at run time for a pointer formal; (b) no hidden kernel method: `sys.descriptor(type(m))` and `ArrayRank\get`, `ArrayAxis\get`, `ArrayExtent\get`; (c) a `[6]` actual to `[][]` is not refused. A raw address stays no Array.

| program | translator | interpreter |
| --- | --- | --- |
| `type(m)` inside, `m :[][]double` given `a :[2][3]double` | equals `type(a)`: the ACTUAL's | the formal's |
| `v :[]int` given `a :[3]int`, `sys.resize(v, 5)` | ends the run «a fixed Array cannot be resized» | 5 |
| `v :[]int` given `b :[]int`, the same | 5 | 5 |
| `sys.resize(a, 5)` on its own `a :[3]int` | refused | refused |

So the premise «an open input takes the actual's description» is true of the translator alone, and it is the thing to mend: the input's place keeps its own declared description and takes the actual's elements and count (`duplicate_source_to_ref_lmx\made` makes the record with `type_of(source)`). The two roads differ today.

Owed by (b): `sys.descriptor` is not written on EITHER road, `sys.descriptor(a)` of the Array itself included (translator «the sys operations are not written in this slice», interpreter «a call of what is not one method of the program»; the kernel's rows `f04_k2_s2113_04a` and `s2207_01a` expect the refusal). So no program can read an axis yet. (Corrected 27 December: this page first said `sys.descriptor(a)` works; I had not run it.)

## What the caller sees (opus's question; probed on 225)

An Array input holds a COPY, taken at the entry, not at the first resize: «An actual Array copy has separate backing» (:2141); «a later Array actual copies elements into that field's existing storage. A compatible pointer formal provides reference transport» (:3709). Method: `v[0] := 9`, then `sys.resize(v, 5)` and `v[1] := 7`; the caller has `a :[3]int [1 2 3]` (or `[]int`) and reads it after.

| actual | translator: inside, caller | interpreter: inside, caller |
| --- | --- | --- |
| `[3]int`, write only | 3; `[1 2 3]` | 3; `[1 2 3]` |
| `[]int`, write and resize | 5; `[1 2 3]`, length 3 | 5; `[1 2 3]`, length 3 |
| `[3]int`, write and resize | the run ends (the actual's description) | 5; `[1 2 3]`, length 3 |

So the caller is unchanged on both roads; only the input's description is wrong on the translator. The rows of the mend read the caller too.

## (b), probed on 225 with fifth's `sys.descriptor` patch (6d172a92e, for 226)

- `sys.descriptor` of a system TYPE answers Array TYPE descriptions too (`[]int`, `[2][3]double`); the books' `s2177/06a,b` and `s2207/02a` run right. Refused under `import: @layout`; `sys.descriptor(int)` refused.
- A program reads nothing of it: `length(d)` is 10, the fields have no names, `d\axes` ends the run. `ArrayRank\get` and its sisters (docs/core_catalog/types/array_descriptors) call a port no one provides. So (b) for Arrays is names for the description, or kernel methods behind those receivers.
- The nine programs of finder's group 5 are the VALUE branch, `sys.descriptor(a)` (addresses of `parent`, `length`, `storage`): s2113/04a,b, s2207/01a,b, 02b, s2344/01a,b, 02a,b. Another form; neither fifth's nor (b).

## (a) proved on neighbours (27 December, over 225 + the seven parts + lengthcell)

`inputtype/apply.py`: an open Array input keeps its own declared description and takes the actual's count and elements (`Arrays\input_source_to_ref_lmx\taken`, one copy as before); a count the written axes do not admit is the failure `interpreter`. Generations 2 = 3. Rows of 258 neighbours (names and programs with array, length, resize, input, slice): 257 PASS, the four new ones included (translated and interpreted). The one red, `f04_k2_s2207_01a` (exit 11 where the table says refusal 15), is red the same way on released 225 without any part. The count by the whole table is made on 226's kernel before the share of (a) into 228.
