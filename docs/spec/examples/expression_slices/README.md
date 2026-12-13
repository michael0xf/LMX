# Условные выражения и срезы

Срез выбирает часть массива. Его границы и шаг могут зависеть от условия. Когда вы читаете пример,
сначала определите выбранную ветвь выражения, затем выпишите индексы в порядке обхода.

Условие вычисляется один раз, после него вычисляется только выбранная ветвь.
В примере 003 это позволяет получить 42 без вызова метода, который завершился бы отказом.
В примере 009 тем же способом выбирается граница среза.

| Исходник / вход | Ожидаемый результат |
| --- | --- |
| [001_author_slices.lm3](001_author_slices.lm3) | `([0 2 4 6]; [6 5 4 3 2 1 0]; [4 5 6]; [0 1 2 3 4]; [5 4 3 2])` |
| [002_slice_omission.lm3](002_slice_omission.lm3) | `([6 5 4 3 2 1 0]; []; [6 4 2 0])` |
| [003_lazy_conditional.lm3](003_lazy_conditional.lm3) | 42; `Unselected\fail` не вызывается |
| [004_conditional_receiver.lm3](004_conditional_receiver.lm3) | 42; та же ленивость у `` `?:` `` |
| [005_overlap_reverse.lm3](005_overlap_reverse.lm3) | `[6 5 4 3 2 1 0]`; правая часть вычислена до записи |
| [006_group_rotation.lm3](006_group_rotation.lm3) | `(2 3 1)`; Structure — Array свободного типа |
| [007_pointer_neighbor.lm3](007_pointer_neighbor.lm3) | 10; смещение указателя внутри массива |
| [008_nested_conditional.lm3](008_nested_conditional.lm3), `(first second)` | `(1 0)` → 10; `(0 1)` → 20; `(0 0)` → 30 |
| [009_conditional_bound.lm3](009_conditional_bound.lm3), `flag` | 1 → `[1 3 5]`; 0 → `[2 4]` |
| [010_slice_zero_step.lm3](010_slice_zero_step.lm3) | `SequenceStep`; исходный массив не изменён |

В таблице квадратные скобки обозначают значения массива. В исходнике массив объявляют с типом, например `[]int: nums := [0 1 2]`.
Хотя выполняется только одна ветвь, в `throws` метода учитываются возможные отказы обеих ветвей.

В срезе отрицательный шаг задаёт обратный порядок. Отдельное обращение `nums[-1]` недопустимо.
Чтобы получить соседний элемент через указатель, как в примере 007, нужно оставаться в пределах массива.

[Нормативное описание](../../TERNARY_AND_SLICES.ru.md), [English contract](../../TERNARY_AND_SLICES.en.md), [общая грамматика](../../LMX_grammar.ru.md#conditional-slice-grammar).

<!-- generated-source-blocks:start -->

## Полные листинги

[Указатель](doc_examples/README.md) связывает файлы с примерами ниже.

### 001_author_slices.lm3

```lmx
AuthorSlices:
    return: @
    run:
        throws: copy(@slice\throws)
        []int: nums := [0 1 2 3 4 5 6]
        return: (nums[::2]; nums[::-1]; nums[-3:]; nums[:-2]; nums[5:1:-1])
```

### 002_slice_omission.lm3

```lmx
SliceOmission:
    return: @
    run:
        throws: copy(@slice\throws)
        []int: nums := [0 1 2 3 4 5 6]
        return: (nums[::-1]; nums[:-1:-1]; nums[100:-100:-2])
```

### 003_lazy_conditional.lm3

```lmx
Unselected:
    return: int
    fail:
        throws: NotChosen
        throw: NotChosen()

LazyConditional:
    return: int
    run:
        throws: copy(@Unselected\fail\throws)
        return: 1 ? 42 : Unselected\fail()
```

### 004_conditional_receiver.lm3

```lmx
Unselected:
    return: int
    fail:
        throws: NotChosen
        throw: NotChosen()

ConditionalReceiver:
    return: int
    run:
        throws: copy(@Unselected\fail\throws)
        return: `?:`(0, Unselected\fail(), 42)
```

### 005_overlap_reverse.lm3

```lmx
OverlapReverse:
    return: @
    run:
        throws: copy(@slice\throws) copy(@`:=`\throws)
        []int: nums := [0 1 2 3 4 5 6]
        nums[::-1] := nums
        return: nums
```

### 006_group_rotation.lm3

```lmx
GroupRotation:
    return: @
    run:
        throws: copy(@`:=`\throws)
        int:
            a := 1
            b := 2
            c := 3
        (a b c) := (b c a)
        return: (a b c)
```

### 007_pointer_neighbor.lm3

```lmx
PointerNeighbor:
    return: int
    run:
        []int: values := [10 20 30]
        L2:
            @int: p := @values[1]
            return: \(p - 1)
```

### 008_nested_conditional.lm3

```lmx
NestedConditional:
    int: first second
    return: int
    run:
        return: first ? 10 : second ? 20 : 30
```

### 009_conditional_bound.lm3

```lmx
ConditionalBound:
    int: flag
    return: @
    run:
        throws: copy(@slice\throws)
        []int: nums := [0 1 2 3 4 5 6]
        return: nums[flag ? 1 : 2:6:2]
```

### 010_slice_zero_step.lm3

```lmx
ZeroSliceStep:
    return: @
    run:
        throws: copy(@slice\throws)
        []int: nums := [0 1 2]
        return: nums[::0]
```

<!-- generated-source-blocks:end -->
