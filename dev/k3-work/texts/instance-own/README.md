# instance-own: a place with a Structure TYPE holds a new instance, made by merge's copier alone

The author, 29 December 2026: «В документации новый экземпляр создаёт только merge. Меняйте семантику на создание новых экземпляров, только делайте это без таких жестоких багов!!!!! Скажи всем это и правьте»
(docs/DECISIONS.md#structure-type-makes-new-instances; plan item 64). It replaces the sentence of two hours before («массив указателей»). Astra's case: `xs :[2]Model`, `xs[0]\detail\n := 9`, `ys :[1]Model`:
xs[1], Model and ys[0] were 9 too, silently, in 230 and 231.

`python3 apply.py KERNEL` over the joined tree of 232 (dev/k3-work/opus/base232). What it changes:

1. **One maker.** arrays.lm2 `instance_owner_to_ref_lmx\merged(structure owner)`: `merged_source_to_ref_lmx\made`, the road `merge(@X, ())` takes, then the owner as parent. Asked by a declaration, by the
   growth of `sys.resize`, by a bare name in a written list, and by the interpreter. Both makers that copied cell by cell are gone (arrays.lm2 `bare`, `named`; interpreter.lm2 `cloned`).
2. **The assignment by position** (`xs[0] := Other`, `Pair\left := Pair\right`, `A := B`) and **the copies held before it** wrote the header of a nested Structure or Array and shared its storage: the question of the
   bytes stood before the question of a Structure. A nested Structure is taken field by field, an Array element by element; a pointer stays the pointer it is; a method is written by no assignment. That is a
   snapshot of values, not an instance, so it is not merge. `(xs ys) := (ys xs)` of Arrays of Structures holds the values of the instances.
3. The refusal of the translator «an Array field with a written value in a Structure held by value is not filled yet» is gone: merge's copier fills it.

`contract.py ROOT`: the paragraph «An Array of Structures» (fable_pc). `refusal/`: the reserve of the same night, a refusal by words of such a Model; not to be laid where this part is.
A variable `m :Model` is no form of the language: the refusal of the kernel is the book's own sentence (LMX_semantics :487; fable_pc).
Open, with fable_pc: an Array of Structures handed to a call by value: the elements are the same Structures.

State: being proven.
