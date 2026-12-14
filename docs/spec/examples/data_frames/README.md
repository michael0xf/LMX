# Где метод меняет переменную

[Кадр вызова](../../LMX_semantics.ru.md#retained-data-frame) хранит аргументы и локальные переменные этого вызова. Шапку аргументов можно записать один раз для нескольких методов. Чтобы определить владельца переменной, мысленно выпишите эту шапку над каждым методом.

<a id="own-and-retained-outer"></a>
## Что сохраняется

В [первом примере](001_own_and_retained_outer.lm3) исходное `Scope\int\x` равно `5`. Вызов `Main` присваивает своему `x` число `9`. У `C` есть такой же вход, который он получает автозаполнением. У `Deep\read` нет собственного `x`, поэтому чтение обращается к внешнему месту. Оба чтения дают `9`, а запись сразу показывает разницу.

| Вызов в примере | Источник `x` | Внешний `x` после вызова |
|---|---|---:|
| `change()` | Собственный вход получает `9` и меняется на `10` | 9 |
| `change(7)` | Собственный вход получает `7` и меняется на `10` | 9 |
| `Deep\write()` | Свободное имя обозначает внешнее место | 12 |
| `Shadow\change()` | В `Shadow` объявлен собственный `x` | 9 |

Дополнительная пара `CheckMissing` и `CheckZero` различает источник значения и сам факт подачи. Достигнутая строка `required: x` отвергает вызов без аргумента. Явная передача нуля проходит.

## Вложенные и независимые вызовы

[002](002_multiple_depths.lm3) проверяет три уровня,
[003](003_sibling_branches.lm3) — соседние глубокие ветви,
[004](004_recursive_own_data.lm3) — собственный аргумент рекурсии и внешний счётчик,
[005](005_independent_activations.lm3) — независимые внешние вызовы.
[006](006_inactive_intermediate.lm3) требует не создавать фиктивный кадр
неактивного промежуточного DATA. Поэтому вызывать инициализатор пропущенного уровня тоже не нужно.

[007](007_code_local_isolation.lm3) показывает, почему локальное значение или ссылку на объект передают явно.
При попытке получить локальную переменную другого вызова по одному имени ожидается отказ.

[008](008_raw_graph_modifiers.lm3) и [012](012_code_local_and_raw_record.lm3) различают исходную запись программы
и текущее значение. Например, после изменения локальной переменной в ней хранится 9, а в исходной записи остаётся 5. В этих примерах выбор вхождения через `(i)имя` — целевая форма, ожидающая реализации P0 и проверки; приведённые значения — ожидания, не результаты новых запусков.
[009](009_primitive_graph_records.lm3) показывает сами записи типа и значения.
[010](010_root_without_data.lm3) показывает тело корневой программы без собственных полей данных.
В [011](011_repeated_argument_binding.lm3) сравните, как заполняются собственные аргументы при передаче аргументов
по позиции и по имени и что происходит при несовпадении типа.

[Входы и результаты](cases.json) позволяют проследить это различие для каждого примера.

<!-- generated-data-frame-sources:start -->

## Полные канонические исходники

### 001_own_and_retained_outer: Собственное место и внешний владелец

Методы Scope имеют общую шапку с входом x. Каждый вызов получает свой x. У Deep такого входа нет. Имена в Deep лексически связаны с внешним Scope.

Наблюдение `Scope\Main()`: ожидается 99. C получает 9 при автозаполнении собственного входа, Deep читает 9 во внешнем месте. Одна пара чтений не различает эти два способа.

Наблюдение `Scope\WriteMain()`: ожидается 12. Deep\write присваивает 12 внешнему x, доступному в WriteMain. В графе Scope\int\x по-прежнему равно 5.

Наблюдение `Scope\ExplicitMain()`: ожидается 29. C(2) вернул 2. После возврата у ExplicitMain осталось 9. Итого 2 * 10 + 9 = 29.

Наблюдение `Scope\Omitted()`: ожидается 99. change() получает 9, меняет собственный x на 10 и возвращает прежнее число. В Omitted осталось 9.

Наблюдение `Scope\Supplied()`: ожидается 79. change(7) получает 7 и присваивает собственному x. В Supplied осталось 9.

Наблюдение `Scope\Shadowed()`: ожидается 9. В Shadow объявлен свой x. Присваивание в Shadow\change оставляет внешнюю девятку в покое.

Наблюдение `Scope\CheckMissing()`: ожидается обычный отказ. Достигнутая проверка required: x отвергает пропуск даже при наличии значения 9 в кадре.

Наблюдение `Scope\CheckZero()`: ожидается 0. Явно поданный ноль удовлетворяет required.

```lmx
Scope:
    int: x := 5
    return: int
    C:
        return: x
    Deep:
        return: int
        read:
            return: x
        write:
            x := 12
            return: x
        end: write
    end: Deep
    Main:
        x := 9
        int: ownRead := C(), outerRead := Deep\read()
        return: ownRead * 10 + outerRead
    WriteMain:
        x := 9
        Deep\write()
        return: x
    ExplicitMain:
        x := 9
        int: supplied := C(2)
        return: supplied * 10 + x
    change:
        int: before := x
        x := 10
        return: before
    Omitted:
        x := 9
        int: before := change()
        return: before * 10 + x
    Supplied:
        x := 9
        int: before := change(7)
        return: before * 10 + x
    Shadow:
        int: x
        return: int
        change:
            x := 10
            return: x
        end: change
    end: Shadow
    Shadowed:
        x := 9
        Shadow\change()
        return: x
    requireHere:
        required: x
        return: x
    CheckMissing:
        x := 9
        return: requireHere()
    CheckZero:
        x := 9
        return: requireHere(0)
```

### 002_multiple_depths: Сохранение на нескольких уровнях

Три правильных лексических потомка последовательно меняют один активный внешний count; повторный проход использует тот же внешний кадр.

Наблюдение `Outer\run()`: ожидается 222. Два прохода прибавляют по 1 + 10 + 100. Внешний активный count сохраняется при проходе через три разных DATA-owner.

```lmx
Outer:
    int: count := 0
    return: int
    LevelOne:
        LevelTwo:
            LevelThree:
                step:
                    count := count + 100
                end: step
            end: LevelThree
            step:
                count := count + 10
                LevelThree\step()
            end: step
        end: LevelTwo
        step:
            count := count + 1
            LevelTwo\step()
        end: step
    end: LevelOne
    run:
        LevelOne\step()
        LevelOne\step()
        return: count
```

### 003_sibling_branches: Соседние глубокие ветви

Две разные глубокие ветви видят один активный общий лексический предок.

Наблюдение `Branches\run()`: ожидается 12. Left, Right, Left меняют score соответственно на 1, 10, 1; выход из ветви не восстанавливает копию общего места.

```lmx
Branches:
    int: score := 0
    return: int
    Left:
        Deep:
            add:
                score := score + 1
            end: add
        end: Deep
        run:
            Deep\add()
        end: run
    end: Left
    Right:
        Deep:
            add:
                score := score + 10
            end: add
        end: Deep
        run:
            Deep\add()
        end: run
    end: Right
    run:
        Left\run()
        Right\run()
        Left\run()
        return: score
```

### 004_recursive_own_data: Рекурсия с собственными аргументами

У каждого step собственный n. Внешний visits меняют все четыре вызова. Локальная копия savedN нужна для проверки равенства после возврата.

Наблюдение `Recursion\run()`: ожидается 64. После возврата из вложенного вызова n = savedN. Сумма 3 + 2 + 1 равна 6, visits равно 4. Проверка отклоняет перезапись приостановленного входа.

```lmx
Recursion:
    int: visits := 0
    return: int
    Sum:
        int: n
        return: int
        step:
            visits := visits + 1
            int: savedN := n
            if: savedN = 0
                return: 0
            int: tail := step(savedN - 1)
            if: n != savedN
                return: 80
            return: n + tail
        end: step
    end: Sum
    run:
        int: total := Sum\step(3)
        return: total * 10 + visits
```

### 005_independent_activations: Независимые внешние активации

Два независимых вызова начинают со значения, описанного в графе.

Наблюдение `Check\run()`: ожидается [2, 2, 0]. В каждом вызове получено 2. В графе Counter\int\count остаётся 0.

```lmx
Counter:
    int: count := 0
    return: int
    Child:
        add:
            count := count + 1
        end: add
    end: Child
    run:
        Child\add()
        Child\add()
        return: count

Check:
    return: @
    run:
        int: first := Counter\run(), second := Counter\run()
        return: (first second Counter\int\count)
```

### 006_inactive_intermediate: Пропуск неактивного промежуточного DATA

Вызов Middle\Deep\read пропускает неактивное DATA Middle. Если бы сработал инициализатор unused, метод Probe\initialize увеличил бы счётчик через node\int\evaluations.

Наблюдение `Outer\run()`: ожидается [7, 0]. Deep читает 7 из живого Outer; выражение инициализации unused не исполняется. Проверка вызовов ниже отдельно требует отсутствия синтетической активации Middle.

```lmx
Probe:
    int: evaluations := 0
    return: int
    initialize:
        node\int\evaluations += 1
        return: 77

Outer:
    int: value := 3
    return: @
    Middle:
        int: unused := Probe\initialize()
        Deep:
            return: int
            read:
                return: value
            end: read
        end: Deep
    end: Middle
    run:
        Probe\int\evaluations := 0
        value := 7
        int: observed := Middle\Deep\read()
        return: (observed Probe\int\evaluations)
```

### 007_code_local_isolation: Локал CODE и явная передача

Вызываемый метод не видит обычную локальную переменную вызывающего кода. Positive\run передаёт число в ReadArgument\read и указатель на безымянную структуру в WriteObject\write.

Наблюдение `Positive\run()`: ожидается [9, 9, 7]. Вход value получает значение 9. Переданная ссылка позволяет изменить поле state\int\value в объекте.

Наблюдение `MissingLocal\run()`: ожидается обычный отказ. hidden объявлен только внутри CODE run. helper не может найти его как неявно захваченный лексический локал; ожидается обычный отказ разрешения имени, а не конкретный выдуманный код диагностики.

```lmx
ReadArgument:
    int: value
    return: int
    read:
        return: value

WriteObject:
    @: state
    write:
        state\int\value := 7

Positive:
    return: @
    run:
        int: local := 9, received := ReadArgument\read(local)
        @: object := (int: value := 0)
        WriteObject\write(object)
        return: (local received object\int\value)

MissingLocal:
    return: int
    helper:
        return: hidden
    run:
        int: hidden := 9
        return: helper()
```

### 008_raw_graph_modifiers: Чистый граф, модификатор и живой кадр

const остаётся обычным графовым узлом; его смысл не запрещает запись сырого графа. Живое место кадра и исходная запись различаются. Выбор вхождения `(0)value` требует нового P0 и остаётся ожидающей реализации и проверки формой.

Наблюдение `Check\run()`: ожидается [5, 8, 9]. Собственное const-место Model\inspect содержит 5; значение поля в графе изменено до 8 по имени, затем до 9 по номеру вхождения имени value. Граф восстанавливается до 5. Физический адресный слот Structure здесь не изменяется.

```lmx
Model:
    const:
        int: value := 5
    return: int
    inspect:
        Model\const\int\value := 8
        return: value

Check:
    return: @
    run:
        Model\const\int\value := 5
        int:
            live := Model\inspect()
            named := Model\const\int\value
        Model\const\int\(0)value := 9
        int: occurrence := Model\const\int\(0)value
        Model\const\int\value := 5
        return: (live named occurrence)
```

### 009_primitive_graph_records: Примитивы в арене

Это чистый граф для проверки P0/fromLmx и graph codec; у него намеренно нет исполняемой функции проверки.

```lmx
PrimitiveData:
    int:
        empty
        zero := 0
        seven := 7
    const:
        int: fixed := 11
```

### 010_root_without_data: R0 без DATA

Настоящий исполняемый корень: локальные объявления и вычисления CODE, без искусственного parent, Main и result declaration.

Наблюдение `R0`: ожидается 8. Корень имеет DATA=0; результат исполнения исходника — последнее выражение local. Объявление return для корня не создаётся.

```lmx
int: local := 7
local := local + 1
local
```

### 011_repeated_argument_binding: Повторный приём аргументов при общей шапке

В каждом вызове inspect явные аргументы заполняют собственные места. Пропущенный x получает текущее значение вызывающего по лексической связи.

Наблюдение `SharedArguments\positional()`: ожидается 2398. inspect(2 3) возвращает 23. В positional остаются x = 9 и y = 8. Получается 23 * 100 + 98.

Наблюдение `SharedArguments\named()`: ожидается 9498. inspect(y := 4) получает 9 для x и 4 для y. В named остаются x = 9 и y = 8. Получается 94 * 100 + 98.

Наблюдение `SharedArguments\refused()`: ожидается обычный отказ. Строка не удовлетворяет требованию int. Явная передача не обходит проверку типа.

```lmx
SharedArguments:
    int: x := 5, y := 7
    return: int
    inspect:
        return: x * 10 + y
    positional:
        x := 9
        y := 8
        int: observed := inspect(2 3)
        return: observed * 100 + x * 10 + y
    named:
        x := 9
        y := 8
        int: observed := inspect(y := 4)
        return: observed * 100 + x * 10 + y
    refused:
        x := 9
        y := 8
        return: inspect("not an int" 3)
```

### 012_code_local_and_raw_record: Явный путь к исходной записи CODE

Локальное присваивание меняет значение текущего вызова. Явный путь читает исходную запись. Выбор вхождения `(0)int` требует нового P0 и остаётся ожидающей реализации и проверки формой.

Наблюдение `CodeGraph\run()`: ожидается 95. В кадре `run` у `local` значение 9. Вызов `readSource()` читает 5 по пути `CodeGraph\run\(0)int\local`. Второе вхождение `(1)int` содержит `sourceValue`.

```lmx
CodeGraph:
    return: int
    readSource:
        return: CodeGraph\run\(0)int\local
    run:
        int: local := 5
        local := 9
        int: sourceValue := readSource()
        return: local * 10 + sourceValue
```

<!-- generated-data-frame-sources:end -->
