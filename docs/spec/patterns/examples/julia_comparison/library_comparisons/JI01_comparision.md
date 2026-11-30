# JI01. Упорядоченные обходы, предикаты и свёртки

## Область реализации

Конечные последовательности, произвольные типы полезных значений, упорядоченные callbacks в одной Message. map/bind/scan/zip возвращают записи значений; filter сохраняет исходный профиль. Предикаты возвращают int LMX, Bool/Int Julia. Ошибка callback распространяется; callback не изменяет входную последовательность. Частичный результат не выдаётся. index различает отсутствие и индекс 0. record сохраняет принятое значение, а не копирует граф.

Единое LMX-тело используется обеими клиентскими формами. Julia comparison-модуль клиенты не импортируют. Зависимости Julia: нет дополнительных Julia comparison-модулей.

[Общие определения](shared_dependencies.lmx) и [машинный реестр](../validation/implementation_dependencies.json) дополняют эти тела.

## LMX: действующие тела

```lmx
FxMap:
    @: items
    @: transform
    required: items transform
    return: @
    map:
        throws: copy(FxThrows\traversal)
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        @: result FxSeqAllocate\make([]@; count)
        if: count = 0
            return: result
        @: callback transform
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            result[i] := FxApply\apply(callback; FxOne\make(item))
            i += 1
        return: result

FxFilter:
    @: items
    @: accepts
    required: items accepts
    return: @
    filter:
        throws: copy(FxThrows\traversal)
        @: sourceItems items
        @: info FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        @: result FxSeqAllocate\make(info\arrayType; count)
        int: used 0
        if: count = 0
            return: result
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: flagRecord FxApply\apply(callback; FxOne\make(item))
            # Keep filter's established ordinary int-result admission channel.
            int: flag \flagRecord
            if: flag != 0
                FxKernel\arrayWrite(target := result; index := used; value := item)
                used += 1
            i += 1
        sys\resize(result; used)
        return: result

FxFold:
    @: items
    @: seed
    @: step
    required: items seed step
    return: @
    fold:
        throws: FxCallFailure FxKernelFailure FxTypeToken ReceiverIndex
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        @: accumulator seed
        if: count = 0
            return: accumulator
        @: callback step
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            accumulator := FxApply\apply(callback; FxTwo\make(accumulator; item))
            i += 1
        return: accumulator

FxScan:
    @: items
    @: seed
    @: step
    required: items seed step
    return: @
    scan:
        throws: copy(FxThrows\traversal)
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        @: result FxSeqAllocate\make([]@; 0)
        @: info FxSeqInfo\get(result)
        int: total FxSeqSize\sum(count; 1; info\maxLength)
        sys\resize(result; total)
        @: accumulator seed
        result[0] := accumulator
        if: count = 0
            return: result
        @: callback step
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            accumulator := FxApply\apply(callback; FxTwo\make(accumulator; item))
            result[i + 1] := accumulator
            i += 1
        return: result

FxPair:
    @: first 0
    @: second 0

FxZip:
    @: first
    @: second
    required: first second
    return: @
    zip:
        throws: copy(FxThrows\sequence)
        FxSeqInfo\get(first)
        FxSeqInfo\get(second)
        int: count length(first)
        if: length(second) < count
            count := length(second)
        @: result FxSeqAllocate\make([]@; count)
        int: i 0
        while: i < count
            @: pair (copy(FxPair))
            pair\first := FxSeqRead\read(first; i)
            pair\second := FxSeqRead\read(second; i)
            result[i] := pair
            i += 1
        return: result

FxZipWith:
    @: first
    @: second
    @: combine
    required: first second combine
    return: @
    zipWith:
        throws: copy(FxThrows\traversal)
        @: leftItems first
        @: rightItems second
        FxSeqInfo\get(leftItems)
        FxSeqInfo\get(rightItems)
        int: count length(leftItems)
        if: length(rightItems) < count
            count := length(rightItems)
        @: result FxSeqAllocate\make([]@; count)
        if: count = 0
            return: result
        @: callback combine
        int: i 0
        while: i < count
            @: leftValue FxSeqRead\read(leftItems; i)
            @: rightValue FxSeqRead\read(rightItems; i)
            result[i] := FxApply\apply(callback; FxTwo\make(leftValue; rightValue))
            i += 1
        return: result

FxListBind:
    []: input
    @: next
    required: input next
    return: []@
    bind:
        throws: copy(FxThrows\traversal)
        @: result FxSeqBind\bind(items := input; next := next)
        return: \result

FxSeqBind:
    @: items
    @: next
    required: items next
    return: @
    bind:
        throws: copy(FxThrows\traversal)
        @: heldItems items
        FxSeqInfo\get(heldItems)
        int: count length(heldItems)
        @: out FxSeqAllocate\make([]@; 0)
        @: info FxSeqInfo\get(out)
        if: count = 0
            return: out
        @: heldNext next
        int: i 0
        while: i < count
            @: item FxSeqRead\read(heldItems; i)
            @: part FxApply\apply(heldNext; FxOne\make(item))
            FxSeqInfo\get(part)
            int: before length(out)
            int: added length(part)
            int: after FxSeqSize\sum(before; added; info\maxLength)
            sys\resize(out; after)
            int: j 0
            while: j < added
                out[before + j] := FxSeqRead\read(part; j)
                j += 1
            i += 1
        return: out

FxSeqAny:
    @: items
    @: accepts
    required: items accepts
    return: int
    any:
        throws: copy(FxThrows\predicate)
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        if: count = 0
            return: 0
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: value FxApply\apply(callback; FxOne\make(item))
            if: FxSeqPredicate\truth(value) != 0
                return: 1
            i += 1
        return: 0

FxSeqAll:
    @: items
    @: accepts
    required: items accepts
    return: int
    all:
        throws: copy(FxThrows\predicate)
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        if: count = 0
            return: 1
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: value FxApply\apply(callback; FxOne\make(item))
            if: FxSeqPredicate\truth(value) = 0
                return: 0
            i += 1
        return: 1

FxSeqIndex:
    @: items
    @: accepts
    required: items accepts
    return: @
    index:
        throws: FxCallFailure FxKernelFailure FxPredicate FxRecordArity FxTypeToken ReceiverIndex
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        if: count = 0
            return: FxNone\none()
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: value FxApply\apply(callback; FxOne\make(item))
            if: FxSeqPredicate\truth(value) != 0
                return: FxSome\some(value := (i FxRecordOperands\record))
            i += 1
        return: FxNone\none()

FxSeqCount:
    @: items
    @: accepts
    required: items accepts
    return: int
    count:
        throws: copy(FxThrows\predicate)
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        int: matched 0
        if: count = 0
            return: 0
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: value FxApply\apply(callback; FxOne\make(item))
            if: FxSeqPredicate\truth(value) != 0
                matched += 1
            i += 1
        return: matched

FxRecordOperands:
    copy: FxPreparedOperands
    const: int: PRIORITY sys\priority("+")
    required: left right
    return: @
    record:
        throws: FxRecordArity
        if: length(right) != 0
            throw: FxRecordArity()
        return: left

FxMaybe:
    int: present 0
    @: value 0

FxSome:
    @: value
    required: value
    return: @FxMaybe
    some:
        @: result (copy(FxMaybe))
        result\present := 1
        result\value := value
        return: result

FxNone:
    return: @FxMaybe
    none:
        return: (copy(FxMaybe))
```

## Julia: самостоятельная реализация

```julia
module JuliaOrderedReference
export mapValues, filterValues, foldValues, scanValues, zipValues, zipWithValues,
       flatMapValues, anyValues, allValues, indexValue, countValues, recordValue

# Scoped reference algorithms, not copies of Base and not imported by clients.
# Finite one-based vectors; callbacks may throw, but must not mutate the inputs.
# A logical LMX int predicate corresponds here to Bool or machine Int.
function truth(value)
    (value isa Bool || value isa Int) || throw(ArgumentError("predicate result"))
    value != 0
end
function vectorInput(xs::AbstractVector)
    Base.require_one_based_indexing(xs)
    xs
end
function extraLength(old::Int, added::Int)
    added <= typemax(Int) - old || throw(OverflowError("sequence length"))
    old + added
end
recordValue(value) = value
function mapValues(f, xs::AbstractVector)
    vectorInput(xs)
    result = Vector{Any}(undef, length(xs))
    for i in eachindex(xs)
        result[i] = f(xs[i])
    end
    result
end
function filterValues(f, xs::AbstractVector)
    vectorInput(xs)
    result = Vector{eltype(xs)}(undef, length(xs))
    used = 0
    for i in eachindex(xs)
        value = xs[i]
        if truth(f(value))
            used += 1
            result[used] = value
        end
    end
    resize!(result, used)
end
# Julia String is a different storage profile; iterate characters and rebuild.
filterValues(f, text::AbstractString) = String(filterValues(f, collect(text)))
function foldValues(f, seed, xs::AbstractVector)
    vectorInput(xs)
    accumulator = seed
    for i in eachindex(xs)
        accumulator = f(accumulator, xs[i])
    end
    accumulator
end
function scanValues(f, seed, xs::AbstractVector)
    vectorInput(xs)
    result = Vector{Any}(undef, extraLength(length(xs), 1))
    result[1] = seed
    accumulator = seed
    for i in eachindex(xs)
        accumulator = f(accumulator, xs[i])
        result[i + 1] = accumulator
    end
    result
end
function zipValues(xs::AbstractVector, ys::AbstractVector)
    vectorInput(xs); vectorInput(ys)
    result = Vector{Any}(undef, min(length(xs), length(ys)))
    for i in eachindex(result)
        result[i] = (xs[i], ys[i])
    end
    result
end
function zipWithValues(f, xs::AbstractVector, ys::AbstractVector)
    vectorInput(xs); vectorInput(ys)
    result = Vector{Any}(undef, min(length(xs), length(ys)))
    for i in eachindex(result)
        result[i] = f(xs[i], ys[i])
    end
    result
end
function flatMapValues(f, xs::AbstractVector)
    vectorInput(xs)
    result = Any[]
    for i in eachindex(xs)
        part = f(xs[i])
        (part isa AbstractVector || part isa Tuple) ||
            throw(ArgumentError("callback must return a sequence"))
        part isa AbstractVector && vectorInput(part)
        before = length(result)
        resize!(result, extraLength(before, length(part)))
        for j in eachindex(part)
            result[before + j] = part[j]
        end
    end
    result
end
function anyValues(f, xs::AbstractVector)
    vectorInput(xs)
    for i in eachindex(xs)
        truth(f(xs[i])) && return true
    end
    false
end
function allValues(f, xs::AbstractVector)
    vectorInput(xs)
    for i in eachindex(xs)
        truth(f(xs[i])) || return false
    end
    true
end
function indexValue(f, xs::AbstractVector)
    vectorInput(xs)
    for i in eachindex(xs)
        truth(f(xs[i])) && return i - 1
    end
    nothing
end
function countValues(f, xs::AbstractVector)
    vectorInput(xs)
    found = 0
    for i in eachindex(xs)
        if truth(f(xs[i]))
            found += 1
        end
    end
    found
end
end
```

## Полный размер компонентов

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX | 5397 | 8452 | 295 |
| Julia | <span style="color:#176233"><u>2758</u></span> | 3610 | 125 |

Общие зависимости считаются один раз; отдельные style-копии библиотечных тел не создаются. Runtime execution: NOT_RUN.

## Исходники LMX

- `FxMap` — [../../LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx)
- `FxFilter` — [../../LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx)
- `FxFold` — [../../LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx)
- `FxScan` — [../../LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx)
- `FxPair` — [../../LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx)
- `FxZip` — [../../LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx)
- `FxZipWith` — [../../LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx)
- `FxListBind` — [../../LMX_Fn_Receivers/src/containers.lmx](../../../LMX_Fn_Receivers/src/containers.lmx)
- `FxSeqBind` — [../../LMX_Fn_Receivers/src/sequences_selection.lmx](../../../LMX_Fn_Receivers/src/sequences_selection.lmx)
- `FxSeqAny` — [../../LMX_Fn_Receivers/src/sequences.lmx](../../../LMX_Fn_Receivers/src/sequences.lmx)
- `FxSeqAll` — [../../LMX_Fn_Receivers/src/sequences.lmx](../../../LMX_Fn_Receivers/src/sequences.lmx)
- `FxSeqIndex` — [../../LMX_Fn_Receivers/src/sequences.lmx](../../../LMX_Fn_Receivers/src/sequences.lmx)
- `FxSeqCount` — [../../LMX_Fn_Receivers/src/sequences.lmx](../../../LMX_Fn_Receivers/src/sequences.lmx)
- `FxRecordOperands` — [../../LMX_Fn_Receivers/src/generic_functions.lmx](../../../LMX_Fn_Receivers/src/generic_functions.lmx)
- `FxMaybe` — [../../LMX_Fn_Receivers/src/containers.lmx](../../../LMX_Fn_Receivers/src/containers.lmx)
- `FxSome` — [../../LMX_Fn_Receivers/src/containers.lmx](../../../LMX_Fn_Receivers/src/containers.lmx)
- `FxNone` — [../../LMX_Fn_Receivers/src/containers.lmx](../../../LMX_Fn_Receivers/src/containers.lmx)

## Первичные источники

- <https://docs.julialang.org/en/v1/base/collections/>
- <https://docs.julialang.org/en/v1/base/iterators/>
- <https://docs.julialang.org/en/v1/base/arrays/>
