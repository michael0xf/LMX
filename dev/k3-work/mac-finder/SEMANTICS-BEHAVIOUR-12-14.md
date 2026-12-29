# Поведение в книге: 12.1 и 14.3 (часть 1 для mac, 29 декабря 2026)

Только поиск. Книга: `html/LMX_semantics.en.md` (разделы 12.1 — строки 2059–2245; 14.3 — 2530–2640). Строки приёмки — из `tools/lmx_dev/acceptance_cases.tsv` (HEAD): строка приёмки связана с предложением, если её заметка ссылается на строку книги в пределах ±2. Плоская = программа без массивов, указателей/ссылок (`@`, `:[`, `:@`), без метода и без вложенности дальше одного уровня (эвристика по тексту файла).

Раздел 12.2 (`shared description`) и DECISIONS.md#structure-type-makes-new-instances (строка 789) здесь не разобраны: часть 2.

## Таблица (предложения, которые утверждают поведение)

| № | раздел | file:line | предложение (коротко) | строки приёмки | плоская |
|---|---|---|---|---|---|
| 1 | 12.1 | html/LMX_semantics.en.md:2061 | An Array has a stable instance descriptor with `parent`, `length`, and `storage`. | — | — |
| 2 | 12.1 | html/LMX_semantics.en.md:2061 | A rectangular multidimensional Array does not allocate a separate graph object for each row. | — | — |
| 3 | 12.1 | html/LMX_semantics.en.md:2063 | `[]@` instead stores raw void-pointer addresses; those addresses do not automatically designate typed graph records. | `book_example_103` (book_example_103.lm2) | нет |
| 4 | 12.1 | html/LMX_semantics.en.md:2063 | A value of type `lmx` can be admitted to the raw structural-address view, while an arbitrary `[]@` is not implicitly narrowed to `lmx`. | `book_example_103` (book_example_103.lm2) | нет |
| 5 | 12.1 | html/LMX_semantics.en.md:2063 | Copying an lmx value retains its target address and does not copy the target's header. | `book_example_103` (book_example_103.lm2) | нет |
| 6 | 12.1 | html/LMX_semantics.en.md:2067 | An Array receives its own descriptor in `value` when its place is filled. | `rule_s2066_01a` (../programs/rules/s2066_01a.lm2) | нет |
| 7 | 12.1 | html/LMX_semantics.en.md:2067 | An Array receives its own descriptor in `value` when its place is filled. | `rule_s2066_01b` (../programs/rules/s2066_01b.lm2) | нет |
| 8 | 12.1 | html/LMX_semantics.en.md:2067 | Declaring a pointer to an Array does not create a target instance. | `rule_s2066_01a` (../programs/rules/s2066_01a.lm2) | нет |
| 9 | 12.1 | html/LMX_semantics.en.md:2067 | Declaring a pointer to an Array does not create a target instance. | `rule_s2066_01b` (../programs/rules/s2066_01b.lm2) | нет |
| 10 | 12.1 | html/LMX_semantics.en.md:2077 | Constructing the descriptor does not guarantee zero-filled storage. | `rule_s2183_01a` (../programs/rules/s2183_01a.lm2) | нет |
| 11 | 12.1 | html/LMX_semantics.en.md:2077 | A structural element is nested under its Array; a primitive element occupies storage without acquiring a separate parent field. | `rule_s2183_01a` (../programs/rules/s2183_01a.lm2) | нет |
| 12 | 12.1 | html/LMX_semantics.en.md:2077 | Written method and initializer records remain in the clean graph, and inspecting TYPE does not execute them. | `rule_s2183_01a` (../programs/rules/s2183_01a.lm2) | нет |
| 13 | 12.1 | html/LMX_semantics.en.md:2079 | When a call requires the type of an Array or the target type of a pointer to an Array, it uses the [type descriptor](#get-type-descriptor): shared for a constant type or local for a computed type. | `rule_s2183_01a` (../programs/rules/s2183_01a.lm2) | нет |
| 14 | 12.1 | html/LMX_semantics.en.md:2084 | The complete requirement determines the TypeRef: shared for a constant type and local for a computed type. | — | — |
| 15 | 12.1 | html/LMX_semantics.en.md:2094 | The first and fourth keep width 3 in TYPE; six elements then determine the other extent as 2. | `rule_s2093_01a` (../programs/rules/s2093_01a.lm2) | нет |
| 16 | 12.1 | html/LMX_semantics.en.md:2094 | The first and fourth keep width 3 in TYPE; six elements then determine the other extent as 2. | `rule_s2095_01a` (../programs/rules/s2095_01a.lm2) | нет |
| 17 | 12.1 | html/LMX_semantics.en.md:2094 | The first and fourth keep width 3 in TYPE; six elements then determine the other extent as 2. | `rule_s2095_01b` (../programs/rules/s2095_01b.lm2) | нет |
| 18 | 12.1 | html/LMX_semantics.en.md:2094 | To retain both extents, write `[2][3]int`. | `rule_s2093_01a` (../programs/rules/s2093_01a.lm2) | нет |
| 19 | 12.1 | html/LMX_semantics.en.md:2094 | To retain both extents, write `[2][3]int`. | `rule_s2095_01a` (../programs/rules/s2095_01a.lm2) | нет |
| 20 | 12.1 | html/LMX_semantics.en.md:2094 | To retain both extents, write `[2][3]int`. | `rule_s2095_01b` (../programs/rules/s2095_01b.lm2) | нет |
| 21 | 12.1 | html/LMX_semantics.en.md:2098 | A known zero product and zero length do not determine another axis: `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes, whereas `[2][0]int: []` is fully specified. | `rule_s2097_01b` (../programs/rules/s2097_01b.lm2) | нет |
| 22 | 12.1 | html/LMX_semantics.en.md:2098 | A known zero product and zero length do not determine another axis: `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes, whereas `[2][0]int: []` is fully specified. | `rule_s2099_01a` (../programs/rules/s2099_01a.lm2) | нет |
| 23 | 12.1 | html/LMX_semantics.en.md:2098 | A known zero product and zero length do not determine another axis: `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes, whereas `[2][0]int: []` is fully specified. | `rule_s2097_01a` (../programs/rules/s2097_01a.lm2) | нет |
| 24 | 12.1 | html/LMX_semantics.en.md:2098 | A known zero product and zero length do not determine another axis: `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes, whereas `[2][0]int: []` is fully specified. | `rule_s2097_01c` (../programs/rules/s2097_01c.lm2) | нет |
| 25 | 12.1 | html/LMX_semantics.en.md:2102 | When every extent is written, a flat list must hold exactly as many elements as the extents give: six for `[2][3]int`. | — | — |
| 26 | 12.1 | html/LMX_semantics.en.md:2104 | In `[2 * 3]int`, for example, the graph builder obtains 6 immediately and creates the same type as for `[6]int`. | — | — |
| 27 | 12.1 | html/LMX_semantics.en.md:2108 | Reusing the resulting requirement does not repeat these computations. | `rule_s2152_01a` (../programs/rules/s2152_01a.lm2) | нет |
| 28 | 12.1 | html/LMX_semantics.en.md:2121 | The number of axes and the pointer depth must be positive. | — | — |
| 29 | 12.1 | html/LMX_semantics.en.md:2125 | Thus `Struct[2]:= [a b]` writes that existing slot just like the spaced `Struct[2] := [a b]`; it is not an Array declaration. | — | — |
| 30 | 12.1 | html/LMX_semantics.en.md:2130 | Untyped `[]` therefore provides byte storage into which arbitrary flat data can be copied bytewise. | — | — |
| 31 | 12.1 | html/LMX_semantics.en.md:2134 | Consuming a constant requirement as TYPE obtains its shared description; each evaluation of a computed requirement creates a frame-local description. | — | — |
| 32 | 12.1 | html/LMX_semantics.en.md:2136 | For typed Arrays, assignment copies admitted elements into destination storage. | — | — |
| 33 | 12.1 | html/LMX_semantics.en.md:2136 | It preserves descriptor, parent, and TypeRef. | — | — |
| 34 | 12.1 | html/LMX_semantics.en.md:2142 | `b := u` is not an error: length 3 matches `[3]int`. | `rule_s2141_01a` (../programs/rules/s2141_01a.lm2) | нет |
| 35 | 12.1 | html/LMX_semantics.en.md:2144 | To retain an existing Array’s identity, pass a compatible pointer such as `@b` to an `@[]int` input. | — | — |
| 36 | 12.1 | html/LMX_semantics.en.md:2144 | The latter copies elements after checking shape. | — | — |
| 37 | 12.1 | html/LMX_semantics.en.md:2146 | An actual Array copy has separate backing. | — | — |
| 38 | 12.1 | html/LMX_semantics.en.md:2146 | Reference transport and returning a reference do not hide a copy to repair lifetime. | — | — |
| 39 | 12.1 | html/LMX_semantics.en.md:2146 | Shared backing remains subject to Message ownership boundaries. | — | — |
| 40 | 12.1 | html/LMX_semantics.en.md:2153 | A computed type retains its source head and the structure of its expressions. | — | — |
| 41 | 12.1 | html/LMX_semantics.en.md:2153 | Each evaluation runs in its own lexical context and creates a description in the frame’s local type descriptor. | — | — |
| 42 | 12.1 | html/LMX_semantics.en.md:2165 | The local description is not automatically interned into the shared table, even if another frame obtained equal extents; the description is itself a Structure subject to `satisfies`. | — | — |
| 43 | 12.1 | html/LMX_semantics.en.md:2167 | **Compatibility.** Equal TypeRefs identify one type; different local-description addresses do not prove incompatibility. | `rule_s2168_01a` (../programs/rules/s2168_01a.lm2) | нет |
| 44 | 12.1 | html/LMX_semantics.en.md:2169 | Compatibility when passing a pointer does not guarantee that the Arrays can be assigned to each other. | `rule_s2168_01a` (../programs/rules/s2168_01a.lm2) | нет |
| 45 | 12.1 | html/LMX_semantics.en.md:2169 | Compatibility when passing a pointer does not guarantee that the Arrays can be assigned to each other. | `rule_s2168_01b` (../programs/rules/s2168_01b.lm2) | нет |
| 46 | 12.1 | html/LMX_semantics.en.md:2169 | A parameter of type `@[]int` can point to a `[2][3]int` Array, which retains both axes. | `rule_s2168_01a` (../programs/rules/s2168_01a.lm2) | нет |
| 47 | 12.1 | html/LMX_semantics.en.md:2169 | A parameter of type `@[]int` can point to a `[2][3]int` Array, which retains both axes. | `rule_s2168_01b` (../programs/rules/s2168_01b.lm2) | нет |
| 48 | 12.1 | html/LMX_semantics.en.md:2176 | An admitted `sys.resize(S,n)` separately changes dynamic length/backing while retaining descriptor identity and respecting the written extents. | — | — |
| 49 | 12.1 | html/LMX_semantics.en.md:2176 | It does not turn fixed storage into dynamic storage. | — | — |
| 50 | 12.1 | html/LMX_semantics.en.md:2176 | Array assignment changes the elements and, where the length is not fixed, the length. | — | — |
| 51 | 12.1 | html/LMX_semantics.en.md:2176 | Raw addresses into backing retain ordinary relocation limitations after a resize. | — | — |
| 52 | 12.1 | html/LMX_semantics.en.md:2178 | A View keeps its validated instance access context in its system parent, separately from immutable TYPE and reserve. | — | — |
| 53 | 12.1 | html/LMX_semantics.en.md:2178 | Direct low-level descriptor writes must preserve the same invariants. | — | — |
| 54 | 12.1 | html/LMX_semantics.en.md:2186 | Raw L2 addresses do not move automatically with storage. | `block_e102` (../programs/book/e102.lm2) | нет |
| 55 | 12.1 | html/LMX_semantics.en.md:2192 | They do not independently check each coordinate. | — | — |
| 56 | 12.1 | html/LMX_semantics.en.md:2192 | Index computation must not wrap an invalid mathematical result into a valid element. | — | — |
| 57 | 12.1 | html/LMX_semantics.en.md:2194 | Intermediate coordinate steps create no row descriptors. | — | — |
| 58 | 12.1 | html/LMX_semantics.en.md:2208 | This replaces the address stored in destination slot 0. | — | — |
| 59 | 12.1 | html/LMX_semantics.en.md:2208 | The slot's own address stays unchanged; the pointed record is shared, not cloned or reparented. | — | — |
| 60 | 12.1 | html/LMX_semantics.en.md:2210 | Ordinary dense elements hold their declared T values. | — | — |
| 61 | 12.1 | html/LMX_semantics.en.md:2216 | Constant primitive, pointer and Array types use shared descriptions. | `block_e103` (../programs/book/e103.lm2) | нет |
| 62 | 12.1 | html/LMX_semantics.en.md:2216 | Constant primitive, pointer and Array types use shared descriptions. | `block_p_e103_names` (../programs/book/p_e103_names.lm2) | нет |
| 63 | 12.1 | html/LMX_semantics.en.md:2216 | Each evaluation of a computed type creates its concrete description in the current frame’s local type descriptor. | `block_e103` (../programs/book/e103.lm2) | нет |
| 64 | 12.1 | html/LMX_semantics.en.md:2216 | Each evaluation of a computed type creates its concrete description in the current frame’s local type descriptor. | `block_p_e103_names` (../programs/book/p_e103_names.lm2) | нет |
| 65 | 12.1 | html/LMX_semantics.en.md:2243 | Machine element types retain their C99 target-profile meaning, including plain `char` signedness. | — | — |
| 66 | 14.3 | html/LMX_semantics.en.md:2532 | [`copy`](LMX_semantics_guide.en.md#field-streams) takes one structural source, [`merge`](LMX_semantics_guide.en.md#copy-relations) at least two, and [`import`](#import-receiver) at least one. | — | — |
| 67 | 14.3 | html/LMX_semantics.en.md:2532 | Pass a named Structure whole as a pointer: `copy(@Source)` or `merge(@Model @Values)`. | — | — |
| 68 | 14.3 | html/LMX_semantics.en.md:2544 | Copy transfers the address held in each source slot. | — | — |
| 69 | 14.3 | html/LMX_semantics.en.md:2544 | It neither transfers the source slot's own address nor creates another copy of the pointed value record. | — | — |
| 70 | 14.3 | html/LMX_semantics.en.md:2544 | The new slot has its own identity; the field name is read from the shared value address. | — | — |
| 71 | 14.3 | html/LMX_semantics.en.md:2544 | Copying the reference creates no separate name binding for the receiving slot. | — | — |
| 72 | 14.3 | html/LMX_semantics.en.md:2544 | Replacing that slot affects only it; an admitted mutation of the shared target is visible through every reference to that target. | — | — |
| 73 | 14.3 | html/LMX_semantics.en.md:2555 | Copied receives new slots that initially hold Original's addresses. | — | — |
| 74 | 14.3 | html/LMX_semantics.en.md:2555 | The `copy` syntax stays in the source graph; the surrounding namespace consumes the operation's result when its role requires it. | — | — |
| 75 | 14.3 | html/LMX_semantics.en.md:2555 | Inspecting the source or parsing it does not perform the operation. | — | — |
| 76 | 14.3 | html/LMX_semantics.en.md:2555 | A path from outside, such as `Copied\x`, reads what is written and does not see the result of the copy; to work with the fields of the result, take it into the frame: `c :@ (copy(@Original))`, then `c | — | — |
| 77 | 14.3 | html/LMX_semantics.en.md:2557 | Copying an lmx value retains its target address; the target's header belongs to the actual Structure. | — | — |
| 78 | 14.3 | html/LMX_semantics.en.md:2577 | return: copied\right\value * 100 + SharedValue\value | — | — |
| 79 | 14.3 | html/LMX_semantics.en.md:2580 | `copied` has new slots, but both retain their original target addresses. | — | — |
| 80 | 14.3 | html/LMX_semantics.en.md:2580 | Writing through `copied\left` changes `SharedValue\value`; reading through `copied\right` or directly through `SharedValue` gives the same 21. | — | — |
| 81 | 14.3 | html/LMX_semantics.en.md:2580 | [Full explanation of shared targets](../docs/spec/patterns/LMX_regression_examples.to_fable.en.md#g03--copy-preserves-the-stored-target-addresses). | — | — |
| 82 | 14.3 | html/LMX_semantics.en.md:2582 | ![After the write through copied\left the same record is visible via copied\right and SharedValue.](figures/LMX_semantics-twopaths.en.svg) | — | — |
| 83 | 14.3 | html/LMX_semantics.en.md:2587 | The first source of one merge supplies the model layout. | — | — |
| 84 | 14.3 | html/LMX_semantics.en.md:2587 | A later compatible named field replaces its matching model slot; unmatched fields append in source order. | — | — |
| 85 | 14.3 | html/LMX_semantics.en.md:2596 | This replaces the model's y within one composition. | `unnamed_field_merged` (../programs/unnamed_field_merged.lm2) | нет |
| 86 | 14.3 | html/LMX_semantics.en.md:2596 | Repeated named fields may coexist in the surrounding graph, including an occurrence outside the merge. | `unnamed_field_merged` (../programs/unnamed_field_merged.lm2) | нет |
| 87 | 14.3 | html/LMX_semantics.en.md:2598 | Source arity and output field count are independent: one empty Structure is still one source for copy; no source or several sources violate copy's arity. | `unnamed_field_merged` (../programs/unnamed_field_merged.lm2) | нет |
| 88 | 14.3 | html/LMX_semantics.en.md:2600 | A path from outside, such as `Combined\y`, reads what is written and does not see the result of the merge; to read a field of the result, take it into the frame: `m :@ (merge(@Original @Replacement))` | — | — |
| 89 | 14.3 | html/LMX_semantics.en.md:2605 | Merge copies the complete used graph, including required references and lexical chains to a zero parent. | — | — |
| 90 | 14.3 | html/LMX_semantics.en.md:2605 | One shared map covers all sources and fields, so one source target becomes one copied target and cycles remain cycles. | — | — |
| 91 | 14.3 | html/LMX_semantics.en.md:2605 | Parent links and internal references use that same map. | — | — |
| 92 | 14.3 | html/LMX_semantics.en.md:2605 | Required copied ancestors do not become extra visible result fields. | — | — |
| 93 | 14.3 | html/LMX_semantics.en.md:2607 | If Holder contains a reference to Model, `(merge(@Model @Holder))` directs the copied reference to the established copy of Model. | — | — |
| 94 | 14.3 | html/LMX_semantics.en.md:2607 | It does not retain the original mutable Model or create a third independent copy. | — | — |
| 95 | 14.3 | html/LMX_semantics.en.md:2607 | An ordinary `Struct1: Struct2` contains a reference occurrence, which is copied as a reference relationship rather than treated as a textual subtree. | — | — |
| 96 | 14.3 | html/LMX_semantics.en.md:2609 | Its slots differ from those of copied lexical owners, even when references in both reach the same nested Structure. | — | — |
| 97 | 14.3 | html/LMX_semantics.en.md:2609 | To update a copied method's state, select its actual copied DATA or lexical owner; replacing a slot in the output group changes that slot alone. | — | — |
| 98 | 14.3 | html/LMX_semantics.en.md:2609 | Receiving the fields into another DATA namespace preserves the method’s parent and lexical scope. | — | — |
| 99 | 14.3 | html/LMX_semantics.en.md:2611 | Mutable used graph material receives distinct storage, with two retention rules: | — | — |
| 100 | 14.3 | html/LMX_semantics.en.md:2616 | Arbitrary raw pointer arrays are not assumed to be valid LMX graphs. | — | — |
| 101 | 14.3 | html/LMX_semantics.en.md:2616 | The copying map does not capture caller frames, bind arguments, create defaults from a checked template, or alter dynamic-input priority. | — | — |
| 102 | 14.3 | html/LMX_semantics.en.md:2620 | `sys.changeParent(@Struct @Parent)` explicitly changes the existing target's parent, and all its aliases observe that change. | — | — |
| 103 | 14.3 | html/LMX_semantics.en.md:2620 | `moveField` keeps its separate move contract. | — | — |
| 104 | 14.3 | html/LMX_semantics.en.md:2620 | Merge assigns parents to new copies through its map without modifying source parents. | — | — |
| 105 | 14.3 | html/LMX_semantics.en.md:2622 | After `copy` the method uses the original header. | — | — |
| 106 | 14.3 | html/LMX_semantics.en.md:2622 | Following `merge` a copied method uses its copied parent and lexical owner. | — | — |
| 107 | 14.3 | html/LMX_semantics.en.md:2627 | A copied declaration may supply its actual callable's default, while matching a named signature copies no default from the signature template. | — | — |
| 108 | 14.3 | html/LMX_semantics.en.md:2629 | Copy and merge do not compile native variants, register machine entries, or extend stack lifetimes. | — | — |
| 109 | 14.3 | html/LMX_semantics.en.md:2629 | Each method retains its own named failure and access/admission checks; a later refusal does not roll back already completed effects. | — | — |
| 110 | 14.3 | html/LMX_semantics.en.md:2629 | Import's root-constant filter does not remove mutable fields from copy or merge. | — | — |
| 111 | 14.3 | html/LMX_semantics.en.md:2634 | Use copy when new slots should continue to address the existing records, including their sharing and cycles. | — | — |
| 112 | 14.3 | html/LMX_semantics.en.md:2634 | Use merge when mutable records and their required lexical relationships should be duplicated together. | — | — |
| 113 | 14.3 | html/LMX_semantics.en.md:2634 | In either case, distinguish replacing a container slot from changing a shared target reached through it. | — | — |
| 114 | 14.3 | html/LMX_semantics.en.md:2639 | Functional methods operate on values and signatures; tables hold query data; Messages define ownership and execution. | — | — |

## Строки copy_/merge_ без строки книги (имя строки)

| строка приёмки | программа | флаг плоская | заметка (коротко) |
|---|---|---|---|
| `copy_address` | copy_address.lm2 | нет | an address the copier does not place is carried as a number |
| `copy_path_inside` | copy_path_inside.lm2 | нет | (a) a pointer place written as a path into the copied part: the copy's own target; the maker's cell stays 6 |
| `copy_path_outside` | copy_path_outside.lm2 | нет | (b) a pointer place to a target outside the copied Structure: the target is copied too, read as 6 and written  |
| `copy_path_block` | copy_path_block.lm2 | нет | a written pointer place first named in a block is the activation s |
| `copy_merge_frame` | copy_merge_frame.lm2 | нет | a method of a Structure written `copy(@A)` reads A's own records, of one written `merge(@A @B)` its activation |
| `copy_path_stored` | copy_path_stored.lm2 | нет | an explicit store into a pointer declared with 0, before the Thread is made: it aims at the copy's cell |
| `copy_shared` | copy_shared.lm2 | нет | semantics 14.3.1 (0 is 2121); needs coder's apply221.py, without it the `:@ @X` record is not written |
| `merge_model` | merge_model.lm2 | нет | `merge(@Model ())`: a copy, the model unchanged |
| `merge_twice` | merge_twice.lm2 | нет | two copies are apart (412) |
| `copy_length` | copy_length.lm2 | нет | copy of two fields |
| `copy_write` | copy_write.lm2 | нет | a write through a copy reaches the shared record |
| `merge_shared` | merge_shared.lm2 | нет | sharing kept inside the copy (507); green with and without apply221 |
| `copy_length_bare` | copy_length_bare.lm2 | нет | length of a copy held by `:@` |
| `merge_two` | ../programs/merge_two.lm2 | нет | examples: merge of several sources in code (semantics 14.3) |
| `merge_three` | ../programs/merge_three.lm2 | нет | examples: merge of several sources in code (semantics 14.3) |
| `merge_same` | ../programs/merge_same.lm2 | нет | examples: merge of several sources in code (semantics 14.3) |
| `merge_last` | ../programs/merge_last.lm2 | нет | examples: merge of several sources in code (semantics 14.3) |
| `merge_pointer` | ../programs/merge_pointer.lm2 | нет | examples: merge of several sources in code (semantics 14.3) |
| `merge_one_map` | ../programs/merge_one_map.lm2 | нет | examples: merge of several sources in code (semantics 14.3) |
| `merge_to_model` | ../programs/merge_to_model.lm2 | нет | examples: merge of several sources in code (semantics 14.3) |
| `merge_other_type` | ../programs/merge_other_type.lm2 | нет | examples: merge of several sources in code (semantics 14.3) |
| `copy_computed` | ../programs/copy_computed.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_conditional` | ../programs/copy_conditional.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_conditional_other` | ../programs/copy_conditional_other.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_empty` | ../programs/copy_empty.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_mid` | ../programs/copy_mid.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_negative` | ../programs/copy_negative.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_outside` | ../programs/copy_outside.lm2 | нет | a bound of a bracket slice outside the Array is clipped to its edge (TERNARY_AND_SLICES :52, WALK-NOTES 66); a |
| `copy_own` | ../programs/copy_own.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_reverse` | ../programs/copy_reverse.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_step` | ../programs/copy_step.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `copy_zero_step` | ../programs/copy_zero_step.lm2 | нет | examples: a slice given as the value of an Array is a new Array (semantics :752-758) |
| `merge_retain_beside` | ../programs/merge_retain_beside.lm2 | нет | the branch is kept; refused at the merge before |
| `merge_retain_nested` | ../programs/merge_retain_nested.lm2 | нет | the branch is kept; refused at the merge before |
| `merge_retain_one_source` | ../programs/merge_retain_one_source.lm2 | нет | the branch is kept; refused at the merge before |
| `merge_copy_independent` | ../programs/merge_copy_independent.lm2 | нет | examples: one qualifier alone is no retention: the branch is copied |
| `merge_copy_one_source` | ../programs/merge_copy_one_source.lm2 | нет | examples: one source with no qualifier: a copy, as before |
| `merge_copy_one_independent` | ../programs/merge_copy_one_independent.lm2 | нет | examples: one source, one qualifier: copied |
| `copy_path_shared` | ../programs/copy_path_shared.lm2 | нет | s2499/02a: a copy shares the records of its source, a write into the source is seen by the path of the copy |
| `copy_path_other` | ../programs/copy_path_other.lm2 | нет | s2499/02b: the other field |
| `merge_path_last` | ../programs/merge_path_last.lm2 | нет | s2542/01a, due 9: the result of a merge is composed once a frame and shared by its uses, which is not written  |
| `copy_path_store` | ../programs/copy_path_store.lm2 | нет | a store by the path of a copy goes into the shared record |
| `merge_held_link` | ../programs/merge_held_link.lm2 | нет | a branch under `independent: immutable:` stays: the copy refers to the original |
| `merge_held_inside` | ../programs/merge_held_inside.lm2 | нет | a Structure inside the branch |
| `merge_held_own_link` | ../programs/merge_held_own_link.lm2 | нет | a branch with a reference inside itself |
| `merge_held_one_only` | ../programs/merge_held_one_only.lm2 | нет | what is `immutable` alone is copied |
| `merge_held_read` | ../programs/merge_held_read.lm2 | нет | the branch is read through the copy; the rest of the copy is its own |
| `merge_held_twice` | ../programs/merge_held_twice.lm2 | нет | two references to one branch stay one |
| `merge_held_mutable` | ../programs/merge_held_mutable.lm2 | нет | refused when the graph is taken; at the merge before |
| `merge_held_mutable_path` | ../programs/merge_held_mutable_path.lm2 | нет | refused when the graph is taken; at the merge before |
| `merge_held_immutable_target` | ../programs/merge_held_immutable_target.lm2 | нет | it refers to another immutable Structure: kept |
| `copy_path_read_refused` | ../programs/copy_path_read_refused.lm2 | нет | a path from outside into a Structure written as a copy (LMX_semantics 14.3, 17.3.11) |
| `copy_frame_shared` | ../programs/copy_frame_shared.lm2 | нет | a write into the source is seen through its copy in the frame |
| `copy_frame_other` | ../programs/copy_frame_other.lm2 | нет | the other field of the copy in the frame |
| `copy_frame_store` | ../programs/copy_frame_store.lm2 | нет | a store through the copy in the frame goes into the shared record |
| `copy_own_method` | ../programs/copy_own_method.lm2 | нет | the own method of a Structure written as a copy reads the fields of the source |
