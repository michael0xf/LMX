# Поэлементные операции и матричное произведение

Для двух матриц одной формы `a * b` перемножает элементы на одинаковых позициях.
У `a [*] b` другой смысл. Каждое число в результате получают из строки `a` и столбца `b`.
Поэтому для матричного произведения число столбцов слева должно совпадать с числом строк справа.

Выбор операции и [глубина обхода](../../OPERATOR_DEPTH.ru.md) определяют, какие части массива попадут к ней на вход.
В первом примере сравните формы матриц, а в четвёртом проследите, как меняется результат при выборе глубины.

[Операции над массивами](../../TENSOR_EXPRESSIONS.md) · [Срезы](../../TERNARY_AND_SLICES.ru.md) · [Объединение вычислений](../../FUSION.ru.md)

## Исходники и ожидания

### Два способа умножить матрицы

[Полный исходник](matrix_and_elementwise.lm3).

Для `MatrixExpression` возьмём матрицу `a` формы 2 × 3 с элементами от 1 до 6 и матрицу `b` формы 3 × 2 с элементами от 7 до 12. К произведению прибавим матрицу `e` формы 2 × 2 с элементами от 1 до 4. В `ElementwiseExpression` все три матрицы имеют форму 2 × 2. В `SameCoordinates` сравниваются два вектора.

- `MatrixExpression\run(a b e)`: {"shape": [2, 2], "flat": [59, 66, 142, 158]}.
- `ElementwiseExpression\run(a b e)`: "при shape(2,2), a=[1,2,3,4], b=[5,6,7,8], e=[1,1,1,1]: flat [6,13,22,33], один проход".
- `SameCoordinates\run([1 2 3], [1 8 3])`: [1, 0, 1].

```lmx
# Integration examples. The caller's full Array description supplies shape:
# a: [2,3] = [1 2 3 4 5 6]
# b: [3,2] = [7 8 9 10 11 12]
# e: [2,2] = [1 2 3 4]
# MatrixExpression gives [59 66 142 158] with shape [2,2].
# ElementwiseExpression instead requires all three full shapes to be equal
# and rank two; ordinary operators select scalar cells at maximum depth (explicit depth zero).

MatrixExpression:
    @: a
    @: b
    @: e
    return: @
    run:
        throws: copy(@`[*]`\throws) copy(@`+`\throws)
        return: a [*] b + e

ElementwiseExpression:
    @: a
    @: b
    @: e
    return: @
    run:
        throws: copy(@fuse\throws) copy(@`*`\throws) copy(@`+`\throws)
        return: fuse(a * b + e)

SameCoordinates:
    @: left
    @: right
    return: @
    run:
        throws: copy(@`=`\throws)
        return: left = right
```

### Объединение вычислений и присваивание

[Полный исходник](fused_update.lm3).

Во всех трёх вызовах явно передаются `scale = 2` и `bias = 1`. Объявление `dynamic` позволяет определить тип коэффициента по аргументу. Функция `fuse` объединяет поэлементные действия в один обход без промежуточных массивов. Сначала она создаёт новый результат, затем `:=` записывает его в массив. Поэтому при отказе внутри `fuse` прежние значения сохраняются. В `ConditionalFusion` вычисляется только выбранная ветвь.

- `FusedUpdate\run([1 2 3], 2, 1)`: [3, 5, 7].
- `ConditionalFusion\run([1 2 3], 1, 2, 1)`: [2, 4, 6].
- `ConditionalFusion\run([1 2 3], 0, 2, 1)`: [2, 3, 4].

```lmx
# scale and bias are complete formals whose types come from explicit actuals.
# dynamic declares a computed type and also permits dynamic lookup;
# these calls supply both actuals, so no same-named caller fields are used.
# fuse creates a fresh result; ordinary := then snapshots/admit/writes values.
# With values=[1 2 3], scale=2, bias=1 the result is [3 5 7].

FusedUpdate:
    []: values
    dynamic: scale
    dynamic: bias
    return: @
    run:
        throws: copy(@fuse\throws) copy(@`:=`\throws) copy(@`*`\throws) copy(@`+`\throws)
        values := fuse(values * scale + bias)
        return: values

ConditionalFusion:
    []: values
    int: enabled
    dynamic: scale
    dynamic: bias
    return: @
    run:
        throws: copy(@fuse\throws) copy(@`*`\throws) copy(@`+`\throws)
        return: fuse(enabled ? values * scale : values + bias)
```

### Как поменять значения местами

[Полный исходник](place_rotation.lm3).

Перед первой записью вычисляются все значения справа. Поэтому новое значение одного поля не затирает старое значение, которое ещё нужно передать соседнему полю.

- `Rotation\run()`: [2, 3, 1].

```lmx
# The RHS values are captured before the first write to a real left place.
# The returned Structure has values 2,3,1. The same algorithm accepts other
# admitted value types; int only makes this small fixture easy to read.

Rotation:
    return: @
    run:
        throws: copy(@`:=`\throws)
        int: a := 1
        int: b := 2
        int: c := 3
        (a b c) := (b c a)
        return: (a b c)
```

### Что меняет глубина обхода

[Полный исходник](flat_depth.lm3).

При форме 2 × 2 операция `[*]` даёт матричное произведение, `.(1)[*]` даёт скалярные произведения соответствующих строк, а `*` попарно перемножает числа. Последний вариант можно объединить со следующей поэлементной операцией при помощи `fuse`.

- `FlatDepth\run()`: [{"shape": [2, 2], "flat": [19, 22, 43, 50]}, {"shape": [2], "flat": [17, 53]}, {"shape": [2, 2], "flat": [5, 12, 21, 32]}].
- `FlatDepthFusion\run()`: {"shape": [2, 2], "flat": [6, 13, 22, 33], "output_passes": 1, "result_arrays": 1}.

```lmx
FlatDepth:
    return: @
    run:
        throws: copy(@`[*]`\throws) copy(@`*`\throws)
        [2][2]int: a := [1 2; 3 4]
        [2][2]int: b := [[5 6] [7 8]]
        return: (a [*] b; a .(1)[*] b; a * b)

FlatDepthFusion:
    return: @
    run:
        throws: copy(@fuse\throws) copy(@`*`\throws) copy(@`+`\throws)
        [2][2]int: a := [1 2; 3 4]
        [2][2]int: b := [[5 6] [7 8]]
        return: fuse(a * b + 1)
```

### Порядок сложения

[Полный исходник](inline_array_chains.lm3).

В `InlineChain` сначала вычисляется сумма чисел `a + b`. В `InlineMatrixChain` три матрицы формы 1 × 2 складываются операцией `[+]`, принимающей матрицы целиком. Последняя строится прямо в выражении. В обоих случаях сохраняется заданный порядок действий.

- `InlineChain\run()`: [17, 27].
- `InlineMatrixChain\run()`: {"shape": [1, 2], "flat": [111, 222]}.

```lmx
InlineChain:
    return: @
    run:
        throws: copy(@`+`\throws)
        int: a := 1
        int: b := 2
        int: d := 4
        return: a + b + [10 20] + d

InlineMatrixChain:
    return: @
    run:
        throws: copy(@`[+]`\throws)
        [1][2]int: arr0 := [1 2]
        [1][2]int: arr1 := [10 20]
        return: arr0 [+] arr1 [+] ([1][2]int: [100 200])
```

### Массив из одного элемента

[Полный исходник](negative/inline_singleton_mismatch.lm3).

Первое сложение векторов даёт `[11 22]`. Следующее требует одинаковой длины массивов, но слева два элемента, а справа один. В `[arr2]` единственный элемент содержит ссылку на весь `arr2`. Автоматического повторения этого элемента не происходит.

- `InlineSingletonMismatch\run()`: {"diagnostic": "translator if known, otherwise interpreter when reached", "catchable_lmx_exception": false}.

```lmx
InlineSingletonMismatch:
    return: @
    run:
        throws: copy(@`+`\throws)
        @: arr0 := [1 2]
        @: arr1 := [10 20]
        @: arr2 := [100 200]
        return: arr0 + arr1 + [arr2]
```

### Целая степень матрицы

[Полный исходник](integer_matrix_power.lm3).

[Метод возведения в степень](../../patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx) проверяет, что матрица квадратная, а тип и показатель подходят. При степени 0 результатом служит единичная матрица, даже если исходная необратима. При степени 1 возвращается самостоятельное значение.

Для отрицательной степени метод один раз решает уравнение `A X = I`, затем применяет то же возведение в степень последовательным делением показателя пополам. Операции `q / 2` и `q % 2` позволяют обработать и наименьшее целое, для которого смена знака вызвала бы переполнение. Его передают в `MinimumIntegerMatrixPower` с учётом разрядности типа `int`.

- `MatrixPowerValues\run()`: [{"shape": [2, 2], "flat": [1, 0, 0, 1], "fresh_value": true}, {"shape": [2, 2], "flat": [2, 1, 0, 3], "fresh_value": true}, {"shape": [2, 2], "flat": [4, 5, 0, 9], "fresh_value": true}, {"shape": [2, 2], "flat": [8, 19, 0, 27], "fresh_value": true}, {"shape": [2, 2], "flat": [32, 211, 0, 243], "fresh_value": true}].
- `NegativeMatrixPowers\run()`: [{"shape": [2, 2], "flat": [0.5, 0, 0, 0.25]}, {"shape": [2, 2], "flat": [0.125, 0, 0, 0.015625]}].
- `MinimumIntegerMatrixPower\run(exponent)`: {"input": "exponent is target machine int minimum", "shape": [2, 2], "flat": [1, 0, 0, 1], "negates_exponent": false}.
- `EmptyMatrixPower\run()`: [{"shape": [0, 0], "flat": [], "fresh_value": true}, {"shape": [0, 0], "flat": [], "fresh_value": true}, {"shape": [0, 0], "flat": [], "fresh_value": true}].

```lmx
# Whole integer powers use one shared binary order and preserve the input.
# MatrixPowerValues returns I, A, A^2, A^3 and A^5, each as a fresh VALUE.
MatrixPowerValues:
    return: @
    run:
        throws: copy(@`[**]`\throws)
        [2][2]int: a := [2 1; 0 3]
        return: (a [**] 0; a [**] 1; a [**] 2; a [**] 3; a [**] 5)

# A negative exponent uses one solve against identity before binary powers.
# The admitted machine-double profile returns exact binary fractions here.
NegativeMatrixPowers:
    return: @
    run:
        throws: copy(@`[**]`\throws)
        [2][2]double: a := [2 0; 0 4]
        return: (a [**] (-1); a [**] (-3))

# The harness supplies the target int minimum; no hard-coded width or negation.
# Identity stays identity for every admitted exponent, including MIN_INT.
MinimumIntegerMatrixPower:
    int: exponent
    return: @
    run:
        throws: copy(@`[**]`\throws)
        [2][2]double: a := [1 0; 0 1]
        return: a [**] exponent

# Complete empty shape is supplied by TYPE, not inferred from absent elements.
EmptyMatrixPower:
    return: @
    run:
        throws: copy(@`[**]`\throws)
        [0][0]double: a := []
        return: (a [**] 0; a [**] 1; a [**] (-1))
```

### Как читать массив в обратном порядке

[Полный исходник](matrix_bridge_models.lm3).

Модель создают через `merge(@Model, ())`, чтобы её поля можно было менять независимо от оригинала. Типы входят в пути графа. В `Tensor` два вхождения `@`, поэтому `view\[0]@\array` получает адрес массива `@values`, а `view\[1]@\access` указывает способ доступа. Размеры берутся из типа массива. Нулевой `access` сохраняет исходный порядок. В `ReverseMatrixView` реализация `MatrixReverseAxisAccessAPI` обращает порядок вдоль оси 1. При возврате модели ссылки на локальный массив остаются действительными.

- `ReverseMatrixView\make(reverseAxisAccess := @ProvidedReverseAxis)`: {"model": "BridgeData\\Tensor", "source_type": "[2][3]double", "declared_shape_source": "shared actual Array TYPE", "tensor_fields": ["array", "access"], "resolved_access": {"shape": [2, 3], "strides": [3, -1], "offset": 2, "reachable_range": [0, 5]}, "logical_flat": [3, 2, 1, 6, 5, 4], "native_admission": "REQUIRE_IMPLEMENTATION"}.
- `PlanarComplexVector\make()`: {"model": "BridgeData\\ComplexBuffer", "layout": "planar", "profile": "double", "component_shape": [2, 3], "logical_shape": [3], "real": [1, 2, 3], "imaginary": [10, 20, 30], "component_shape_source": "shared [2][3]double Array TYPE; Tensor.access=0"}.
- `SparseMatrixData\make()`: {"model": "BridgeData\\SparseMatrix", "format": "csr", "shape": [2, 3], "nnz": 3, "values": [10, 20, 30], "indices": [0, 2, 1], "pointers": [0, 2, 3], "dense_allocation": false}.

```lmx
# Ordinary DATA construction using core_catalog/types/common_models.lmx.
# Deep merge constructs independent writable fields; copy would share them.
# Array declarations are always initialized; only unspecified primitive formals
# remain uninit:T. Tensor borrows the original Array and its shared TYPE.
# Resize sets the destination length before exact-shape Array assignment.
# The supplied provider builds an admitted access context mapping axis j to
# extent-1-j. It reuses the source TYPE, retains the source, validates bounds,
# and returns an ordinary pointer. It is not a new sys export or a shape header.
MatrixReverseAxisAccessAPI :: (@: array; size_t: axis; return: @; throws: BridgeLowerError)

ReverseMatrixView:
    @MatrixReverseAxisAccessAPI: reverseAxisAccess
    return: @
    make:
        throws: BridgeLowerError
        [2][3]double: values := [1 2 3; 4 5 6]
        @: view := (merge(@BridgeData\Tensor, ()))
        view\[0]@\array := @values
        view\[1]@\access := reverseAxisAccess(array := @values, axis := 1)
        # Logical rows are [3 2 1] and [6 5 4]. Shape (2,3) remains in TYPE;
        # effective signed strides (3,-1), offset 2 belong to the access plan.
        return: view

# Two contiguous planes: real=[1,2,3], imaginary=[10,20,30].
# Logical complex shape (3); the component Tensor has shape (2,3).
PlanarComplexVector:
    return: @
    make:
        [2][3]double: values := [1 2 3; 10 20 30]
        @: view := (merge(@BridgeData\Tensor, ()))
        view\[0]@\array := @values
        # access=0 uses the source TYPE and its normal dense access plan.
        @: result := (merge(@BridgeData\ComplexBuffer, ()))
        result\@BridgeData\Tensor\components := view
        sys\resize(result\[0][]char\layout 6)
        result\[0][]char\layout := "planar"
        sys\resize(result\[1][]char\profile 6)
        result\[1][]char\profile := "double"
        return: result

# CSR rows [10,0,20] and [0,30,0], zero-based indices and nnz=3.
SparseMatrixData:
    return: @
    make:
        [3]double: values := [10 20 30]
        @: entries := (merge(@BridgeData\Buffer, ()))
        entries\@\array := @values
        entries\[1]size_t\count := 3
        @: result := (merge(@BridgeData\SparseMatrix, ()))
        sys\resize(result\[]char\format 3)
        result\[]char\format := "csr"
        result\[2]size_t\shape := ([2]size_t: [2 3])
        result\@\values := entries
        sys\resize(result\[0][]size_t\indices 3)
        result\[0][]size_t\indices := ([]size_t: [0 2 1])
        sys\resize(result\[1][]size_t\pointers 3)
        result\[1][]size_t\pointers := ([]size_t: [0 2 3])
        return: result
```
