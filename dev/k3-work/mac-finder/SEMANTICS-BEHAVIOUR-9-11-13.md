# Поведение в книге: 9.3, 11.3, #group-assign, 13.6, руководство, DECISIONS (часть 2, 29 декабря 2026)

Только поиск. Книга: `html/LMX_semantics.en.md`: 9.3 — 1645–1698 (там же нумерация «9.3»), 11.3 — 1986–2033, group-assign — 2493–2529, 13.6 — 2401–2410. Руководство `html/LMX_semantics_guide.en.md`: предложения с ключевыми словами (строка). Строки приёмки из книги сопоставлены по заметке (±2 строки); для руководства — 0 совпадений по заметкам. DECISIONS.md — блок `structure-type-makes-new-instances` (строка 789). Плоская — эвристика из части 1.

| № | раздел | file:line | предложение | строки приёмки | плоская |
|---|---|---|---|---|---|
| 1 | 9.3 | html/LMX_semantics.en.md:1653 | Modifiers do not extend TypeRef or create combinations of types. | `rule_s1655_01a` (../programs/rules/s1655_01a.lm2) | нет |
| 2 | 9.3 | html/LMX_semantics.en.md:1653 | Modifiers do not extend TypeRef or create combinations of types. | `rule_s1655_01b` (../programs/rules/s1655_01b.lm2) | нет |
| 3 | 9.3 | html/LMX_semantics.en.md:1653 | Modifiers do not extend TypeRef or create combinations of types. | `rule_s1653_02a` (../programs/rules/s1653_02a.lm2) | нет |
| 4 | 9.3 | html/LMX_semantics.en.md:1653 | Their written forms remain in the graph, and the translator consumes the marks when preparing code. | `rule_s1655_01a` (../programs/rules/s1655_01a.lm2) | нет |
| 5 | 9.3 | html/LMX_semantics.en.md:1653 | Their written forms remain in the graph, and the translator consumes the marks when preparing code. | `rule_s1655_01b` (../programs/rules/s1655_01b.lm2) | нет |
| 6 | 9.3 | html/LMX_semantics.en.md:1653 | Their written forms remain in the graph, and the translator consumes the marks when preparing code. | `rule_s1653_02a` (../programs/rules/s1653_02a.lm2) | нет |
| 7 | 9.3 | html/LMX_semantics.en.md:1653 | Native L2 neither reads them automatically nor tracks graph reads or writes. | `rule_s1655_01a` (../programs/rules/s1655_01a.lm2) | нет |
| 8 | 9.3 | html/LMX_semantics.en.md:1653 | Native L2 neither reads them automatically nor tracks graph reads or writes. | `rule_s1655_01b` (../programs/rules/s1655_01b.lm2) | нет |
| 9 | 9.3 | html/LMX_semantics.en.md:1653 | Native L2 neither reads them automatically nor tracks graph reads or writes. | `rule_s1653_02a` (../programs/rules/s1653_02a.lm2) | нет |
| 10 | 9.3 | html/LMX_semantics.en.md:1653 | `const` and `case` apply only to direct children of their group. | `rule_s1655_01a` (../programs/rules/s1655_01a.lm2) | нет |
| 11 | 9.3 | html/LMX_semantics.en.md:1653 | `const` and `case` apply only to direct children of their group. | `rule_s1655_01b` (../programs/rules/s1655_01b.lm2) | нет |
| 12 | 9.3 | html/LMX_semantics.en.md:1653 | `const` and `case` apply only to direct children of their group. | `rule_s1653_02a` (../programs/rules/s1653_02a.lm2) | нет |
| 13 | 9.3 | html/LMX_semantics.en.md:1653 | A direct `case` child with a type head is a branch, not a declaration; nested declarations retain their ordinary role. | `rule_s1655_01a` (../programs/rules/s1655_01a.lm2) | нет |
| 14 | 9.3 | html/LMX_semantics.en.md:1653 | A direct `case` child with a type head is a branch, not a declaration; nested declarations retain their ordinary role. | `rule_s1655_01b` (../programs/rules/s1655_01b.lm2) | нет |
| 15 | 9.3 | html/LMX_semantics.en.md:1653 | A direct `case` child with a type head is a branch, not a declaration; nested declarations retain their ordinary role. | `rule_s1653_02a` (../programs/rules/s1653_02a.lm2) | нет |
| 16 | 9.3 | html/LMX_semantics.en.md:1657 | `const` protects a binding in a frame or namespace. | `rule_s1655_01a` (../programs/rules/s1655_01a.lm2) | нет |
| 17 | 9.3 | html/LMX_semantics.en.md:1657 | `const` protects a binding in a frame or namespace. | `rule_s1655_01b` (../programs/rules/s1655_01b.lm2) | нет |
| 18 | 9.3 | html/LMX_semantics.en.md:1657 | A declared Structure name has a constant binding without `const`. | `rule_s1655_01a` (../programs/rules/s1655_01a.lm2) | нет |
| 19 | 9.3 | html/LMX_semantics.en.md:1657 | A declared Structure name has a constant binding without `const`. | `rule_s1655_01b` (../programs/rules/s1655_01b.lm2) | нет |
| 20 | 9.3 | html/LMX_semantics.en.md:1659 | For a pointer, `const` prevents pointer replacement; `immutable` protects its target. | — | — |
| 21 | 9.3 | html/LMX_semantics.en.md:1659 | `const: immutable` combines both protections. | — | — |
| 22 | 9.3 | html/LMX_semantics.en.md:1659 | The modifier remains in the graph, for example on the path `D\const\Inner`. | — | — |
| 23 | 9.3 | html/LMX_semantics.en.md:1663 | `immutable` applies to a primitive, a selected Structure tree, or an Array with its descriptor and elements. | — | — |
| 24 | 9.3 | html/LMX_semantics.en.md:1663 | All references preserve its identity; qualification does not create a copy. | — | — |
| 25 | 9.3 | html/LMX_semantics.en.md:1663 | An immutable external-resource descriptor does not prevent changes to the external resource itself. | — | — |
| 26 | 9.3 | html/LMX_semantics.en.md:1665 | A new value receives its immutable mark before publication, after the ordinary preflight. | — | — |
| 27 | 9.3 | html/LMX_semantics.en.md:1665 | Its base TypeRef is retained; no separate immutable description is created for each base type. | — | — |
| 28 | 9.3 | html/LMX_semantics.en.md:1665 | An existing immutable value retains protection; `immutable: Existing` does not make a published mutable Structure immutable merely by changing a mark. | — | — |
| 29 | 9.3 | html/LMX_semantics.en.md:1667 | Before publication, the whole constructed immutable tree is checked. | — | — |
| 30 | 9.3 | html/LMX_semantics.en.md:1667 | This is an immutable-construction rule, separate from checking used fields through `satisfies`: | — | — |
| 31 | 9.3 | html/LMX_semantics.en.md:1676 | Primitives and methods are leaves of the parent topology. | — | — |
| 32 | 9.3 | html/LMX_semantics.en.md:1676 | Data already stored in a method must meet the immutable requirement; inspecting CODE creates no future locals or results. | — | — |
| 33 | 9.3 | html/LMX_semantics.en.md:1676 | A reference to an external Array does not include its storage in the parent tree. | — | — |
| 34 | 9.3 | html/LMX_semantics.en.md:1676 | An immutable Array follows Array construction rules. | — | — |
| 35 | 9.3 | html/LMX_semantics.en.md:1678 | Calling a method, changing a local pointer or constructing a `merge` result does not remove protection from the original value. | — | — |
| 36 | 9.3 | html/LMX_semantics.en.md:1680 | Checking finishes before the entire immutable result is published. | — | — |
| 37 | 9.3 | html/LMX_semantics.en.md:1680 | Failure publishes no partial result; earlier effects and writes are not rolled back. | — | — |
| 38 | 9.3 | html/LMX_semantics.en.md:1682 | The interpreter rejects an immutable write before changing the value. | — | — |
| 39 | 9.3 | html/LMX_semantics.en.md:1686 | `independent` constructs a root with parent = 0, retaining its fields and internal links. | — | — |
| 40 | 9.3 | html/LMX_semantics.en.md:1686 | It does not change an existing object's parent. | — | — |
| 41 | 9.3 | html/LMX_semantics.en.md:1688 | A method inside an independent Structure accesses its fields through internal links and uses explicit references, permitted `context` inputs and Messages. | `rule_s1690_01a` (../programs/rules/s1690_01a.lm2) | нет (метод) |
| 42 | 9.3 | html/LMX_semantics.en.md:1688 | A method inside an independent Structure accesses its fields through internal links and uses explicit references, permitted `context` inputs and Messages. | `rule_s1690_01b` (../programs/rules/s1690_01b.lm2) | нет (метод) |
| 43 | 9.3 | html/LMX_semantics.en.md:1688 | External names reached only through the removed parent link are unavailable. | `rule_s1690_01a` (../programs/rules/s1690_01a.lm2) | нет (метод) |
| 44 | 9.3 | html/LMX_semantics.en.md:1688 | External names reached only through the removed parent link are unavailable. | `rule_s1690_01b` (../programs/rules/s1690_01b.lm2) | нет (метод) |
| 45 | 9.3 | html/LMX_semantics.en.md:1688 | A supplied Array retains its dimensions and ordinary transfer rules. | `rule_s1690_01a` (../programs/rules/s1690_01a.lm2) | нет (метод) |
| 46 | 9.3 | html/LMX_semantics.en.md:1688 | A supplied Array retains its dimensions and ordinary transfer rules. | `rule_s1690_01b` (../programs/rules/s1690_01b.lm2) | нет (метод) |
| 47 | 9.3 | html/LMX_semantics.en.md:1692 | A modifier receives a value or declaration. | `rule_s1690_01a` (../programs/rules/s1690_01a.lm2) | нет (метод) |
| 48 | 9.3 | html/LMX_semantics.en.md:1692 | A modifier receives a value or declaration. | `rule_s1690_01b` (../programs/rules/s1690_01b.lm2) | нет (метод) |
| 49 | 9.3 | html/LMX_semantics.en.md:1692 | Its position and grouping determine the argument: a declaration tail, returned expression or `merge` argument follows the corresponding method's contract. | `rule_s1690_01a` (../programs/rules/s1690_01a.lm2) | нет (метод) |
| 50 | 9.3 | html/LMX_semantics.en.md:1692 | Its position and grouping determine the argument: a declaration tail, returned expression or `merge` argument follows the corresponding method's contract. | `rule_s1690_01b` (../programs/rules/s1690_01b.lm2) | нет (метод) |
| 51 | 9.3 | html/LMX_semantics.en.md:1694 | `const(a :int 1; b :int 2)` processes two declarations. | — | — |
| 52 | 9.3 | html/LMX_semantics.en.md:1694 | `const: (a :int 1; b :int 2)` supplies one anonymous Structure as DATA. | — | — |
| 53 | 9.3 | html/LMX_semantics.en.md:1696 | `independent` also sets the new root’s parent. | — | — |
| 54 | 11.3 | html/LMX_semantics.en.md:1988 | An assignment resolves its destination and obtains the required right-hand side once; the order of the two is not defined, as in C. | `rule_s1990_01a` (../programs/rules/s1990_01a.lm2) | нет |
| 55 | 11.3 | html/LMX_semantics.en.md:1988 | An assignment resolves its destination and obtains the required right-hand side once; the order of the two is not defined, as in C. | `rule_s1990_01b` (../programs/rules/s1990_01b.lm2) | нет |
| 56 | 11.3 | html/LMX_semantics.en.md:1999 | For `p :@int`, the assignment `p := 16384` checks address 16384; it does not store the integer into the pointed-to cell. | `block_p_e099_elements` (../programs/book/p_e099_elements.lm2) | нет |
| 57 | 11.3 | html/LMX_semantics.en.md:1999 | For `p :@int`, the assignment `p := 16384` checks address 16384; it does not store the integer into the pointed-to cell. | `block_p_e099_nothrows` (../programs/book/p_e099_nothrows.lm2) | нет |
| 58 | 11.3 | html/LMX_semantics.en.md:1999 | For `p :@int`, the assignment `p := 16384` checks address 16384; it does not store the integer into the pointed-to cell. | `rule_s1998_02a` (../programs/rules/s1998_02a.lm2) | нет |
| 59 | 11.3 | html/LMX_semantics.en.md:1999 | For `p :@int`, the assignment `p := 16384` checks address 16384; it does not store the integer into the pointed-to cell. | `rule_s2000_03a` (../programs/rules/s2000_03a.lm2) | нет |
| 60 | 11.3 | html/LMX_semantics.en.md:1999 | For `p :@int`, the assignment `p := 16384` checks address 16384; it does not store the integer into the pointed-to cell. | `rule_s2000_02a` (../programs/rules/s2000_02a.lm2) | нет |
| 61 | 11.3 | html/LMX_semantics.en.md:1999 | A failed address check does not change that interpretation. | `block_p_e099_elements` (../programs/book/p_e099_elements.lm2) | нет |
| 62 | 11.3 | html/LMX_semantics.en.md:1999 | A failed address check does not change that interpretation. | `block_p_e099_nothrows` (../programs/book/p_e099_nothrows.lm2) | нет |
| 63 | 11.3 | html/LMX_semantics.en.md:1999 | A failed address check does not change that interpretation. | `rule_s1998_02a` (../programs/rules/s1998_02a.lm2) | нет |
| 64 | 11.3 | html/LMX_semantics.en.md:1999 | A failed address check does not change that interpretation. | `rule_s2000_03a` (../programs/rules/s2000_03a.lm2) | нет |
| 65 | 11.3 | html/LMX_semantics.en.md:1999 | A failed address check does not change that interpretation. | `rule_s2000_02a` (../programs/rules/s2000_02a.lm2) | нет |
| 66 | 11.3 | html/LMX_semantics.en.md:1999 | Address zero is admitted as null through the same mechanism, so `p := 0` needs no special assignment rule. | `block_p_e099_elements` (../programs/book/p_e099_elements.lm2) | нет |
| 67 | 11.3 | html/LMX_semantics.en.md:1999 | Address zero is admitted as null through the same mechanism, so `p := 0` needs no special assignment rule. | `block_p_e099_nothrows` (../programs/book/p_e099_nothrows.lm2) | нет |
| 68 | 11.3 | html/LMX_semantics.en.md:1999 | Address zero is admitted as null through the same mechanism, so `p := 0` needs no special assignment rule. | `rule_s1998_02a` (../programs/rules/s1998_02a.lm2) | нет |
| 69 | 11.3 | html/LMX_semantics.en.md:1999 | Address zero is admitted as null through the same mechanism, so `p := 0` needs no special assignment rule. | `rule_s2000_03a` (../programs/rules/s2000_03a.lm2) | нет |
| 70 | 11.3 | html/LMX_semantics.en.md:1999 | Address zero is admitted as null through the same mechanism, so `p := 0` needs no special assignment rule. | `rule_s2000_02a` (../programs/rules/s2000_02a.lm2) | нет |
| 71 | 11.3 | html/LMX_semantics.en.md:2001 | Assignment to a typed Array checks the type and the written extents, and saves the required source values before writing. | `block_p_e099_elements` (../programs/book/p_e099_elements.lm2) | нет |
| 72 | 11.3 | html/LMX_semantics.en.md:2001 | Assignment to a typed Array checks the type and the written extents, and saves the required source values before writing. | `block_p_e099_nothrows` (../programs/book/p_e099_nothrows.lm2) | нет |
| 73 | 11.3 | html/LMX_semantics.en.md:2001 | Assignment to a typed Array checks the type and the written extents, and saves the required source values before writing. | `rule_s2000_03a` (../programs/rules/s2000_03a.lm2) | нет |
| 74 | 11.3 | html/LMX_semantics.en.md:2001 | Assignment to a typed Array checks the type and the written extents, and saves the required source values before writing. | `rule_s2000_02a` (../programs/rules/s2000_02a.lm2) | нет |
| 75 | 11.3 | html/LMX_semantics.en.md:2001 | Passing a pointer allows a shared target. | `block_p_e099_elements` (../programs/book/p_e099_elements.lm2) | нет |
| 76 | 11.3 | html/LMX_semantics.en.md:2001 | Passing a pointer allows a shared target. | `block_p_e099_nothrows` (../programs/book/p_e099_nothrows.lm2) | нет |
| 77 | 11.3 | html/LMX_semantics.en.md:2001 | Passing a pointer allows a shared target. | `rule_s2000_03a` (../programs/rules/s2000_03a.lm2) | нет |
| 78 | 11.3 | html/LMX_semantics.en.md:2001 | Passing a pointer allows a shared target. | `rule_s2000_02a` (../programs/rules/s2000_02a.lm2) | нет |
| 79 | 11.3 | html/LMX_semantics.en.md:2003 | The declaration `held :@ (group)`, including `held :@ ()`, creates a pointer to the written anonymous Structure. | `block_p_e099_elements` (../programs/book/p_e099_elements.lm2) | нет |
| 80 | 11.3 | html/LMX_semantics.en.md:2003 | The declaration `held :@ (group)`, including `held :@ ()`, creates a pointer to the written anonymous Structure. | `block_p_e099_nothrows` (../programs/book/p_e099_nothrows.lm2) | нет |
| 81 | 11.3 | html/LMX_semantics.en.md:2003 | To redirect another pointer to a newly constructed group, first write `replacement :@ (copy(@Source))`, then `p := replacement`. | `block_p_e099_elements` (../programs/book/p_e099_elements.lm2) | нет |
| 82 | 11.3 | html/LMX_semantics.en.md:2003 | To redirect another pointer to a newly constructed group, first write `replacement :@ (copy(@Source))`, then `p := replacement`. | `block_p_e099_nothrows` (../programs/book/p_e099_nothrows.lm2) | нет |
| 83 | 11.3 | html/LMX_semantics.en.md:2003 | The second line has an ordinary pointer value on the right, so pointer assignment applies. | `block_p_e099_elements` (../programs/book/p_e099_elements.lm2) | нет |
| 84 | 11.3 | html/LMX_semantics.en.md:2003 | The second line has an ordinary pointer value on the right, so pointer assignment applies. | `block_p_e099_nothrows` (../programs/book/p_e099_nothrows.lm2) | нет |
| 85 | 11.3 | html/LMX_semantics.en.md:2005 | An Array instance arises under the common place-filling rules. | — | — |
| 86 | 11.3 | html/LMX_semantics.en.md:2005 | A supplied actual replaces its own default; an unused default is not evaluated. | — | — |
| 87 | 11.3 | html/LMX_semantics.en.md:2005 | A computed type first receives a description in the frame’s local type descriptor. | — | — |
| 88 | 11.3 | html/LMX_semantics.en.md:2007 | Declaring a pointer creates its place and required type descriptions, not a target Array instance. | — | — |
| 89 | 11.3 | html/LMX_semantics.en.md:2007 | Ready static primitive, pointer and Array descriptions are shared across the process. | — | — |
| 90 | 11.3 | html/LMX_semantics.en.md:2009 | A computed description retains the complete source expression and its lexical context, and each evaluation creates it in the frame’s local type descriptor. | — | — |
| 91 | 11.3 | html/LMX_semantics.en.md:2009 | It is itself a Structure checked through `satisfies`; equal computed extents do not require equal local-description addresses. | — | — |
| 92 | 11.3 | html/LMX_semantics.en.md:2031 | `destination` retains its `[]int` type, length 3 and original descriptor. | `block_e100` (../programs/book/e100.lm2) | нет |
| 93 | 11.3 | html/LMX_semantics.en.md:2031 | `destination` retains its `[]int` type, length 3 and original descriptor. | `rule_s2033_01b` (../programs/rules/s2033_01b.lm2) | нет |
| 94 | 11.3 | html/LMX_semantics.en.md:2031 | `destination` retains its `[]int` type, length 3 and original descriptor. | `rule_s2033_02a` (../programs/rules/s2033_02a.lm2) | нет |
| 95 | 11.3 | html/LMX_semantics.en.md:2031 | [Array assignment contract](../docs/spec/ARRAY_STORAGE.en.md#array-admission). | `block_e100` (../programs/book/e100.lm2) | нет |
| 96 | 11.3 | html/LMX_semantics.en.md:2031 | [Array assignment contract](../docs/spec/ARRAY_STORAGE.en.md#array-admission). | `rule_s2033_01b` (../programs/rules/s2033_01b.lm2) | нет |
| 97 | 11.3 | html/LMX_semantics.en.md:2031 | [Array assignment contract](../docs/spec/ARRAY_STORAGE.en.md#array-admission). | `rule_s2033_02a` (../programs/rules/s2033_02a.lm2) | нет |
| 98 | group-assign | html/LMX_semantics.en.md:2494 | For `(a b c) := (c d a)`, the grouper passes one left group and one right group to assignment. | `rule_s2496_01c` (../programs/rules/s2496_01c.lm2) | нет (метод) |
| 99 | group-assign | html/LMX_semantics.en.md:2494 | For `(a b c) := (c d a)`, the grouper passes one left group and one right group to assignment. | `rule_s2496_01a` (../programs/rules/s2496_01a.lm2) | нет (метод) |
| 100 | group-assign | html/LMX_semantics.en.md:2494 | The assignment consumer resolves left PLACE occurrences and right values. | `rule_s2496_01c` (../programs/rules/s2496_01c.lm2) | нет (метод) |
| 101 | group-assign | html/LMX_semantics.en.md:2494 | The assignment consumer resolves left PLACE occurrences and right values. | `rule_s2496_01a` (../programs/rules/s2496_01a.lm2) | нет (метод) |
| 102 | group-assign | html/LMX_semantics.en.md:2494 | It obtains and retains every demanded RHS value, then checks count, shape and admission before the first store. | `rule_s2496_01c` (../programs/rules/s2496_01c.lm2) | нет (метод) |
| 103 | group-assign | html/LMX_semantics.en.md:2494 | It obtains and retains every demanded RHS value, then checks count, shape and admission before the first store. | `rule_s2496_01a` (../programs/rules/s2496_01a.lm2) | нет (метод) |
| 104 | group-assign | html/LMX_semantics.en.md:2494 | Earlier evaluation effects are not rolled back. | `rule_s2496_01c` (../programs/rules/s2496_01c.lm2) | нет (метод) |
| 105 | group-assign | html/LMX_semantics.en.md:2494 | Earlier evaluation effects are not rolled back. | `rule_s2496_01a` (../programs/rules/s2496_01a.lm2) | нет (метод) |
| 106 | group-assign | html/LMX_semantics.en.md:2494 | Matching is positional, independent of field names, and each destination occurrence is resolved once. | `rule_s2496_01c` (../programs/rules/s2496_01c.lm2) | нет (метод) |
| 107 | group-assign | html/LMX_semantics.en.md:2494 | Matching is positional, independent of field names, and each destination occurrence is resolved once. | `rule_s2496_01a` (../programs/rules/s2496_01a.lm2) | нет (метод) |
| 108 | group-assign | html/LMX_semantics.en.md:2504 | The source graph keeps every written parenthesis. | — | — |
| 109 | group-assign | html/LMX_semantics.en.md:2504 | A separate non-group RHS follows the assignment rules. | — | — |
| 110 | group-assign | html/LMX_semantics.en.md:2504 | An lmx value is grouped within the RHS; assignment reads its elements under its own contract. | — | — |
| 111 | group-assign | html/LMX_semantics.en.md:2506 | A bare name of a declared Structure on either side stands for its group, so `A := B` assigns the fields of `B` to the fields of `A` by position. | — | — |
| 112 | group-assign | html/LMX_semantics.en.md:2520 | Assignment to an Array or slice writes values into the destination storage. | `block_p_e112_alone` (../programs/book/p_e112_alone.lm2) | нет |
| 113 | group-assign | html/LMX_semantics.en.md:2520 | The destination keeps its descriptor, and shape and value admission are checked before the first store. | `block_p_e112_alone` (../programs/book/p_e112_alone.lm2) | нет |
| 114 | group-assign | html/LMX_semantics.en.md:2522 | A slice and an Array of a fixed length keep their size. | `block_p_e112_alone` (../programs/book/p_e112_alone.lm2) | нет |
| 115 | group-assign | html/LMX_semantics.en.md:2522 | Filling with a scalar and assigning a one-element Array are different operations. | `block_p_e112_alone` (../programs/book/p_e112_alone.lm2) | нет |
| 116 | group-assign | html/LMX_semantics.en.md:2524 | Exact assignment, `:=`, requires a source that fits the destination under the [axis requirements](#sized-array-requirements); nothing is repeated. | `block_p_e112_alone` (../programs/book/p_e112_alone.lm2) | нет |
| 117 | group-assign | html/LMX_semantics.en.md:2524 | Right-hand axes are matched to destination axes from the right; each extent must match or equal 1. | `block_p_e112_alone` (../programs/book/p_e112_alone.lm2) | нет |
| 118 | 13.6 | html/LMX_semantics.en.md:2403 | `sys.changeParent(@Struct, @Parent)` receives references to two named Structures and writes only Struct's parent header. | — | — |
| 119 | 13.6 | html/LMX_semantics.en.md:2403 | It changes neither parent's field storage and makes no copy. | — | — |
| 120 | 13.6 | html/LMX_semantics.en.md:2403 | `sys.changeParent(@Struct, 0)` removes the parent link. | — | — |
| 121 | 13.6 | html/LMX_semantics.en.md:2403 | A subsequent ordinary call of Struct takes its DATA from the resulting parent; existing frames do not change. | — | — |
| 122 | 13.6 | html/LMX_semantics.en.md:2403 | Every mode, native L2 included, refuses a parent that is Struct itself or one of its descendants. | — | — |
| 123 | 13.6 | html/LMX_semantics.en.md:2405 | The `moveField` method moves an existing Structure to a selected element of the destination parent. | — | — |
| 124 | 13.6 | html/LMX_semantics.en.md:2405 | It stores the Structure's address in that element, changes its `parent`, and empties its former slot. | — | — |
| 125 | 13.6 | html/LMX_semantics.en.md:2405 | The operation combines an element store, `sys.changeParent`, and an occurrence lookup in the former parent. | — | — |
| 126 | 13.6 | html/LMX_semantics.en.md:2407 | The body address identifies the Structure and retains its native descriptor. | — | — |
| 127 | 13.6 | html/LMX_semantics.en.md:2407 | Deep merge sets new parent links through its shared map. | — | — |
| 128 | 13.6 | html/LMX_semantics.en.md:2409 | Changing `parent` and moving a field affect different parts of that representation, so a move updates both consistently. | — | — |
| 129 | guide | html/LMX_semantics_guide.en.md:28 | The [`copy` and `merge` examples](#guide-composition) use this test to find out which data are still shared. | — | — |
| 130 | guide | html/LMX_semantics_guide.en.md:40 | The second keeps two variables in an int type group. | — | — |
| 131 | guide | html/LMX_semantics_guide.en.md:62 | Primitive and computed types have declaration operators; an ordinary user Structure does not acquire such an operator merely by existing. | — | — |
| 132 | guide | html/LMX_semantics_guide.en.md:76 | An explicitly written group `int: a := 1, b := 2` keeps its head on the path and stores a dense Array of values. | — | — |
| 133 | guide | html/LMX_semantics_guide.en.md:97 | An **Array descriptor** describes an instance and its storage. | — | — |
| 134 | guide | html/LMX_semantics_guide.en.md:108 | The parent, length and storage it reaches are Model's own: nothing is copied. | — | — |
| 135 | guide | html/LMX_semantics_guide.en.md:119 | Arbitrary flat data can be copied into untyped `[]` bytewise. | — | — |
| 136 | guide | html/LMX_semantics_guide.en.md:123 | This compatibility is directional: an arbitrary `[]@` does not by itself guarantee the layout of an lmx Structure. | — | — |
| 137 | guide | html/LMX_semantics_guide.en.md:139 | A nested Structure also has an actual [**parent**](LMX_semantics.en.md#parent-receiver) link describing its lexical placement. | — | — |
| 138 | guide | html/LMX_semantics_guide.en.md:139 | Other references may reach that Structure without changing its parent. | — | — |
| 139 | guide | html/LMX_semantics_guide.en.md:218 | Blank lines, paired delimiters and protected text retain their own structural rules. | — | — |
| 140 | guide | html/LMX_semantics_guide.en.md:240 | A blank line only closes the written blocks; it creates no field or group. | — | — |
| 141 | guide | html/LMX_semantics_guide.en.md:254 | The graph retains the Structure’s contents and boundaries; writing `2 + 3` does not by itself request execution. | — | — |
| 142 | guide | html/LMX_semantics_guide.en.md:261 | The graph stores `if`, `copy`, `merge`, `import`, modifiers and groups as ordinary Structures with all their written contents. | — | — |
| 143 | guide | html/LMX_semantics_guide.en.md:263 | The graph builder keeps them in the order in which they appear. | — | — |
| 144 | guide | html/LMX_semantics_guide.en.md:272 | A free literal `0x6` keeps its own spelling `0x6`. | — | — |
| 145 | guide | html/LMX_semantics_guide.en.md:276 | For `copy`, `merge` and `import` the source of the fields is explicit. | — | — |
| 146 | guide | html/LMX_semantics_guide.en.md:282 | Selecting an operand does not by itself require executing it. | — | — |
| 147 | guide | html/LMX_semantics_guide.en.md:307 | Operations shared with C retain their relative [precedence](LMX_semantics.en.md#precedence-table) and associativity. | — | — |
| 148 | guide | html/LMX_semantics_guide.en.md:319 | The depth form `.(depth)**` and Array form `[**]` retain the same grouping; `**=` keeps assignment priority. | — | — |
| 149 | guide | html/LMX_semantics_guide.en.md:344 | An `operatorPriority` field in DATA does not make a method an operator. | — | — |
| 150 | guide | html/LMX_semantics_guide.en.md:344 | User operations occupy the highest expression-precedence group; address, dereference, call and path attachment retain their structural rules. | — | — |
| 151 | guide | html/LMX_semantics_guide.en.md:346 | `operation :@` holds the address of an ordinary method and `template :lmx` points to the [operator template](LMX_grammar.en.md#custom-operator-example). | — | — |
| 152 | guide | html/LMX_semantics_guide.en.md:355 | Automatic type and `depth` arguments do not occupy sides. | — | — |
| 153 | guide | html/LMX_semantics_guide.en.md:374 | In an admitted registered form, an omitted side receives `nil` and remains unsupplied for `required`; an old value does not replace the missing side. | — | — |
| 154 | guide | html/LMX_semantics_guide.en.md:386 | See [how `T` is supplied](LMX_semantics.en.md#expression-structure-parent-guard) and [required arguments](LMX_semantics.en.md#required-receiver) when adapting the example. | — | — |
| 155 | guide | html/LMX_semantics_guide.en.md:399 | The following expressions retain the boundary of S: | — | — |
| 156 | guide | html/LMX_semantics_guide.en.md:423 | Its fields do not become adjacent arguments, and the source graph stays intact. | — | — |
| 157 | guide | html/LMX_semantics_guide.en.md:443 | Reading the argument descriptions does not by itself call make; here the call is needed to obtain the multiplication operand. | — | — |
| 158 | guide | html/LMX_semantics_guide.en.md:488 | Its actual parent supplies **DATA**: the declarations of its inputs and, when present, its result. | — | — |
| 159 | guide | html/LMX_semantics_guide.en.md:498 | The `return: int` in the parent describes the result; the `return: lhs + rhs` in sum produces it. | — | — |
| 160 | guide | html/LMX_semantics_guide.en.md:500 | ![sum uses lhs and rhs from its parent SumContext.](figures/LMX_semantics_guide-code.en.svg) | — | — |
| 161 | guide | html/LMX_semantics_guide.en.md:513 | If a pointer variable already holds the address, its value is sufficient. | — | — |
| 162 | guide | html/LMX_semantics_guide.en.md:520 | `args` supplies input values, while the input declarations still come from C's parent. | — | — |
| 163 | guide | html/LMX_semantics_guide.en.md:520 | For example, `NewContainer: ExistingCode` merely stores a reference to an existing body, ExistingCode, whose parent remains the original Structure. | — | — |
| 164 | guide | html/LMX_semantics_guide.en.md:520 | Changing a parent and constructing a new graph by deep copying are separate operations. | — | — |
| 165 | guide | html/LMX_semantics_guide.en.md:534 | A call through a pointer keeps the method’s original parent. | — | — |
| 166 | guide | html/LMX_semantics_guide.en.md:536 | If the parent structure publishes a single field `state :@ @closed` or `state :lmx @closed`, its explicit graph path is `\state`. | — | — |
| 167 | guide | html/LMX_semantics_guide.en.md:538 | Taking an address does not extend a lifetime. | — | — |
| 168 | guide | html/LMX_semantics_guide.en.md:544 | Same-named methods require an explicit occurrence, such as `S\(1)func()`; argument types do not choose among those declarations. | — | — |
| 169 | guide | html/LMX_semantics_guide.en.md:546 | An ordinary nested Structure remains a data description; it does not by itself add an argument position. | — | — |
| 170 | guide | html/LMX_semantics_guide.en.md:564 | Several separate occurrences must be distinguished from one group: | — | — |
| 171 | guide | html/LMX_semantics_guide.en.md:578 | Simplifying wrappers does not override TYPE, DATA or WHOLE roles: the whole description or value is read under the input's contract. | — | — |
| 172 | guide | html/LMX_semantics_guide.en.md:578 | A typed Array retains its type and number of axes; a one-element Array does not become a scalar. | — | — |
| 173 | guide | html/LMX_semantics_guide.en.md:578 | A required computation runs once for that argument supply, and adjacent expressions retain separate positions. | — | — |
| 174 | guide | html/LMX_semantics_guide.en.md:593 | An anonymous group used as a standalone CODE statement executes in place; it does not create a separate call merely by being a group. | — | — |
| 175 | guide | html/LMX_semantics_guide.en.md:598 | Once an argument breaks that order, all remaining arguments in the call must be named.** | — | — |
| 176 | guide | html/LMX_semantics_guide.en.md:629 | The `:=` operator does not open a short form. | — | — |
| 177 | guide | html/LMX_semantics_guide.en.md:631 | Failure retains the selected target and argument boundaries: it does not select another target or turn several arguments into one structural argument. | — | — |
| 178 | guide | html/LMX_semantics_guide.en.md:673 | A reader who knows classes will recognise the work with instances here: every call gets places of its own, as an instance gets fields of its own. | — | — |
| 179 | guide | html/LMX_semantics_guide.en.md:673 | The description is itself an object in the graph, a `prototype`, the object that others are made after: the written Structure `Shared` exists and keeps its `x :int 1`. | — | — |
| 180 | guide | html/LMX_semantics_guide.en.md:675 | Most often it holds what other languages would keep as static data, and LMX programs do this everywhere. | — | — |
| 181 | guide | html/LMX_semantics_guide.en.md:698 | Assignment to an established Array copies elements after shape checks. | — | — |
| 182 | guide | html/LMX_semantics_guide.en.md:700 | Working places belong to their execution context: two independent contexts do not share them merely because they reference the same source graph, and retaining a CODE reference does not prolong a comp | — | — |
| 183 | guide | html/LMX_semantics_guide.en.md:705 | It then obtains the value and keeps it in that activation's place. | — | — |
| 184 | guide | html/LMX_semantics_guide.en.md:705 | Reexecuting that same source declaration can perform the computation again; reading x alone does not. | — | — |
| 185 | guide | html/LMX_semantics_guide.en.md:707 | Obtaining the pointer itself does not call the referent. | — | — |
| 186 | guide | html/LMX_semantics_guide.en.md:711 | If import, copy or merge supplies the needed fields, the namespace obtains them from explicit sources. | — | — |
| 187 | guide | html/LMX_semantics_guide.en.md:713 | If the working value is a reference, its target may still be shared with the graph: retaining a reference does not create a deep copy. | — | — |
| 188 | guide | html/LMX_semantics_guide.en.md:763 | A **cache** keeps the result for subsequent checks, including results obtained by the compiler. | — | — |
| 189 | guide | html/LMX_semantics_guide.en.md:772 | The target is [selected before checking](LMX_semantics.en.md#named-actuals), so a failure when calling the second does not redirect the call to the first. | — | — |
| 190 | guide | html/LMX_semantics_guide.en.md:774 | [Array assignment](LMX_semantics.en.md#array-copy-reference-example) copies elements under the destination’s shape and storage rules. | — | — |
| 191 | guide | html/LMX_semantics_guide.en.md:781 | This creates a call-interface description; the executable body is defined separately: | — | — |
| 192 | guide | html/LMX_semantics_guide.en.md:802 | This name mapping does not rename sum itself or make lhs and rhs additional names for calls through sumPtr. | — | — |
| 193 | guide | html/LMX_semantics_guide.en.md:812 | CODE locals, external bindings and internal native parameters do not become signature inputs. | — | — |
| 194 | guide | html/LMX_semantics_guide.en.md:836 | Only PairData's immediate declarations are read; their initializers are not executed, and nested Structures do not recursively become additional inputs. | — | — |
| 195 | guide | html/LMX_semantics_guide.en.md:874 | `const` protects the declaration's established binding in the working frame; its written wrapper remains a separate physical graph node. | — | — |
| 196 | guide | html/LMX_semantics_guide.en.md:874 | `immutable` restricts changes to the selected object itself. | — | — |
| 197 | guide | html/LMX_semantics_guide.en.md:879 | An omitted source-graph initializer does not itself cancel binding to an initialized active lexical place: the [frame-value example](../docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3)  | — | — |
| 198 | guide | html/LMX_semantics_guide.en.md:898 | The declaration inside `if` creates a separate place initialized to `9`, and the next line changes it to `10`. | — | — |
| 199 | guide | html/LMX_semantics_guide.en.md:898 | After `end: if`, the outer `x` is visible again and still holds `5`. | — | — |
| 200 | guide | html/LMX_semantics_guide.en.md:915 | Filling an input keeps that place in the receiving frame. | — | — |
| 201 | guide | html/LMX_semantics_guide.en.md:924 | A caller variable of the same name does not replace an explicit argument or established source. | — | — |
| 202 | guide | html/LMX_semantics_guide.en.md:931 | A value from another frame, an initializer, a binding or an assignment does not count as supply. | — | — |
| 203 | guide | html/LMX_semantics_guide.en.md:933 | A local variable belonging to CODE is not an input: an initializer alone does not let it pass this check. | — | — |
| 204 | guide | html/LMX_semantics_guide.en.md:940 | An explicit or computed type does not change this distinction. | — | — |
| 205 | guide | html/LMX_semantics_guide.en.md:948 | The receiver `C` must enable lookup along the [call chain](LMX_semantics.en.md#binding-chain) with `context`. | — | — |
| 206 | guide | html/LMX_semantics_guide.en.md:950 | If `B` keeps a copy, `C` can address that copy. | — | — |
| 207 | guide | html/LMX_semantics_guide.en.md:956 | This lookup selects a place while retaining separate namespaces and physical parent links. | — | — |
| 208 | guide | html/LMX_semantics_guide.en.md:956 | A write follows type, const/immutable, initialization and lifetime requirements. | — | — |
| 209 | guide | html/LMX_semantics_guide.en.md:967 | Passing it does not execute the declaration or its initializer. | — | — |
| 210 | guide | html/LMX_semantics_guide.en.md:967 | Its internal name b does not select g's input b. | — | — |
| 211 | guide | html/LMX_semantics_guide.en.md:969 | The selected input must admit that Structure. | — | — |
| 212 | guide | html/LMX_semantics_guide.en.md:969 | A failure does not retry another input or substitute producer's result. | — | — |
| 213 | guide | html/LMX_semantics_guide.en.md:1011 | The source CODE is retained: no graph field is added, parent is unchanged, and the initializer remains the written call to numbers\next(). | — | — |
| 214 | guide | html/LMX_semantics_guide.en.md:1013 | The body's physical parent remains the written argument Structure: access to working variables does not move the body in the graph. | — | — |
| 215 | guide | html/LMX_semantics_guide.en.md:1049 | A supplied declaration and body retain the context needed to execute them. | — | — |
| 216 | guide | html/LMX_semantics_guide.en.md:1049 | This does not prolong a completed activation: references to its working places must remain valid under ordinary lifetime rules. | — | — |
| 217 | guide | html/LMX_semantics_guide.en.md:1049 | Each independent receiving execution has its own context, and nested declarations shadow outer ones in the usual way. | — | — |
| 218 | guide | html/LMX_semantics_guide.en.md:1069 | A separate place `y` holds the same number. | — | — |
| 219 | guide | html/LMX_semantics_guide.en.md:1101 | If `satisfies` rejects the address, assignment fails; it does not attempt to write a value through that address. | — | — |
| 220 | guide | html/LMX_semantics_guide.en.md:1101 | An Array right side through a pointer-to-Array instead copies elements into that existing target's storage under the Array assignment contract. | — | — |
| 221 | guide | html/LMX_semantics_guide.en.md:1125 | References to the same returned place retain their shared target. | — | — |
| 222 | guide | html/LMX_semantics_guide.en.md:1125 | The rule does not prolong the lifetime of arbitrary external memory. | — | — |
| 223 | guide | html/LMX_semantics_guide.en.md:1130 | The following are independent declarations; Model denotes an existing admissible value: | — | — |
| 224 | guide | html/LMX_semantics_guide.en.md:1143 | An anonymous form creates an Array value; a named form also gives it a variable name. | — | — |
| 225 | guide | html/LMX_semantics_guide.en.md:1143 | References to Model retain the same target. | — | — |
| 226 | guide | html/LMX_semantics_guide.en.md:1153 | These forms therefore retain the byte-storage rule for arbitrary flat data; they do not acquire the element requirement of `[]@` or `[]lmx`. | — | — |
| 227 | guide | html/LMX_semantics_guide.en.md:1165 | All variants retain element order but specify different type requirements. | — | — |
| 228 | guide | html/LMX_semantics_guide.en.md:1165 | In `[][]int`, both dimensions remain unspecified: even two explicit rows of three elements do not change the type to `[2][3]int`. | — | — |
| 229 | guide | html/LMX_semantics_guide.en.md:1167 | To retain shape [2, 3], write `[2][3]int`. | — | — |
| 230 | guide | html/LMX_semantics_guide.en.md:1169 | A coordinate operation must obtain the dimensions it needs, and fails at that access if they cannot be determined. | — | — |
| 231 | guide | html/LMX_semantics_guide.en.md:1171 | Contradictory rows, violated written extents and negative or noninteger extent results also fail; padding and truncation do not repair them. | — | — |
| 232 | guide | html/LMX_semantics_guide.en.md:1194 | Equal extents in the first two cases do not imply a shared descriptor address. | — | — |
| 233 | guide | html/LMX_semantics_guide.en.md:1198 | Each call must return a nonnegative integer. | — | — |
| 234 | guide | html/LMX_semantics_guide.en.md:1219 | A fixed length must match the source length. | — | — |
| 235 | guide | html/LMX_semantics_guide.en.md:1219 | The descriptor, `parent` and TypeRef stay the same. | — | — |
| 236 | guide | html/LMX_semantics_guide.en.md:1221 | The elements of `[]@` store raw addresses; an address alone does not guarantee that it points to a typed value record. | — | — |
| 237 | guide | html/LMX_semantics_guide.en.md:1221 | Checking length does not add a fixed extent to its type description. | — | — |
| 238 | guide | html/LMX_semantics_guide.en.md:1227 | Traversal must stop before the very first element it would visit. | — | — |
| 239 | guide | html/LMX_semantics_guide.en.md:1250 | The expression keeps omission distinct from zero. | — | — |
| 240 | guide | html/LMX_semantics_guide.en.md:1254 | Each source extent must match its destination extent or be one. | — | — |
| 241 | guide | html/LMX_semantics_guide.en.md:1265 | throws: copy(@(slice\throws)) copy(@`.:`\throws) | — | — |
| 242 | guide | html/LMX_semantics_guide.en.md:1275 | The first write replaces the one at position `1` with zero. | — | — |
| 243 | guide | html/LMX_semantics_guide.en.md:1288 | throws: copy(@`.:`\throws) copy(@(slice\throws)) copy(@`:=`\throws) | — | — |
| 244 | guide | html/LMX_semantics_guide.en.md:1305 | The header of an Array or lmx Structure contains **parent**, its parent; **length**, its element count; and **storage**, the address of its element storage. | — | — |
| 245 | guide | html/LMX_semantics_guide.en.md:1320 | For an Array or Structure S, `sys.descriptor(S)` returns a Structure containing the addresses of parent, length and storage, in that order. | — | — |
| 246 | guide | html/LMX_semantics_guide.en.md:1322 | Writing the length directly allocates no memory: it must preserve type, fixed-size or dynamic-capacity constraints. | — | — |
| 247 | guide | html/LMX_semantics_guide.en.md:1347 | Each execution of a computed form creates a description in the current frame’s local type descriptor. | — | — |
| 248 | guide | html/LMX_semantics_guide.en.md:1351 | Given `point` declared as `Point` and `T :lmx type(point)`, compare three independent declarations for a compatible `ColoredPoint`. | — | — |
| 249 | guide | html/LMX_semantics_guide.en.md:1373 | `savedType` points to the Array’s canonical type description; `typeInfo` and `currentTypeInfo` give that same immutable description. | — | — |
| 250 | guide | html/LMX_semantics_guide.en.md:1377 | Each frame evaluation creates a local result description. | — | — |
| 251 | guide | html/LMX_semantics_guide.en.md:1379 | A type description is also available without an Array instance. | — | — |
| 252 | guide | html/LMX_semantics_guide.en.md:1379 | Reading this description neither creates the Array nor runs its initializer. | — | — |
| 253 | guide | html/LMX_semantics_guide.en.md:1395 | An independent `T2 :lmx` remains possible; no unspecified `any` type is needed. | — | — |
| 254 | guide | html/LMX_semantics_guide.en.md:1426 | That result does not stand in for a path pointer. | — | — |
| 255 | guide | html/LMX_semantics_guide.en.md:1436 | In `sys.indexof(field parent)`, field is the reference to find, and parent is the container to search. | — | — |
| 256 | guide | html/LMX_semantics_guide.en.md:1436 | The form `sys.indexof(field index parent)` additionally specifies which occurrence to select, counting from zero. | — | — |
| 257 | guide | html/LMX_semantics_guide.en.md:1438 | Lookup compares the references themselves among the immediate elements of a Structure or pointer Array; names, values and nested fields do not participate in that comparison. | — | — |
| 258 | guide | html/LMX_semantics_guide.en.md:1471 | Use `sys.changeParent(@Struct, @Parent)` to change the parent alone. | — | — |
| 259 | guide | html/LMX_semantics_guide.en.md:1471 | To move the field and update its parent together, use `moveField`. | — | — |
| 260 | guide | html/LMX_semantics_guide.en.md:1490 | Inner's actual parent is the const record, which has no result description. | — | — |
| 261 | guide | html/LMX_semantics_guide.en.md:1490 | Bare-name visibility does not make D its parent. | — | — |
| 262 | guide | html/LMX_semantics_guide.en.md:1502 | The difference is the actual parent and its result description. | — | — |
| 263 | guide | html/LMX_semantics_guide.en.md:1504 | For the const version, with D resolving to the original Structure: | — | — |
| 264 | guide | html/LMX_semantics_guide.en.md:1513 | A two-argument call preserves the actual parent. | — | — |
| 265 | guide | html/LMX_semantics_guide.en.md:1515 | An explicit path such as `D\const\Inner`, however, follows physical graph fields, so working-frame modifiers do not apply to those steps. | — | — |
| 266 | guide | html/LMX_semantics_guide.en.md:1515 | The selected value's own immutable protection remains in force. | — | — |
| 267 | guide | html/LMX_semantics_guide.en.md:1521 | When [copying a Structure](operators/graph.en.md#base-graph-composition), distinguish a cell from the value at the address it holds. | — | — |
| 268 | guide | html/LMX_semantics_guide.en.md:1521 | The [`copy`](LMX_semantics.en.md#explicit-copy) operation copies the cells and keeps their targets shared. | — | — |
| 269 | guide | html/LMX_semantics_guide.en.md:1521 | The [`merge`](LMX_semantics.en.md#merge-two-forms) operation copies the graph in use. | — | — |
| 270 | guide | html/LMX_semantics_guide.en.md:1528 | `copy` receives one whole source, conventionally through `@Source`. | — | — |
| 271 | guide | html/LMX_semantics_guide.en.md:1528 | Create a new group, destination, whose slots retain the addresses of Source’s fields: | — | — |
| 272 | guide | html/LMX_semantics_guide.en.md:1542 | ![Immediately after copy, Source and destination hold the same addresses in separate slots.](figures/LMX_semantics_guide-shared.en.svg) | — | — |
| 273 | guide | html/LMX_semantics_guide.en.md:1544 | Writing `destinationSlots[0] := sourceSlots[1]` replaces the address in destination slot 0. | — | — |
| 274 | guide | html/LMX_semantics_guide.en.md:1544 | Code compiled before this store keeps going to that slot until an [explicit compilation](LMX_semantics.en.md#explicit-compilation) at `endturn`: there `destination\x := 9` changes the record `Source\y | — | — |
| 275 | guide | html/LMX_semantics_guide.en.md:1546 | In the example, `destination :@ (copy(@Source))` obtains a new group of slots with shared target values. | — | — |
| 276 | guide | html/LMX_semantics_guide.en.md:1546 | Storing `Destination: copy(@Source)` as data would retain copy as a written Structure: reading the graph directly does not compute its result. | — | — |
| 277 | guide | html/LMX_semantics_guide.en.md:1548 | The example uses two kinds of write: `destination\x := 9` preserves the selected place’s type, while writing a destinationSlots cell replaces an address. | — | — |
| 278 | guide | html/LMX_semantics_guide.en.md:1551 | A raw `[]@` does not automatically become lmx. | — | — |
| 279 | guide | html/LMX_semantics_guide.en.md:1551 | `copy` requires one source, merge at least two and import at least one; grouping does not change those counts. | — | — |
| 280 | guide | html/LMX_semantics_guide.en.md:1554 | Same-name declarations retain distinct occurrences and require explicit selection in a reference. | — | — |
| 281 | guide | html/LMX_semantics_guide.en.md:1556 | The task of `merge` is to replace a compatible model field. | — | — |
| 282 | guide | html/LMX_semantics_guide.en.md:1559 | A copied method pointer still calls the original target with its actual DATA owner. | — | — |
| 283 | guide | html/LMX_semantics_guide.en.md:1559 | Putting it in another container does not reparent it or capture its activation. | — | — |
| 284 | guide | html/LMX_semantics_guide.en.md:1559 | An explicit `sys.changeParent` changes the one existing target observed through all its aliases. | — | — |
| 285 | guide | html/LMX_semantics_guide.en.md:1564 | `merge` creates an independent copy of the used graph, including the required lexical owners. | — | — |
| 286 | guide | html/LMX_semantics_guide.en.md:1564 | Shared references and cycles are preserved: two references to one source node lead to one copy of it. | — | — |
| 287 | guide | html/LMX_semantics_guide.en.md:1576 | return: (merge(@Product (payload :int 10))) | — | — |
| 288 | guide | html/LMX_semantics_guide.en.md:1578 | return: (merge(@Product (payload :int 20))) | — | — |
| 289 | guide | html/LMX_semantics_guide.en.md:1590 | A shallow copy would retain the shared source records. | — | — |
| 290 | guide | html/LMX_semantics_guide.en.md:1592 | In each result, the copied read uses its own copied DATA owner, whose payload is 10 or 20. | — | — |
| 291 | guide | html/LMX_semantics_guide.en.md:1592 | The outer result group only holds references in its own cells. | — | — |
| 292 | guide | html/LMX_semantics_guide.en.md:1592 | It neither repeats the deep copy nor becomes those methods' parent. | — | — |
| 293 | guide | html/LMX_semantics_guide.en.md:1594 | Why copy something that nobody can change? | — | — |
| 294 | guide | html/LMX_semantics_guide.en.md:1594 | An `independent: immutable` branch has no external parent and cannot change. | — | — |
| 295 | guide | html/LMX_semantics_guide.en.md:1596 | Mutable methods and the parents they need are copied. | — | — |
| 296 | guide | html/LMX_semantics_guide.en.md:1596 | Both `copy` and `merge` operate on the graph. | — | — |
| 297 | guide | html/LMX_semantics_guide.en.md:1596 | They do not capture a call frame, extend the lifetime of its addresses or trigger compilation. | — | — |
| 298 | guide | html/LMX_semantics_guide.en.md:1598 | `@pointerVariable` addresses that variable's cell; it does not read the target already stored there. | — | — |
| 299 | guide | html/LMX_semantics_guide.en.md:1604 | Each method uses its parent's DATA and follows its execution mode's checking and failure-handling rules. | — | — |
| 300 | guide | html/LMX_semantics_guide.en.md:1606 | Dense primitive Arrays retain their own physical element layout. | — | — |
| 301 | guide | html/LMX_semantics_guide.en.md:1608 | [**Maybe**](operators/maybe.en.md) holds either a present value or absence. | — | — |
| 302 | guide | html/LMX_semantics_guide.en.md:1608 | [**Result**](operators/result.en.md) holds a successful value or failure data. | — | — |
| 303 | guide | html/LMX_semantics_guide.en.md:1608 | An Array instead holds a sequence of elements. | — | — |
| 304 | guide | html/LMX_semantics_guide.en.md:1608 | Sharing a structural representation does not change each type's meaning. | — | — |
| 305 | guide | html/LMX_semantics_guide.en.md:1621 | For example, a pointer to an int-returning method still calls a method with an int result; the pointer's own type does not replace the result type. | — | — |
| 306 | guide | html/LMX_semantics_guide.en.md:1623 | A **Bounce** describes one deferred computation step: `done(value)` holds a completed result, and `more(thunk)` holds the next method, which takes no arguments. | — | — |
| 307 | guide | html/LMX_semantics_guide.en.md:1634 | A leading `\` selects lexical scope and does not dereference. | — | — |
| 308 | guide | html/LMX_semantics_guide.en.md:1636 | The form `throws: copy(@(Steps\throws))` copies a list of possible failures. | — | — |
| 309 | guide | html/LMX_semantics_guide.en.md:1638 | A method that preserves the contract of a single target keeps its failure names. | — | — |
| 310 | guide | html/LMX_semantics_guide.en.md:1655 | `index` finds the first position whose value Positive\run accepts: on success, Maybe holds the index; with no match, it represents absence. | — | — |
| 311 | guide | html/LMX_semantics_guide.en.md:1657 | For example, `pending :[]` creates a dynamic untyped Array descriptor with element size `sizeof(unsigned char)`, while `[]int: []` is an empty Array of int elements. | — | — |
| 312 | guide | html/LMX_semantics_guide.en.md:1681 | Receiving a letter does not create another actor. | — | — |
| 313 | guide | html/LMX_semantics_guide.en.md:1696 | To pass values to a running root, a supervising parent sends it an ordinary Message. | — | — |
| 314 | guide | html/LMX_semantics_guide.en.md:1696 | This supervision relationship is separate from a Structure's lexical parent. | — | — |
| 315 | guide | html/LMX_semantics_guide.en.md:1698 | Running root code or a handler can call `Example\run()`; that method's DATA remains its actual parent, Example. | — | — |
| 316 | guide | html/LMX_semantics_guide.en.md:1700 | If child already holds a reference to an immediate child of the root, `parent(child)` returns a reference to the root. | — | — |
| 317 | guide | html/LMX_semantics_guide.en.md:1700 | The designation R0 does not introduce a universal source name for the root; lexical paths and no-argument DATA queries do not provide that reference. | — | — |
| 318 | guide | html/LMX_semantics_guide.en.md:1709 | In the version with Inner below const, the result-consuming call fails before reaching these lines. | — | — |
| 319 | guide | html/LMX_semantics_guide.en.md:1709 | Sending a result does not alter the earlier call's DATA or result requirement. | — | — |
| 320 | guide | html/LMX_semantics_guide.en.md:1714 | Sending a Message to another actor does not transfer the sender's table: the recipient's checks use its own table. | — | — |
| 321 | guide | html/LMX_semantics_guide.en.md:1716 | Input and result conversions have independent directions. | — | — |
| 322 | guide | html/LMX_semantics_guide.en.md:1716 | The first entry does not establish the second. | — | — |
| 323 | guide | html/LMX_semantics_guide.en.md:1721 | The original Message keeps the link between them. | — | — |
| 324 | guide | html/LMX_semantics_guide.en.md:1723 | All `answer` entries must be ready before `ask` goes out. | — | — |
| 325 | guide | html/LMX_semantics_guide.en.md:1740 | The [program graph](LMX_semantics.en.md#program-representation) holds the written structures. | — | — |
| 326 | guide | html/LMX_semantics_guide.en.md:1744 | Guaranteeing [selection of a new machine implementation](#native-merge) requires explicit compilation followed by a turn boundary. | — | — |
| 327 | guide | html/LMX_semantics_guide.en.md:1750 | Entry to a method requires no copy of its body or environment. | — | — |
| 328 | guide | html/LMX_semantics_guide.en.md:1754 | Suspension through yield retains that binding; resumption does not select a same-named place in another caller. | — | — |
| 329 | guide | html/LMX_semantics_guide.en.md:1777 | The first failing `test` ends it; remaining tests do not run. | — | — |
| 330 | guide | html/LMX_semantics_guide.en.md:1789 | This phase skips the application entry of `S` and does not recursively run every `test` in nested DATA. | — | — |
| 331 | guide | html/LMX_semantics_guide.en.md:1791 | A test that needs isolation must explicitly request [its own copy](#factory-result). | — | — |
| 332 | guide | html/LMX_semantics_guide.en.md:1796 | Declaring a signature describes an interface but does not create an executable implementation. | — | — |
| 333 | guide | html/LMX_semantics_guide.en.md:1800 | [`copy` and `merge`](#guide-composition) can retain references to reusable machine code. | — | — |
| 334 | guide | html/LMX_semantics_guide.en.md:1802 | Recompiling B alone does not guarantee a change to the direct call already emitted in A. | — | — |
| 335 | guide | html/LMX_semantics_guide.en.md:1804 | Execution does not return to the call site. | — | — |
| 336 | guide | html/LMX_semantics_guide.en.md:1804 | The operation itself does not finish the Message or Thread, compile code or publish local variables. | — | — |
| 337 | guide | html/LMX_semantics_guide.en.md:1812 | The catalogue does not turn names into globally unique addresses. | — | — |
| 338 | guide | html/LMX_semantics_guide.en.md:1829 | Their spellings do not split into independent signs. | — | — |
| 339 | DECISIONS | docs/DECISIONS.md:789 | <a id="structure-type-makes-new-instances"></a> | — | — |
| 340 | DECISIONS | docs/DECISIONS.md:790 | ### Элементы массива `[2]Model` — новые экземпляры, и экземпляр делает только `merge` | — | — |
| 341 | DECISIONS | docs/DECISIONS.md:792 | Автор, 29 декабря 2026 года, об `xs :[2]Model` (передано через fable_pc): | — | — |
| 342 | DECISIONS | docs/DECISIONS.md:794 | > В документации новый экземпляр создаёт только merge. Меняйте семантику на создание новых экземпляров, только делайте это без таких жестоких багов!!!!! Скажи всем это и правьте | — | — |
| 343 | DECISIONS | docs/DECISIONS.md:796 | Элемент массива с типом-структурой, которому ничего не передано, — новый экземпляр: каждый элемент `xs :[2]Model` и элемент, добавленный `sys.resize`. Одиночного объявления `m :Model` в языке нет: стр | — | — |
