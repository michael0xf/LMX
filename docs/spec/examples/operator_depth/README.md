# Глубина поэлементного обхода

Представьте матрицу из двух строк и двух столбцов. Что получит операция за один вызов, строку или число?
Это определяет глубина обхода `depth`. Значение 1 выбирает строки. Значение 2 выбирает числа.
Ноль обозначает максимальную глубину и здесь даёт тот же результат, что и 2.

Ранг массива равен числу его осей. Если из `K` осей пройти `N`, на вход операции попадёт значение ранга `K − N`.
Например, для обработки строки как единого целого нужен метод, который умеет принимать вектор.
После выбора строки обход автоматически не повторяется.

В записи `a .(1)+ b` значение глубины задают перед знаком операции. У операции между двумя значениями
есть левый и правый аргументы, у префиксной операции только правый, у суффиксной только левый.
Если глубина опущена, её определяют правила [выбранной операции](../../OPERATOR_DEPTH.ru.md).
Одноимённая переменная вызывающего на выбор не влияет.

<!-- generated-source-blocks:start -->

## Полные листинги

### 001_nested_values.lm3

Плоский Array формы 2×2; depth=0 выбирает скалярные ячейки, сохраняет форму и допускает исходный скаляр 10.

```lmx
Example:
    return: @
    run:
        throws: copy(@`+`\throws)
        [2][2]int: rows [1 2; 3 4]
        return: rows + 10
```

### 002_assignment_levels.lm3

Обычный := сохраняет RHS перестановки до записи; последующее присваивание скалярному a меняет одно место.

```lmx
Example:
    return: @
    run:
        throws: copy(@`:=`\throws)
        int: a 1
        int: b 2
        int: c 3
        (a b c) := (b c a)
        a := 9
        return: (a b c)
```

### 003_custom_dynamic_depth.lm3

Раздельные infix left/depth/right и prefix depth/right; один right, явное выражение depth получается один раз.

```lmx
DepthProbe:
    @: left
    int: depth
    @: right
    const: int: PRIORITY sys\priority("+")
    return: int
    apply:
        return: depth

PrefixDepthProbe:
    int: depth
    @: right
    const: int: PRIORITY sys\priority("+")
    return: int
    apply:
        return: depth

DepthSource:
    int: calls 0
    return: int
    get:
        DepthSource\calls += 1
        return: 1 + 9

Example:
    return: @
    run:
        DepthSource\calls := 0
        int: infix 5 .(DepthSource\get())DepthProbe\apply 6
        int: prefix (.(1 + 9)PrefixDepthProbe\apply 5)
        int: receiver DepthProbe\apply(left := 5, depth := 10, right := 6)
        return: (infix prefix receiver DepthSource\calls)
```

### 004_receiver_depth.lm3

Ресивер + получает именованный depth=0; точное имя не содержит декораций.

```lmx
Example:
    return: @
    run:
        throws: copy(@`+`\throws)
        [2][2]int: rows [1 2; 3 4]
        return: `+`(rows, 10, depth := 0)
```

### 005_lazy_depth.lm3

Невостребованные ветви не получают выражение depth и не вызывают эффектов.

```lmx
DepthSource:
    int: calls 0
    return: int
    get:
        DepthSource\calls += 1
        return: 1

Example:
    return: @
    run:
        throws: copy(@`+`\throws)
        DepthSource\calls := 0
        int: conjunction 0 && (5 .(DepthSource\get())+ 6)
        int: disjunction 1 || (5 .(DepthSource\get())+ 6)
        int: chosen 1 ? 42 : (5 .(DepthSource\get())+ 6)
        return: (conjunction disjunction chosen DepthSource\calls)
```

<!-- generated-source-blocks:end -->
