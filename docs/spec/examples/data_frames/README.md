# DATA: собственная активация и сохранённые внешние кадры

Редакция 2026-11-30. Двенадцать канонических исходников проверяют правила
[DATA](../../LMX_semantics.ru.md#retained-data-frame), локалов CODE и чистого
графа. Значения ниже — **нормативные ожидания**. Production P0, компилятор
и runtime в этом архиве отсутствуют: все новые исполнения — **NOT_RUN**.
Сверка исходников, Markdown и тестовых копий проверяется отдельно.

<a id="own-and-retained-outer"></a>
## Что сохраняется

DATA вызова определяется настоящим parent выбранного CODE. Если в
сохранённом активном контексте уже есть DATA этого owner, его места
переиспользуются, в том числе соседними методами и рекурсией. Когда
такого активного DATA нет, создаётся новый. Внешние активные лексические
DATA сохраняются на любой глубине. При каждом вызове заново выполняется
весь механизм передачи аргументов, наложенный на эти общие места.
CODE-локалы, управление и результат каждого вызова остаются отдельными.
Кадр переиспользуется на code-уровне и глубже, кроме его локальной для
code части; это частный случай общего правила вложенности в code.
Ожидаемые аргументы по-прежнему определяются настоящим parent выбранного
CODE. Меняется только namespace (кадр): новый режим вызова и требование
явно передавать все поля DATA не вводятся.
Удаление старого fn не означает захват локалов вызывающего CODE.
Определения методов находятся внутри DATA, а не вводят вложенные функции
непосредственно в исполняемое тело.

В [001](001_own_and_retained_outer.lm3) Scope\Main меняет собственный x на 9.
Вызов C с тем же parent переиспользует x=9. Вызов Deep\read
имеет DATA-owner Deep и читает уже активный внешний x=9.
Результат Main — 99; WriteMain показывает запись в это внешнее место.
ExplicitMain передаёт C(2), поэтому после возврата общее x тоже равно 2;
его результат — 22. Пропущенный actual не сбрасывает готовое значение
к исходному default 5. Явный actual проходит обычный приём и записывает
общее место без последующего восстановления прежнего значения.

[002](002_multiple_depths.lm3) проверяет три уровня,
[003](003_sibling_branches.lm3) — соседние глубокие ветви,
[004](004_recursive_own_data.lm3) — рекурсию с общим DATA и отдельными CODE-локалами,
[005](005_independent_activations.lm3) — независимые внешние вызовы.
[006](006_inactive_intermediate.lm3) требует не создавать фиктивный кадр
неактивного промежуточного DATA. Отсутствие побочного эффекта его
инициализатора — одна проверка; отсутствие самой лишней активации —
отдельное наблюдение вызовов в будущем production runner.

[007](007_code_local_isolation.lm3) содержит положительную явную передачу
значения и ссылки на объект и отдельный отрицательный вызов, который
пытается неявно захватить локал CODE. Это разные наблюдения одного
принимаемого парсером источника; успешный положительный вызов не заменяет
проверку отказа отрицательного.

[008](008_raw_graph_modifiers.lm3) различает сырую запись графа и живое
const-место кадра. [009](009_primitive_graph_records.lm3) — самостоятельный
граф с неинициализированными и конечными примитивами: их поля ссылаются на
записи арены {type value}. Там нет придуманного public API для адресов
арены и нет выдуманного runtime-результата. Будущий runner проверяет
имеющиеся графовые записи и round-trip через настоящий graph codec.
[010](010_root_without_data.lm3) — настоящий CODE корня R0 с DATA=0.
[011](011_repeated_argument_binding.lm3) повторно проверяет позиционные и
именованные actuals и отказ приёма неподходящего типа в переиспользуемый DATA.
[012](012_code_local_and_raw_record.lm3) отличает собственный локал CODE=9
от чтения его исходного литерала 5 через явный графовый путь.

## Как запускать и проверять

Файлы с ролью DATA_FRAGMENT — подготовленные графовые объявления,
вызываемые обычным способом из уже работающего R0/обработчика теста.
Имя Main в 001 — обычное имя выбранного CODE, а не замена начального R0.
Файл 010 исполняется именно как исходный корень; 009 используется для
проверки графа и не получает искусственный entrypoint.

Нормативные наблюдения и роли перечислены в [cases.json](cases.json).
Точные копии для P0 находятся в tests/parser/current/data_frames, а
runtime-подготовки — в tests/l2/current/data_frames. Включение в текущие
P0 goldens допускается только после наблюдения настоящего парсера.

Синхронизация документации: `python docs/spec/examples/data_frames/register.py --docs-only` из LMX.
Проверка без записи: та же команда с `--check`. Без `--docs-only` регистратор
также готовит копии и pending-описания в tests. Это сверка файлов и
метаданных; она не выполняет и не эмулирует парсер, binder или runtime LMX.

<!-- generated-data-frame-sources:start -->

## Полные канонические исходники

### 001_own_and_retained_outer: Общий DATA и сохранённый внешний DATA

При вызове повторно используется активный DATA того же owner. Полный механизм аргументов выполняется при каждом вызове; CODE-локалы, управление и результат вызова отдельны.

Наблюдение `Scope\Main()`: ожидается 99. C и Main используют общий активный DATA Scope: оба чтения дают 9. Повторного применения исходного default 5 нет. Deep читает то же сохранённое внешнее место.

Наблюдение `Scope\WriteMain()`: ожидается 12. Deep\write записывает существующее место x в активном внешнем Scope. Исходный Scope\x остаётся 5.

Наблюдение `Scope\ExplicitMain()`: ожидается 22. Явный actual 2 заново проходит связывание и приём в общий DATA x. C возвращает 2; после возврата Main также видит 2. Автоматического восстановления 9 и copy-back нет.

```lmx
Scope:
    int: x 5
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
        int: ownRead C()
        int: outerRead Deep\read()
        return: ownRead * 10 + outerRead
    WriteMain:
        x := 9
        Deep\write()
        return: x
    ExplicitMain:
        x := 9
        int: supplied C(2)
        return: supplied * 10 + x
```

### 002_multiple_depths: Сохранение на нескольких уровнях

Три правильных лексических потомка последовательно меняют один активный внешний count; повторный проход использует тот же внешний кадр.

Наблюдение `Outer\run()`: ожидается 222. Два прохода прибавляют по 1 + 10 + 100. Внешний активный count сохраняется при проходе через три разных DATA-owner.

```lmx
Outer:
    int: count 0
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
    int: score 0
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

### 004_recursive_own_data: Рекурсия с общим DATA и отдельными CODE-локалами

Рекурсивные step переиспользуют активный DATA Sum и записывают очередной n через полный механизм actuals. Нужное прежнее n явно копируется в собственный CODE-локал savedN.

Наблюдение `Recursion\run()`: ожидается 64. Сумма сохранённых CODE-local savedN равна 6, вызовов четыре. После рекурсивного возврата общий n=0; проверка n!=0 отвергает ошибочную реализацию с новыми DATA-кадрами на каждом step. savedN каждой активации при этом сохраняется.

```lmx
Recursion:
    int: visits 0
    return: int
    Sum:
        int: n
        return: int
        step:
            visits := visits + 1
            int: savedN n
            if: savedN = 0
                return: 0
            int: tail step(savedN - 1)
            if: n != 0
                return: 80
            return: savedN + tail
        end: step
    end: Sum
    run:
        int: total Sum\step(3)
        return: total * 10 + visits
```

### 005_independent_activations: Независимые внешние активации

После завершения Counter\run активного DATA Counter больше нет. Следующий независимый вызов создаёт новый DATA; сохранение не является глобальным кэшем.

Наблюдение `Check\run()`: ожидается [2, 2, 0]. Два независимых вызова дают 2 и 2; сырой графовый Counter\count по-прежнему содержит 0.

```lmx
Counter:
    int: count 0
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
        int: first Counter\run()
        int: second Counter\run()
        return: (first second Counter\count)
```

### 006_inactive_intermediate: Пропуск неактивного промежуточного DATA

Вызван сразу Middle\Deep\read; Middle не исполняется и не получает фиктивную активацию ради заполнения цепочки.

Наблюдение `Outer\run()`: ожидается [7, 0]. Deep читает 7 из живого Outer; выражение инициализации unused не исполняется. Проверка вызовов ниже отдельно требует отсутствия синтетической активации Middle.

```lmx
Probe:
    int: evaluations 0

Initializer:
    return: int
    run:
        Probe\evaluations := Probe\evaluations + 1
        return: 77

Outer:
    int: value 3
    return: @
    Middle:
        int: unused Initializer\run()
        Deep:
            return: int
            read:
                return: value
            end: read
        end: Deep
    end: Middle
    run:
        Probe\evaluations := 0
        value := 7
        int: observed Middle\Deep\read()
        return: (observed Probe\evaluations)
```

### 007_code_local_isolation: Локал CODE и явная передача

Непомеченный локал CODE не захватывается вызываемым методом. Явная передача значения и ссылки на объект остаётся обычной. Изменяемый объект создаётся через merge(@Object; ()), поэтому запись не изменяет модель Object.

Наблюдение `Positive\run()`: ожидается [9, 9, 7]. Локал local=9 скопирован в собственный формал value; явно переданный объект изменён через state\value. Это не захват места local.

Наблюдение `MissingLocal\run()`: ожидается обычный отказ. hidden объявлен только внутри CODE run. helper не может найти его как неявно захваченный лексический локал; ожидается обычный отказ разрешения имени, а не конкретный выдуманный код диагностики.

```lmx
ReadArgument:
    int: value
    return: int
    read:
        return: value

Object:
    int: value 0

WriteObject:
    @: state
    return: int
    write:
        state\value := 7
        return: state\value

Positive:
    return: @
    run:
        int: local 9
        int: received ReadArgument\read(local)
        @: object (merge(@Object; ()))
        WriteObject\write(object)
        return: (local received object\value)

MissingLocal:
    return: int
    helper:
        return: hidden
    run:
        int: hidden 9
        return: helper()
```

### 008_raw_graph_modifiers: Чистый граф, модификатор и живой кадр

const остаётся обычным графовым узлом; его смысл не запрещает запись сырого графа. Живое место кадра и исходная запись различаются.

Наблюдение `Check\run()`: ожидается [5, 8, 9]. Собственное const-место Model\inspect содержит 5; значение поля в графе изменено до 8 по имени, затем до 9 по номеру вхождения имени value. Граф восстанавливается до 5. Физический адресный слот Structure здесь не изменяется.

```lmx
Model:
    const:
        int: value 5
    return: int
    inspect:
        Model\const\value := 8
        return: value

Check:
    return: @
    run:
        Model\const\value := 5
        int: live Model\inspect()
        int: named Model\const\value
        Model\const\[0]value := 9
        int: occurrence Model\const\[0]value
        Model\const\value := 5
        return: (live named occurrence)
```

### 009_primitive_graph_records: Примитивы в арене

Это чистый граф для проверки P0/fromLmx и graph codec; у него намеренно нет исполняемой функции проверки.

```lmx
PrimitiveData:
    int: empty
    int: zero 0
    int: seven 7
    const:
        int: fixed 11
```

### 010_root_without_data: R0 без DATA

Настоящий исполняемый корень: локальные объявления и вычисления CODE, без искусственного parent, Main и result declaration.

Наблюдение `R0`: ожидается 8. Корень имеет DATA=0; результат исполнения исходника — последнее выражение local. Объявление return для корня не создаётся.

```lmx
int: local 7
local := local + 1
local
```

### 011_repeated_argument_binding: Повторный приём аргументов в общий DATA

Позиционные и именованные actuals обрабатываются при каждом вызове. Готовое пропущенное место сохраняется, а явный actual заменяет общее место после обычного приёма.

Наблюдение `SharedArguments\positional()`: ожидается 2323. inspect(2;3) получает и сохраняет общий x=2,y=3; оба чтения в вызываемом и после возврата дают 23.

Наблюдение `SharedArguments\named()`: ожидается 9494. inspect(y:=4) сохраняет готовое общее x=9 и принимает y=4; оба чтения дают 94.

Наблюдение `SharedArguments\refused()`: ожидается обычный отказ. Повторное использование DATA не пропускает проверку int-приёма для явно переданной строки. Ожидается обычный отказ приёма, без придуманного диагностического кода и без нового обещания атомарности всего набора actuals.

```lmx
SharedArguments:
    int: x 5
    int: y 7
    return: int
    inspect:
        return: x * 10 + y
    positional:
        x := 9
        y := 8
        int: observed inspect(2; 3)
        return: observed * 100 + x * 10 + y
    named:
        x := 9
        y := 8
        int: observed inspect(y := 4)
        return: observed * 100 + x * 10 + y
    refused:
        x := 9
        y := 8
        return: inspect("not an int"; 3)
```

### 012_code_local_and_raw_record: Явный путь к исходной записи CODE

Общий DATA не публикует локальное место исполняемого CODE. Явный путь к записи метода читает чистый граф с исходным литералом.

Наблюдение `CodeGraph\run()`: ожидается 95. Живой CODE-local local равен 9; readSource читает исходную запись local=5 по явному графовому пути. Это не доступ к месту приостановленного вызывающего CODE.

```lmx
CodeGraph:
    return: int
    readSource:
        return: CodeGraph\run\local
    run:
        int: local 5
        local := 9
        int: sourceValue readSource()
        return: local * 10 + sourceValue
```

<!-- generated-data-frame-sources:end -->
