# Формы без программы: таблицы и блоки книги (часть 2)

Составил mac-finder, 23 декабря 2026, по поручению opus. Только список; файлов ядра не меняю.

## Как проверено

- Формы взяты из двух английских книг: строки таблиц, у которых первая ячейка в обратных кавычках (244 строки), и строки блоков ```` ```lmx ```` (124 блока), у которых нет строки в `dev/k3-work/examples/TABLE.md`.
- Программа «использует форму» — если в `lmx-dev/kernel-3/tests/*.lm*` есть текст, совпадающий с формой по шаблону: имена заменены на `\w+`, пробелы гибкие, знаки буквальные. Это совпадение текста, не разбор программы; ложные «есть» и ложные «none» возможны.
- Блок «в TABLE» — блок, у которого есть строка в `dev/k3-work/examples/TABLE.md` (87 номеров в таблице; 37 блоков без строки).
- Якорь — slug заголовка без номера раздела (как в книге); точная проверка якорей не сделана.

## Глава 1. Строки таблиц книги (244)

| форма | раздел (якорь) | книга:строка | блок | в TABLE | программа в tests |
|---|---|---|---|---|---|
| `f()` | anonymous-groups-and-empty-bodies | grammar:356 | 18 | нет | absent_places.lm2 |
| `f(())` | anonymous-groups-and-empty-bodies | grammar:357 | 18 | нет | parser_set.lm2 |
| `f(a b)` | anonymous-groups-and-empty-bodies | grammar:358 | 18 | нет | address_other_layout_refused.lm2 |
| `f((a b))` | anonymous-groups-and-empty-bodies | grammar:359 | 18 | нет | parser_set.lm2 |
| `f(a (1 2 3) b)` | anonymous-groups-and-empty-bodies | grammar:360 | 18 | нет | none |
| `f(a - b)` | fields-segments-and-missing-positions | grammar:416 | 22 | нет | control/control_calls_control.lm2 |
| `f(a + 1, b)` | fields-segments-and-missing-positions | grammar:418 | 22 | нет | l1_emit_expr.lm2 |
| `f(a b - c, d)` | fields-segments-and-missing-positions | grammar:419 | 22 | нет | parser_random.lm2 |
| `f(a b, c)` | fields-segments-and-missing-positions | grammar:420 | 22 | нет | fold_random.lm2 |
| `A [*] B` | compact-square-operations | grammar:1044 | 57 | нет | builder_pair.lm2 |
| `A [*: -> 1 0] B` | compact-square-operations | grammar:1045 | 57 | нет | none |
| `A [*: ()] B` | compact-square-operations | grammar:1046 | 57 | нет | none |
| `A [*: 1:0] B` | compact-square-operations | grammar:1047 | 57 | нет | none |
| `A [+: 1:0; reduce := min] B` | compact-square-operations | grammar:1048 | 57 | нет | none |
| `A [/: 0=0] B` | compact-square-operations | grammar:1049 | 57 | нет | none |
| `[+: 1:]A` | compact-square-operations | grammar:1050 | 57 | нет | none |
| `A [*(1:0)] B` | compact-square-operations | grammar:1051 | 57 | нет | none |
| `values[-1:1:0]` | compact-square-operations | grammar:1052 | 57 | нет | parser_set.lm2 |
| `i :int 5` | colons-and-declarations | grammar:1126 | 58 | да | absent_places.lm2 |
| `a :T b` | colons-and-declarations | grammar:1127 | 58 | да | absent_places.lm2 |
| `int: a := 1, b := 2` | colons-and-declarations | grammar:1128 | 58 | да | array_commit.lm2 |
| `T: a := 1, b := 2` | colons-and-declarations | grammar:1129 | 58 | да | array_commit.lm2 |
| `Model: fields` | colons-and-declarations | grammar:1130 | 58 | да | absent_places.lm2 |
| `case: int: fields` | colons-and-declarations | grammar:1131 | 58 | да | absent_places.lm2 |
| `x := value` | colons-and-declarations | grammar:1132 | 58 | да | absent_places.lm2 |
| `f()` | empty-and-absent-values | semantics:113 | таблица | — | absent_places.lm2 |
| `f(())` | empty-and-absent-values | semantics:114 | таблица | — | parser_set.lm2 |
| `f(a b)` | empty-and-absent-values | semantics:115 | таблица | — | address_other_layout_refused.lm2 |
| `f((a b))` | empty-and-absent-values | semantics:116 | таблица | — | parser_set.lm2 |
| `x :int (2 + 2)` | finished-primitive-values-throughout-the-tree | semantics:185 | 64 | да | computed_default.lm2 |
| `x := 2 + 2` | finished-primitive-values-throughout-the-tree | semantics:186 | 64 | да | array_commit.lm2 |
| `send(2 + 2)` | finished-primitive-values-throughout-the-tree | semantics:187 | 64 | да | choose_type.lm2 |
| `return: x + (2 + 2)` | finished-primitive-values-throughout-the-tree | semantics:188 | 64 | да | none |
| `y :[2 + 2]int` | finished-primitive-values-throughout-the-tree | semantics:189 | 64 | да | none |
| `x :int 5` | form-boundaries-and-arguments | semantics:311 | 64 | да | absent_places.lm2 |
| `x := calculate()` | form-boundaries-and-arguments | semantics:312 | 64 | да | mail.lm2 |
| `Signature :: description` | form-boundaries-and-arguments | semantics:313 | 64 | да | parser_random.lm2 |
| `A()` | structures-and-variables | semantics:469 | 72 | да | absent_places.lm2 |
| `A: ()` | structures-and-variables | semantics:470 | 72 | да | parser_random.lm2 |
| `A(x :int 1)` | structures-and-variables | semantics:471 | 72 | да | none |
| `A: (x :int 1)` | structures-and-variables | semantics:472 | 72 | да | none |
| `A: int: x := 1, y := 2` | structures-and-variables | semantics:473 | 72 | да | losses.lm2 |
| `-2 ** 2` | powers-two-sided-rule | semantics:547 | 73 | да | none |
| `(-2) ** 2` | powers-two-sided-rule | semantics:548 | 73 | да | none |
| `2 ** -2` | powers-two-sided-rule | semantics:549 | 73 | да | none |
| `2 ** 3 ** 2` | powers-two-sided-rule | semantics:550 | 73 | да | none |
| `2 * 3 ** 2` | powers-two-sided-rule | semantics:551 | 73 | да | none |
| `2 ** 3 * 4` | powers-two-sided-rule | semantics:552 | 73 | да | none |
| `1 + (v := 2) + 3` | obtain-each-needed-value-once | semantics:562 | 73 | да | none |
| `v := 2 - 3` | obtain-each-needed-value-once | semantics:563 | 73 | да | catalogue_rows.lm2 |
| `A [*] B` | axis-lists-in-square-operations | semantics:724 | 76 | да | builder_pair.lm2 |
| `A [*: -> 1 0] B` | axis-lists-in-square-operations | semantics:725 | 76 | да | none |
| `A [*: ()] B` | axis-lists-in-square-operations | semantics:726 | 76 | да | none |
| `A [*: 1:0] B` | axis-lists-in-square-operations | semantics:727 | 76 | да | none |
| `A [/] B` | axis-lists-in-square-operations | semantics:728 | 76 | да | none |
| `A [/: 0=0] B` | axis-lists-in-square-operations | semantics:729 | 76 | да | none |
| `A [*] B` | matrix-operations | semantics:744 | 76 | да | builder_pair.lm2 |
| `A [\] B` | matrix-operations | semantics:745 | 76 | да | none |
| `A [/] B` | matrix-operations | semantics:746 | 76 | да | none |
| `A [**] p` | matrix-operations | semantics:747 | 76 | да | none |
| `inv` | matrix-operations | semantics:758 | 76 | да | absent_places.lm2 |
| `leastSquares` | matrix-operations | semantics:765 | 76 | да | absent_places.lm2 |
| `kron` | matrix-operations | semantics:766 | 76 | да | absent_places.lm2 |
| `a [*] b` | matrix-operations | semantics:791 | 77 | да | builder_pair.lm2 |
| `a .(1)[*] b` | matrix-operations | semantics:792 | 77 | да | none |
| `a * b` | matrix-operations | semantics:793 | 77 | да | absent_places.lm2 |
| `Model\(1)int\x` | stored-fields-and-the-data-of-a-call | semantics:887 | 79 | да | occurrences.lm2 |
| `Model\read(5,8)` | stored-fields-and-the-data-of-a-call | semantics:888 | 79 | да | none |
| `Model\read((0)x := 5, (1)x := 8)` | stored-fields-and-the-data-of-a-call | semantics:889 | 79 | да | none |
| `call(@C)` | call-forms | semantics:899 | 79 | да | conditional.lm2 |
| `call(@A @C)` | call-forms | semantics:900 | 79 | да | none |
| `C()` | call-forms | semantics:901 | 79 | да | absent_places.lm2 |
| `C(args)` | call-forms | semantics:902 | 79 | да | address_other_layout_refused.lm2 |
| `Inner()` | declarations-under-modifiers-and-explicit-paths | semantics:949 | 81 | да | absent_places.lm2 |
| `D\Inner()` | declarations-under-modifiers-and-explicit-paths | semantics:950 | 81 | да | absent_places.lm2 |
| `D\const\Inner()` | declarations-under-modifiers-and-explicit-paths | semantics:951 | 81 | да | address_other_layout_refused.lm2 |
| `int -> int` | describing-the-same-signature-in-two-forms | semantics:1108 | 88 | да | executor.lm2 |
| `int -> (int int)` | describing-the-same-signature-in-two-forms | semantics:1109 | 88 | да | signature_aliases.lm2 |
| `int -> (int -> int)` | describing-the-same-signature-in-two-forms | semantics:1110 | 88 | да | signature_aliases.lm2 |
| `int -> int int` | describing-the-same-signature-in-two-forms | semantics:1111 | 88 | да | executor.lm2 |
| `int -> ()` | describing-the-same-signature-in-two-forms | semantics:1112 | 88 | да | none |
| `int -> ((int int))` | describing-the-same-signature-in-two-forms | semantics:1113 | 88 | да | none |
| `f()` | grouping-actual-arguments | semantics:1142 | 88 | да | absent_places.lm2 |
| `f(())` | grouping-actual-arguments | semantics:1143 | 88 | да | parser_set.lm2 |
| `f(a b)` | grouping-actual-arguments | semantics:1144 | 88 | да | address_other_layout_refused.lm2 |
| `f((1), (2))` | grouping-actual-arguments | semantics:1145 | 88 | да | none |
| `f((a b))` | grouping-actual-arguments | semantics:1146 | 88 | да | parser_set.lm2 |
| `f(@S)` | grouping-actual-arguments | semantics:1147 | 88 | да | conditional.lm2 |
| `f(arg := @S)` | grouping-actual-arguments | semantics:1149 | 88 | да | absent_places.lm2 |
| `item :int producer()` | passing-a-declaration-for-later-execution | semantics:1182 | 88 | да | mail.lm2 |
| `step := item :int producer()` | passing-a-declaration-for-later-execution | semantics:1183 | 88 | да | none |
| `step := @S` | passing-a-declaration-for-later-execution | semantics:1184 | 88 | да | absent_places.lm2 |
| `candidate` | satisfiescandidate-requirement-consumer | semantics:1379 | 93 | да | absent_places.lm2 |
| `requirement` | satisfiescandidate-requirement-consumer | semantics:1380 | 93 | да | absent_places.lm2 |
| `Consumer` | satisfiescandidate-requirement-consumer | semantics:1381 | 93 | да | absent_places.lm2 |
| `Scrambled\x` | satisfiescandidate-requirement-consumer | semantics:1402 | 94 | да | absent_places.lm2 |
| `Scrambled\y` | satisfiescandidate-requirement-consumer | semantics:1403 | 94 | да | absent_places.lm2 |
| `Scrambled\extra` | satisfiescandidate-requirement-consumer | semantics:1404 | 94 | да | absent_places.lm2 |
| `const` | const-immutable-independent | semantics:1548 | 95 | да | absent_places.lm2 |
| `immutable` | const-immutable-independent | semantics:1549 | 95 | да | absent_places.lm2 |
| `independent` | const-immutable-independent | semantics:1550 | 95 | да | absent_places.lm2 |
| `if` | branches-and-loops | semantics:1610 | 95 | да | absent_places.lm2 |
| `else` | branches-and-loops | semantics:1611 | 95 | да | absent_places.lm2 |
| `match` | branches-and-loops | semantics:1612 | 95 | да | absent_places.lm2 |
| `while` | branches-and-loops | semantics:1613 | 95 | да | absent_places.lm2 |
| `for` | branches-and-loops | semantics:1615 | 95 | да | absent_places.lm2 |
| `each` | branches-and-loops | semantics:1616 | 95 | да | absent_places.lm2 |
| `@Struct` | a-link-and-a-pointer-of-type-lmx | semantics:1815 | 98 | да | absent_places.lm2 |
| `arr :[]int` | constructing-an-array | semantics:1916 | 100 | да | array_assign.lm2 |
| `arr :[3]int` | constructing-an-array | semantics:1917 | 100 | да | array_assign.lm2 |
| `[]T: [values]` | constructing-an-array | semantics:1918 | 100 | да | none |
| `arr :[]T [values]` | constructing-an-array | semantics:1919 | 100 | да | builder_pair.lm2 |
| `p :@[]int` | constructing-an-array | semantics:1920 | 100 | да | array_assign.lm2 |
| `[N]T` | axis-requirements | semantics:1955 | 101 | да | array_assign.lm2 |
| `v :T @ColoredPoint` | inspecting-a-type | semantics:2060 | 102 | да | builder_pair.lm2 |
| `p :@Point @ColoredPoint` | inspecting-a-type | semantics:2061 | 102 | да | array_commit.lm2 |
| `p :@T @ColoredPoint` | inspecting-a-type | semantics:2062 | 102 | да | array_commit.lm2 |
| `parent(S)` | instance-queries | semantics:2204 | 109 | да | address_other_layout_refused.lm2 |
| `length(S)` | instance-queries | semantics:2205 | 109 | да | address_other_layout_refused.lm2 |
| `sys.storage(S)` | instance-queries | semantics:2206 | 109 | да | implicit_declaration.lm2 |
| `sys.native(S)` | instance-queries | semantics:2207 | 109 | да | implicit_declaration.lm2 |
| `sys.capacity(S)` | instance-queries | semantics:2208 | 109 | да | implicit_declaration.lm2 |
| `x` | reading-a-written-identifier | semantics:2258 | 109 | да | absent_places.lm2 |
| `++x` | updates-and-group-assignment | semantics:2308 | 109 | да | control/int_control.lm2 |
| `x++` | updates-and-group-assignment | semantics:2309 | 109 | да | absent_step.lm2 |
| `--x` | updates-and-group-assignment | semantics:2310 | 109 | да | control/int_control.lm2 |
| `x--` | updates-and-group-assignment | semantics:2311 | 109 | да | control/int_control.lm2 |
| `import` | composing-structures-copy-and-merge | semantics:2360 | 111 | да | absent_places.lm2 |
| `copy` | composing-structures-copy-and-merge | semantics:2361 | 111 | да | absent_places.lm2 |
| `merge` | composing-structures-copy-and-merge | semantics:2362 | 111 | да | absent_places.lm2 |
| `types` | method-catalog-by-purpose | semantics:2506 | 114 | да | absent_places.lm2 |
| `names` | method-catalog-by-purpose | semantics:2507 | 114 | да | absent_places.lm2 |
| `signature` | method-catalog-by-purpose | semantics:2508 | 114 | да | absent_places.lm2 |
| `->` | method-catalog-by-purpose | semantics:2509 | 114 | да | executor.lm2 |
| `record` | method-catalog-by-purpose | semantics:2510 | 114 | да | absent_places.lm2 |
| `apply` | method-catalog-by-purpose | semantics:2511 | 114 | да | absent_places.lm2 |
| `curry` | method-catalog-by-purpose | semantics:2512 | 114 | да | absent_places.lm2 |
| `partial` | method-catalog-by-purpose | semantics:2513 | 114 | да | absent_places.lm2 |
| `uncurry` | method-catalog-by-purpose | semantics:2514 | 114 | да | absent_places.lm2 |
| `flip` | method-catalog-by-purpose | semantics:2515 | 114 | да | absent_places.lm2 |
| `permute` | method-catalog-by-purpose | semantics:2516 | 114 | да | absent_places.lm2 |
| `compose` | method-catalog-by-purpose | semantics:2517 | 114 | да | absent_places.lm2 |
| `pipe` | method-catalog-by-purpose | semantics:2518 | 114 | да | absent_places.lm2 |
| `identity(T arg)` | method-catalog-by-purpose | semantics:2519 | 114 | да | address_other_layout_refused.lm2 |
| `fix` | method-catalog-by-purpose | semantics:2520 | 114 | да | absent_places.lm2 |
| `adapter` | method-catalog-by-purpose | semantics:2521 | 114 | да | absent_places.lm2 |
| `overload` | method-catalog-by-purpose | semantics:2522 | 114 | да | absent_places.lm2 |
| `predicate` | method-catalog-by-purpose | semantics:2523 | 114 | да | absent_places.lm2 |
| `lazy` | method-catalog-by-purpose | semantics:2529 | 114 | да | absent_places.lm2 |
| `force` | method-catalog-by-purpose | semantics:2530 | 114 | да | absent_places.lm2 |
| `once` | method-catalog-by-purpose | semantics:2531 | 114 | да | absent_places.lm2 |
| `memoize` | method-catalog-by-purpose | semantics:2532 | 114 | да | absent_places.lm2 |
| `repeat` | method-catalog-by-purpose | semantics:2533 | 114 | да | absent_places.lm2 |
| `runUntil` | method-catalog-by-purpose | semantics:2534 | 114 | да | absent_places.lm2 |
| `retryCall` | method-catalog-by-purpose | semantics:2535 | 114 | да | absent_places.lm2 |
| `bracket` | method-catalog-by-purpose | semantics:2536 | 114 | да | absent_places.lm2 |
| `recover` | method-catalog-by-purpose | semantics:2537 | 114 | да | absent_places.lm2 |
| `guard` | method-catalog-by-purpose | semantics:2538 | 114 | да | absent_places.lm2 |
| `contract` | method-catalog-by-purpose | semantics:2539 | 114 | да | absent_places.lm2 |
| `trace` | method-catalog-by-purpose | semantics:2540 | 114 | да | absent_places.lm2 |
| `retryPost` | method-catalog-by-purpose | semantics:2541 | 114 | да | absent_places.lm2 |
| `map` | method-catalog-by-purpose | semantics:2547 | 114 | да | absent_places.lm2 |
| `filter` | method-catalog-by-purpose | semantics:2549 | 114 | да | absent_places.lm2 |
| `foldl` | method-catalog-by-purpose | semantics:2550 | 114 | да | absent_places.lm2 |
| `scanl` | method-catalog-by-purpose | semantics:2551 | 114 | да | absent_places.lm2 |
| `zip` | method-catalog-by-purpose | semantics:2552 | 114 | да | absent_places.lm2 |
| `zipWith` | method-catalog-by-purpose | semantics:2553 | 114 | да | absent_places.lm2 |
| `traverse` | method-catalog-by-purpose | semantics:2554 | 114 | да | absent_places.lm2 |
| `transpose` | method-catalog-by-purpose | semantics:2555 | 114 | да | absent_places.lm2 |
| `groupBy` | method-catalog-by-purpose | semantics:2556 | 114 | да | absent_places.lm2 |
| `range` | method-catalog-by-purpose | semantics:2557 | 114 | да | absent_places.lm2 |
| `slice` | method-catalog-by-purpose | semantics:2558 | 114 | да | absent_places.lm2 |
| `reverse` | method-catalog-by-purpose | semantics:2559 | 114 | да | absent_places.lm2 |
| `concat` | method-catalog-by-purpose | semantics:2560 | 114 | да | absent_places.lm2 |
| `compress` | method-catalog-by-purpose | semantics:2561 | 114 | да | absent_places.lm2 |
| `index` | method-catalog-by-purpose | semantics:2563 | 114 | да | absent_places.lm2 |
| `count` | method-catalog-by-purpose | semantics:2564 | 114 | да | absent_places.lm2 |
| `findFirst` | method-catalog-by-purpose | semantics:2565 | 114 | да | absent_places.lm2 |
| `sort` | method-catalog-by-purpose | semantics:2566 | 114 | да | absent_places.lm2 |
| `unique` | method-catalog-by-purpose | semantics:2567 | 114 | да | absent_places.lm2 |
| `reorder` | method-catalog-by-purpose | semantics:2569 | 114 | да | absent_places.lm2 |
| `rename` | method-catalog-by-purpose | semantics:2570 | 114 | да | absent_places.lm2 |
| `project` | method-catalog-by-purpose | semantics:2571 | 114 | да | absent_places.lm2 |
| `defaults` | method-catalog-by-purpose | semantics:2572 | 114 | да | absent_places.lm2 |
| `diff` | method-catalog-by-purpose | semantics:2573 | 114 | да | absent_places.lm2 |
| `patch` | method-catalog-by-purpose | semantics:2574 | 114 | да | absent_places.lm2 |
| `bindFields` | method-catalog-by-purpose | semantics:2575 | 114 | да | absent_places.lm2 |
| `derive` | method-catalog-by-purpose | semantics:2576 | 114 | да | absent_places.lm2 |
| `composeData` | method-catalog-by-purpose | semantics:2577 | 114 | да | absent_places.lm2 |
| `allOf` | method-catalog-by-purpose | semantics:2578 | 114 | да | absent_places.lm2 |
| `equalFields` | method-catalog-by-purpose | semantics:2579 | 114 | да | absent_places.lm2 |
| `between` | method-catalog-by-purpose | semantics:2580 | 114 | да | absent_places.lm2 |
| `iterateUntilStop` | method-catalog-by-purpose | semantics:2581 | 114 | да | absent_places.lm2 |
| `list` | method-catalog-by-purpose | semantics:2591 | 114 | да | absent_places.lm2 |
| `trampoline` | method-catalog-by-purpose | semantics:2594 | 114 | да | absent_places.lm2 |
| `replaceRange` | method-catalog-by-purpose | semantics:2600 | 114 | да | absent_places.lm2 |
| `splice` | method-catalog-by-purpose | semantics:2601 | 114 | да | absent_places.lm2 |
| `append` | method-catalog-by-purpose | semantics:2602 | 114 | да | absent_places.lm2 |
| `insert` | method-catalog-by-purpose | semantics:2603 | 114 | да | absent_places.lm2 |
| `deleteAt` | method-catalog-by-purpose | semantics:2604 | 114 | да | absent_places.lm2 |
| `wholeMatch` | method-catalog-by-purpose | semantics:2618 | 114 | да | absent_places.lm2 |
| `matches` | method-catalog-by-purpose | semantics:2619 | 114 | да | absent_places.lm2 |
| `replace` | method-catalog-by-purpose | semantics:2623 | 114 | да | absent_places.lm2 |
| `zip` | cross-cutting-method-guarantees | semantics:2657 | 114 | да | absent_places.lm2 |
| `transpose` | cross-cutting-method-guarantees | semantics:2658 | 114 | да | absent_places.lm2 |
| `rename` | cross-cutting-method-guarantees | semantics:2660 | 114 | да | absent_places.lm2 |
| `bracket` | cross-cutting-method-guarantees | semantics:2661 | 114 | да | absent_places.lm2 |
| `partial` | a-wrappers-own-behavior | semantics:2705 | 114 | да | absent_places.lm2 |
| `once` | a-wrappers-own-behavior | semantics:2707 | 114 | да | absent_places.lm2 |
| `trace` | a-wrappers-own-behavior | semantics:2709 | 114 | да | absent_places.lm2 |
| `memoize` | a-wrappers-own-behavior | semantics:2710 | 114 | да | absent_places.lm2 |
| `ask` | calls-carried-by-post | semantics:3003 | 116 | да | absent_places.lm2 |
| `answer` | calls-carried-by-post | semantics:3004 | 116 | да | absent_places.lm2 |
| `timeout` | calls-carried-by-post | semantics:3005 | 116 | да | absent_places.lm2 |
| `undelivered` | calls-carried-by-post | semantics:3006 | 116 | да | absent_places.lm2 |
| `unanswered` | calls-carried-by-post | semantics:3007 | 116 | да | absent_places.lm2 |
| `catch` | calls-carried-by-post | semantics:3008 | 116 | да | absent_places.lm2 |
| `Random.bytes` | cryptographic-operations | semantics:3323 | 116 | да | absent_places.lm2 |
| `Crypto.equalConstantTime` | cryptographic-operations | semantics:3324 | 116 | да | absent_places.lm2 |
| `Hash.digest` | cryptographic-operations | semantics:3325 | 116 | да | absent_places.lm2 |
| `Kdf.deriveKey` | cryptographic-operations | semantics:3327 | 116 | да | absent_places.lm2 |
| `Kdf.deriveBytes` | cryptographic-operations | semantics:3328 | 116 | да | absent_places.lm2 |
| `KeyPair.generate` | cryptographic-operations | semantics:3330 | 116 | да | absent_places.lm2 |
| `PublicKey.import/export` | cryptographic-operations | semantics:3331 | 116 | да | none |
| `Signature.sign/verify` | cryptographic-operations | semantics:3334 | 116 | да | none |
| `KeyAgreement.derive` | cryptographic-operations | semantics:3335 | 116 | да | absent_places.lm2 |
| `Aead.seal/open` | cryptographic-operations | semantics:3336 | 116 | да | none |
| `Key.release` | cryptographic-operations | semantics:3337 | 116 | да | absent_places.lm2 |
| `context: x :int` | when-a-name-may-come-from-the-caller | semantics:3502 | 118 | да | absent_places.lm2 |
| `context: x :T` | when-a-name-may-come-from-the-caller | semantics:3503 | 118 | да | absent_places.lm2 |
| `context: x :type(sample)` | when-a-name-may-come-from-the-caller | semantics:3504 | 118 | да | none |
| `context: int: x y` | when-a-name-may-come-from-the-caller | semantics:3505 | 118 | да | absent_places.lm2 |
| `context` | read-and-write-permissions | semantics:3626 | 121 | да | absent_places.lm2 |
| `context` | read-and-write-permissions | semantics:3627 | 121 | да | absent_places.lm2 |
| `F\f(0)` | an-explicit-actual-on-every-call-required | semantics:3725 | 124 | да | array_commit.lm2 |
| `F\f()` | an-explicit-actual-on-every-call-required | semantics:3726 | 124 | да | absent_places.lm2 |
| `G\g(7)` | an-explicit-actual-on-every-call-required | semantics:3727 | 124 | да | array_commit.lm2 |
| `G\g()` | an-explicit-actual-on-every-call-required | semantics:3728 | 124 | да | absent_places.lm2 |
| `sys.check(@S)` | inspecting-and-preparing-a-graph | semantics:3772 | 124 | да | none |
| `sys.checkL3(@S)` | inspecting-and-preparing-a-graph | semantics:3773 | 124 | да | none |
| `sys.translate(@S)` | inspecting-and-preparing-a-graph | semantics:3774 | 124 | да | none |
| `sys.compile(@S)` | inspecting-and-preparing-a-graph | semantics:3775 | 124 | да | none |
| `sys.endturn()` | inspecting-and-preparing-a-graph | semantics:3777 | 124 | да | none |
| `sys.compile(@S)` | editing-a-graph-and-installing-machine-code | semantics:3794 | 124 | да | none |

### Итог главы 1

- Строк: 244. С программой в tests: 198. Без программы: 46.
- Без программы и без строки в TABLE (блок не разобран): 8.
- Без программы, но блок в TABLE: 38 — здесь программа-пример разбирает блок, но сама форма в tests не найдена.

Формы без программы и без строки в TABLE:

- `f(a (1 2 3) b)` — grammar:360, блок 18
- `A [*: -> 1 0] B` — grammar:1045, блок 57
- `A [*: ()] B` — grammar:1046, блок 57
- `A [*: 1:0] B` — grammar:1047, блок 57
- `A [+: 1:0; reduce := min] B` — grammar:1048, блок 57
- `A [/: 0=0] B` — grammar:1049, блок 57
- `[+: 1:]A` — grammar:1050, блок 57
- `A [*(1:0)] B` — grammar:1051, блок 57


*Глава 2 — в следующей выкладке.*
