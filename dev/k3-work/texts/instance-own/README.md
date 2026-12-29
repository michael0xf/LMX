# instance-own: a place with a Structure TYPE holds a new instance, made by merge's copier alone

The author, 29 December 2026: «В документации новый экземпляр создаёт только merge. Меняйте семантику на создание новых экземпляров, только делайте это без таких жестоких багов!!!!! Скажи всем это и правьте»
(docs/DECISIONS.md#structure-type-makes-new-instances; plan item 64). It replaces the sentence of two hours before («массив указателей»). Astra's case: `xs :[2]Model`, `xs[0]\detail\n := 9`, `ys :[1]Model`:
xs[1], Model and ys[0] were 9 too, silently, in 230 and 231.

`python3 apply.py KERNEL` over the joined tree of 232 (dev/k3-work/opus/base232) and ../merge-carry. What it changes:

1. **One maker.** The declaration, the growth of `sys.resize`, a bare name in a written list and the interpreter call `Arrays\merged_source_to_ref_lmx\made`, the road `merge(@X, ())` takes. The instance keeps the
   parent merge gives it; the Array holds it by its address (fable_pc, from the book: the guide's Factory, 13.6). Both makers that copied cell by cell are gone (arrays.lm2 `bare`, `named`; interpreter.lm2 `cloned`).
2. The refusal of the translator «an Array field with a written value in a Structure held by value is not filled yet» is gone: merge's copier fills it.

`contract.py ROOT`: the paragraph «An Array of Structures» (fable_pc). `refusal/`: the reserve of the same night, a refusal by words of such a Model; not to be laid where this part is.
A variable `m :Model` is no form of the language: the refusal of the kernel is the book's own sentence (LMX_semantics :487; fable_pc).
The assignment of the fields of a Structure of a nested Structure stops by words: ../structure-assign.
A method is called through an instance by no written path yet (`xs[1]\bump\run()`: both roads refuse); the rows take the instance by `lmx` and a cast.

State (29 December, 04:10, macOS: the four parts together (merge-carry, instance-own, structure-assign, merge-used, over base232 232bac907): three generations equal, C abd91835a43b882f, 48, pointers clean). The interpreter gives every row; the translator does not take a nested step behind `@xs[i]` yet (instance_deep, instance_grown, instance_listed_bare, instance_inner_pointer: refused by
words; the mend of coder is awaited). Astra's nested_array: 5 6 5.
