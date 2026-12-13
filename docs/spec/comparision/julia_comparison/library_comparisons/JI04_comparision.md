# JI04. Сортировка, уникальность и группировка

## Область реализации

Общие типы элементов и ключей. Устойчивая bottom-up merge sort с целочисленным трёхсторонним comparator; unique оставляет первое появление по общему равенству по умолчанию или явному same; groupBy вызывает keyOf один раз на элемент и сохраняет порядок внутри групп. Пустые входы и неверные ответы comparator/predicate обработаны. Источник и ключи callbacks не меняют. Generic unique/groupBy используют поиск без hash; их асимптотика не приравнивается к оптимизированным Base.unique/SplitApplyCombine.group.

Единое LMX-тело используется обеими клиентскими формами. Julia comparison-модуль клиенты не импортируют. Зависимости Julia: JI01.

[Общие определения](shared_dependencies.lmx) и [машинный реестр](../validation/implementation_dependencies.json) дополняют эти тела.

## LMX: действующие тела

```lmx
FxSort:
    @: items compare
    return: @
    sort:
        throws: FxCallFailure FxKernelFailure FxTypeToken ReceiverIndex SequenceElement SequenceSize
        @: info := FxSeqInfo\get(items)
        int: count := length(items)
        @: current := FxSeqSlice\slice(items 0 count)
        if: count < 2
            return: current
        @: heldCompare := compare, scratch := FxSeqAllocate\make(info\lmx\arrayType count)
        int: width := 1
        while: width < count
            int: start := 0
            while: start < count
                int: middle := count
                if: width < count - start
                    middle := start + width
                int: end := count
                if: width < count - middle
                    end := middle + width
                int:
                    left := start
                    right := middle
                    at := start
                while: at < end
                    int: takeLeft := 0
                    if: right = end
                        takeLeft := 1
                    else:
                        if: left < middle
                            @:
                                a := FxSeqRead\read(current left)
                                b := FxSeqRead\read(current right)
                                answer := FxApply\apply(heldCompare, FxTwo\make(a b))
                            int: order := FxSeqInteger\read(answer)
                            takeLeft := order <= 0
                    ---
                    @: selected := 0
                    if: takeLeft != 0
                        selected := FxSeqRead\read(current left)
                        left += 1
                    else:
                        selected := FxSeqRead\read(current right)
                        right += 1
                    FxSeqStore\write(scratch at selected)
                    at += 1
                start := end
            @: previous := current
            current := scratch
            scratch := previous
            # Guard before doubling: count bounds the array length and bytes.
            if: width > count - width
                width := count
            else:
                width += width
        ---
        return: current

FxUnique:
    @: items same := 0
    return: @
    unique:
        throws: copy(@FxThrows\predicate) SequenceElement SequenceSize
        @: heldItems := items, info := FxSeqInfo\get(heldItems)
        int: count := length(heldItems)
        @: result := FxSeqAllocate\make(info\lmx\arrayType count), heldSame := 0
        if: count > 1
            heldSame := same
        int: used := 0, i := 0
        while: i < count
            @: item := FxSeqRead\read(heldItems i)
            int: duplicate := 0, j := 0
            while: j < used
                @: previous := FxSeqRead\read(result j)
                if: FxValueSame\test(previous item heldSame) != 0
                    duplicate := 1
                    break
                j += 1
            if: duplicate = 0
                FxSeqStore\write(result used item)
                used += 1
            i += 1
        sys\resize(result used)
        return: result

FxGroup:
    @:
        key := 0
        items := 0

FxGroupBy:
    @:
        items
        keyOf := 0
        sameKey := 0
    return: @
    groupBy:
        throws: copy(@FxThrows\predicate) SequenceElement SequenceSize
        @: sourceItems := items
        FxSeqInfo\get(sourceItems)
        int: count := length(sourceItems)
        @: result := FxSeqAllocate\make([]@, 0)
        if: count = 0
            return: result
        @: projectKey := keyOf, equalKey := 0
        if: count > 1
            equalKey := sameKey
        int: i := 0
        while: i < count
            @:
                item := FxSeqRead\read(sourceItems i)
                key := FxProjectValue\get(item projectKey)
                group := 0
            int: j := 0
            while: j < length(result)
                @FxGroup: candidate := result[j]
                int: flag := FxValueSame\test(candidate\@\key key equalKey)
                if: flag != 0
                    group := candidate
                    break
                j += 1
            if: group = 0
                @: freshGroup := (merge(@FxGroup, ()))
                group := freshGroup
                group\@\key := key
                group\@\items := FxSeqAllocate\make([]@, 0)
                FxSeqPush\append(result group)
            FxSeqPush\append(group\@\items item)
            i += 1
        return: result
```

## Julia: самостоятельная реализация

```julia
module JuliaOrderGroupReference
using ..JuliaOrderedReference: truth, vectorInput
export sortValues, uniqueValues, groupValues

# Explicit callbacks support arbitrary values; no hash/string conversion.
# Ordering and equality keys must not mutate while the operation is running.
function orderValue(answer)
    answer isa Int || throw(ArgumentError("comparator result"))
    answer
end
function sortValues(compare, items::AbstractVector)
    vectorInput(items)
    count = length(items)
    current = Vector{eltype(items)}(undef, count)
    for i in eachindex(items)
        current[i] = items[i]
    end
    count < 2 && return current
    scratch = similar(current)
    width = 1
    while width < count
        start = 0
        while start < count
            middle = width < count - start ? start + width : count
            stop = width < count - middle ? middle + width : count
            left, right = start, middle
            for at in start + 1:stop
                takeLeft = right == stop
                if !takeLeft && left < middle
                    takeLeft = orderValue(compare(current[left + 1],
                                                  current[right + 1])) <= 0
                end
                if takeLeft
                    left += 1
                    scratch[at] = current[left]
                else
                    right += 1
                    scratch[at] = current[right]
                end
            end
            start = stop
        end
        current, scratch = scratch, current
        width = width > count - width ? count : width + width
    end
    current
end
function uniqueValues(same, items::AbstractVector)
    vectorInput(items)
    result = Vector{eltype(items)}(undef, length(items))
    used = 0
    for item in items
        duplicate = false
        for j in 1:used
            if truth(same(result[j], item))
                duplicate = true
                break
            end
        end
        if !duplicate
            used += 1
            result[used] = item
        end
    end
    resize!(result, used)
end
function groupValues(keyOf, sameKey, items::AbstractVector)
    vectorInput(items)
    groups = Any[]
    for item in items
        key = keyOf(item)
        found = 0
        for j in eachindex(groups)
            if truth(sameKey(groups[j].key, key))
                found = j
                break
            end
        end
        if found == 0
            push!(groups, (key=key, items=Any[]))
            found = length(groups)
        end
        push!(groups[found].items, item)
    end
    groups
end
end
```

## Полный размер компонентов

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX | 2424 | 4570 | 128 |
| Julia | <span style="color:#176233"><u>1614</u></span> | 2610 | 86 |

Общие зависимости считаются один раз; отдельные style-копии библиотечных тел не создаются. Runtime execution: NOT_RUN.

## Исходники LMX

- `FxSort` — [../../patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx](../../../patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx)
- `FxUnique` — [../../patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx](../../../patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx)
- `FxGroup` — [../../patterns/LMX_Fn_Receivers/src/collections.lmx](../../../patterns/LMX_Fn_Receivers/src/collections.lmx)
- `FxGroupBy` — [../../patterns/LMX_Fn_Receivers/src/collections.lmx](../../../patterns/LMX_Fn_Receivers/src/collections.lmx)

## Первичные источники

- <https://docs.julialang.org/en/v1/base/sort/>
- <https://docs.julialang.org/en/v1/base/collections/>
- <https://github.com/JuliaData/SplitApplyCombine.jl#grouping>
