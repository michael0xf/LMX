# Как `context` выбирает значение по имени

Вызов `read()` может получить число 12 из `x` вызывающего метода.
Для этого у принимающего параметра пишут `context: int: x`.
Тип известен до поиска значения. Если его выбирает программа, подойдут
`context: T: x` при объявленном `lmx: T` и `context: type(sample): x`.
Само по себе объявление `T: x` не даёт разрешения искать имя у вызывающего.

В данных метода (`DATA`) такое объявление задаёт параметр, а в теле (`CODE`) — локальную переменную.
В обоих случаях вызов владеет своим местом. Меняя полученное значение, он сохраняет исходное поле вызывающего.

Для записи непосредственно в найденное поле разрешение требуется с обеих сторон.
У самого источника тоже должен стоять `context`. Сохраняются обычные требования
к типу, инициализации, времени жизни и доступности записи.
Для явного пути или переданной ссылки действуют обычные правила доступа.

## Три способа получить одно и то же число

В примере 008 поле `value` объявлено без начального значения.
Вызов `run` записывает в свой кадр число 7.

- При явной передаче `read(value := value)` число поступает как аргумент.
- У `FrameValueReader\read()` поиск одноимённого поля разрешает `context`.
- В `LexicalFrameValue` оба метода используют одну шапку. Вызываемый метод
  `read()` получает текущее значение из активного лексического кадра `run`.

Во всех трёх случаях в графе остаётся исходное объявление. В [примерах кадров](../data_frames/README.md)
показан и случай свободного имени, когда собственного места у вложенного метода нет.

[Правила контекстного поиска](../../LMX_semantics.ru.md#context-binding) ·
[Запись в выбранное поле](../../LMX_semantics.ru.md#context-write-permission) ·
[Типы объявлений](../../TYPE_DECLARATION_FORMS.md#context-computed-type)

## Примеры и ожидаемые результаты

Файлы содержат фрагменты для обычного вызова из программы. Приведённые ниже ожидания
относятся к семантике языка. [Сверка копий](doc_examples/README.md) проверяет текст исходников.

<!-- generated-dynamic-binding-sources:start -->

| Исходник | Что проверяем | Ожидание |
|---|---|---|
| [001_typed_own.lm3](001_typed_own.lm3) | Параметр `context: int: x` принадлежит вызову | 95 |
| [002_computed_formal.lm3](002_computed_formal.lm3) | Параметр получает тип из `T` | 8, 13 |
| [003_computed_local.lm3](003_computed_local.lm3) | Локальная переменная получает тип из `type(sample)` | 95 |
| [004_external_place.lm3](004_external_place.lm3) | Запись в поле вызывающего через внешнее объявление | 9 |
| [005_lexical_and_default.lm3](005_lexical_and_default.lm3) | Лексическая связь, собственное значение и явный аргумент | 10, 7, 20 |
| [006_unmarked_missing.lm3](006_unmarked_missing.lm3) | Одного совпадения имён недостаточно | Отказ |
| [007_source_write_permission.lm3](007_source_write_permission.lm3) | Чтение и запись в поле без `context` | 5, Отказ |
| [008_frame_value_binding.lm3](008_frame_value_binding.lm3) | Значение активного кадра при неизменном графе | 77, 7, 1 |
| [009_uninit_graph_write_rejected.lm3](009_uninit_graph_write_rejected.lm3) | У неинициализированного листа нет места для записи значения | Отказ |

## 001_typed_own · Параметр `context: int: x` принадлежит вызову

Вызов `RunTypedOwn\run()`. Ожидается `95`. Вызов получает число 5 и меняет своё `x` на 9. У вызывающего остаётся 5. Первая цифра результата показывает значение после записи, вторая — исходное значение у вызывающего.

```lmx
TypedInput:
    context: int: x
    return: int
    write:
        x := 9
        return: x

RunTypedOwn:
    return: int
    run:
        int: x := 5, received := TypedInput\write()
        return: received * 10 + x
```

## 002_computed_formal · Параметр получает тип из `T`

Вызов `RunComputedActual\run()`. Ожидается `8`. Первый аргумент задаёт `T` равным `int`. Второй явно даёт `x` значение 7. Одноимённое поле вызывающего со значением 100 не используется.

Вызов `RunComputedSource\run()`. Ожидается `13`. Первый аргумент задаёт `T` равным `int`. Второй опущен. По разрешению `context` метод получает в своё `x` значение 12 от вызывающего и прибавляет единицу.

```lmx
ComputedInput:
    lmx: T
    context: T: x
    return: T
    read:
        return: x + 1

RunComputedActual:
    return: int
    run:
        int: x := 100
        return: ComputedInput\read(type(x) 7)

RunComputedSource:
    return: int
    run:
        int: x := 12
        return: ComputedInput\read(type(x))
```

## 003_computed_local · Локальная переменная получает тип из `type(sample)`

Вызов `RunComputedLocal\run()`. Ожидается `95`. У `LocalReader` один вход `sample`. При достижении объявления в CODE тип локального `x` уже определён по `sample`. `context` разрешает взять значение 5 из вызывающего кадра. Прибавление 4 меняет только локальную переменную.

```lmx
LocalReader:
    int: sample
    return: int
    read:
        context: type(sample): x
        x := x + 4
        return: x

RunComputedLocal:
    return: int
    run:
        int: x := 5, received := LocalReader\read(x)
        return: received * 10 + x
```

## 004_external_place · Запись в поле вызывающего через внешнее объявление

Вызов `RunExternalPlace\run()`. Ожидается `9`. У `write` нет собственного `x` в `Worker`. Принимающее объявление лежит в `ExternalContext` выше `Worker`. У источника тоже указан `context`. Запись меняет выбранное поле вызывающего сразу.

```lmx
ExternalContext:
    context: int: x
    Worker:
        write:
            x := 9

RunExternalPlace:
    return: int
    run:
        context: int: x := 5
        ExternalContext\Worker\write()
        return: x
```

## 005_lexical_and_default · Лексическая связь, собственное значение и явный аргумент

Вызов `RunLexical\run()`. Ожидается `10`. Обычное лексическое объявление даёт число 10. Одноимённое `x` вызывающего со значением 21 на результат не влияет.

Вызов `RunDefault\run()`. Ожидается `7`. У параметра есть собственное начальное значение 7. Искать источник в вызывающем кадре не требуется.

Вызов `RunDefaultActual\run()`. Ожидается `20`. Явное число 20 заменяет начальное значение параметра в этом вызове.

```lmx
LexicalSource:
    int: x := 10
    Reader:
        return: int
        read:
            return: x

WithDefault:
    context: int: x := 7
    return: int
    read:
        return: x

RunLexical:
    return: int
    run:
        int: x := 21
        return: LexicalSource\Reader\read()

RunDefault:
    return: int
    run:
        int: x := 21
        return: WithDefault\read()

RunDefaultActual:
    return: int
    run:
        int: x := 21
        return: WithDefault\read(20)
```

## 006_unmarked_missing · Одного совпадения имён недостаточно

Вызов `RunUnmarkedMissing\run()`. Ожидается отказ. У параметра нет значения, общей с вызывающим лексической связи и разрешения `context`. Возврат требует `int`. Отказ происходит при потреблении значения.

```lmx
PlainInput:
    int: x
    return: int
    read:
        return: x

RunUnmarkedMissing:
    return: int
    run:
        int: x := 21
        return: PlainInput\read()
```

## 007_source_write_permission · Чтение и запись в поле без `context`

Вызов `RunUnmarkedRead\run()`. Ожидается `5`. У вызывающего объявлено `int: x := 5`. Для чтения достаточно `context` у получателя.

Вызов `RunUnmarkedWrite\run()`. Ожидается отказ. У выбранного поля вызывающего нет `context`. Прямая запись отклоняется. Поиск другого источника и запись при выходе из метода не производятся.

```lmx
ExternalReadWrite:
    context: int: x
    Worker:
        return: int
        read:
            return: x
        write:
            x := 9
            return: x

RunUnmarkedRead:
    return: int
    run:
        int: x := 5
        return: ExternalReadWrite\Worker\read()

RunUnmarkedWrite:
    return: int
    run:
        int: x := 5
        return: ExternalReadWrite\Worker\write()
```

## 008_frame_value_binding · Значение активного кадра при неизменном графе

Вызов `FrameValueCaller\run()`. Ожидается `77`. После `value := 7` число находится в кадре. В одном вызове его передаёт `context`, в другом — явный аргумент. Исходный граф сохраняет неинициализированное объявление.

Вызов `LexicalFrameValue\run()`. Ожидается `7`. У `read` и `run` свои места `value`. Вызов `read()` получает текущее число 7 из активного лексического кадра `run` без модификатора.

Вызов `BindingChecks\check()`. Ожидается `1`. Проверка вызывает оба метода и возвращает 1, если получила 77 и 7.

```lmx
FrameValueReader:
    context: int: value
    return: int
    read:
        return: value

FrameValueCaller:
    int: value
    return: int
    run:
        value := 7
        int:
            bound := FrameValueReader\read()
            direct := FrameValueReader\read(value := value)
        return: bound * 10 + direct

LexicalFrameValue:
    int: value
    return: int
    read:
        return: value
    run:
        value := 7
        return: read()

BindingChecks:
    return: int
    check:
        if: FrameValueCaller\run() != 77
            return: 0
        if: LexicalFrameValue\run() != 7
            return: 0
        return: 1
```

## 009_uninit_graph_write_rejected · У неинициализированного листа нет места для записи значения

Вызов `UninitializedGraphTarget\refused()`. Ожидается отказ. Запись `value := 7` меняет локальное место кадра. Явный путь к исходному неинициализированному листу не даёт места для записи полезных байтов. Проверяется именно отказ этой операции.

```lmx
# Expected ordinary refusal of the reached graph write, not a P0 syntax error.
UninitializedGraphTarget:
    int: value
    return: int
    refused:
        value := 7
        UninitializedGraphTarget\int\value := value
        return: value
```
