# Тип записан прямо фактическим аргументом (`f([]@, 0)`, `[]int`, …)

Поиск: docs/spec/patterns/LMX_Fn_Receivers/src/**/*.lmx и LMX_Receivers.lmx. Совпадение: тип (начинается с `[]` или `[N]`) внутри скобок вызова, после `(` или `,`, перед `,` или `)`. Комментарии срезаны. Эвристика по регулярному выражению, требует ручной проверки; объявления `x :[]T` сюда не попадают, так как перед типом стоит `:`.

Всего совпадений: 63

| файл | строка | тип | текст строки |
|---|---|---|---|
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 111 | `[]@` | `empty :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 80 | `[]@` | `values := FxSeqAllocate\make([]@, length(heldContext\inputs))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 280 | `[]@` | `out :@ FxSeqAllocate\make([]@, length(source))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 303 | `[]@` | `accepted := FxSeqAllocate\make([]@, heldContext\count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 11 | `[]int` | `out :@ FxSeqAllocate\make([]int, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 137 | `[]int` | `flags :@ FxSeqAllocate\make([]int, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 113 | `[]@` | `out :@ FxSeqAllocate\make([]@, length(items))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 140 | `[]@` | `out :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 212 | `[]@` | `first := FxSeqAllocate\make([]@, length(pairs))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 213 | `[]@` | `second := FxSeqAllocate\make([]@, length(pairs))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 246 | `[]@` | `out :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 289 | `[]@` | `@: out := FxSeqAllocate\make([]@, count), accumulator := seed` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 324 | `[]@` | `out :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 360 | `[]@` | `out :@ FxSeqAllocate\make([]@, size)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 389 | `[]@` | `out :@ FxSeqAllocate\make([]@, length(heldRows))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 410 | `[]@` | `out :@ FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 434 | `[]@` | `out :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 24 | `[]@` | `return: FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 38 | `[]@` | `args :@ FxSeqAllocate\make([]@, width)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 129 | `[]@` | `result :@ FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 157 | `[]@` | `@: result := FxSeqAllocate\make([]@, 0), info := FxSeqInfo\get(result)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 181 | `[]@` | `result :@ FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 206 | `[]@` | `result :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 223 | `[]@` | `column :@ FxSeqAllocate\make([]@, height)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 248 | `[]@` | `result :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 272 | `[]@` | `group\items := FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 120 | `[]@` | `out :@ FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 13 | `[]int` | `checked :@ FxSeqAllocate\make([]int, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 57 | `[]int` | `excluded :@ FxSeqAllocate\make([]int, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 90 | `[]int` | `seen := FxSeqAllocate\make([]int, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 129 | `[]@` | `@: out := FxSeqAllocate\make([]@, 0), info := FxSeqInfo\get(out)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1815 | `[]@` | `out :@ FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1925 | `[]@` | `values := FxSeqAllocate\make([]@, length(heldContext\inputs))` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2125 | `[]@` | `out :@ FxSeqAllocate\make([]@, length(source))` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2148 | `[]@` | `accepted := FxSeqAllocate\make([]@, heldContext\count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2237 | `[]int` | `checked :@ FxSeqAllocate\make([]int, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2281 | `[]int` | `excluded :@ FxSeqAllocate\make([]int, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2314 | `[]int` | `seen := FxSeqAllocate\make([]int, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2353 | `[]@` | `@: out := FxSeqAllocate\make([]@, 0), info := FxSeqInfo\get(out)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2386 | `[]int` | `out :@ FxSeqAllocate\make([]int, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2512 | `[]int` | `flags :@ FxSeqAllocate\make([]int, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2728 | `[]@` | `empty :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2804 | `[]@` | `return: FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2818 | `[]@` | `args :@ FxSeqAllocate\make([]@, width)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2909 | `[]@` | `result :@ FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2937 | `[]@` | `@: result := FxSeqAllocate\make([]@, 0), info := FxSeqInfo\get(result)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2961 | `[]@` | `result :@ FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2986 | `[]@` | `result :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3003 | `[]@` | `column :@ FxSeqAllocate\make([]@, height)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3028 | `[]@` | `result :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3052 | `[]@` | `group\items := FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6770 | `[]@` | `out :@ FxSeqAllocate\make([]@, length(items))` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6797 | `[]@` | `out :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6869 | `[]@` | `first := FxSeqAllocate\make([]@, length(pairs))` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6870 | `[]@` | `second := FxSeqAllocate\make([]@, length(pairs))` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6903 | `[]@` | `out :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6946 | `[]@` | `@: out := FxSeqAllocate\make([]@, count), accumulator := seed` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6981 | `[]@` | `out :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7017 | `[]@` | `out :@ FxSeqAllocate\make([]@, size)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7046 | `[]@` | `out :@ FxSeqAllocate\make([]@, length(heldRows))` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7067 | `[]@` | `out :@ FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7091 | `[]@` | `out :@ FxSeqAllocate\make([]@, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11283 | `[5]` | `dependent :@ FxPartial\partial(@(FxAdapterDependent\value), [5])` |
