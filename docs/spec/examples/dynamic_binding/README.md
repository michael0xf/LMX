# Dynamic: полные объявления, чтение и запись в обычные места

Редакция 2026-11-30. Здесь девять конкретных LMX-исходников и пятнадцать нормативных наблюдений. **Production parser, translator и runtime не запускались (NOT_RUN)**. Локальный `doc_examples` содержит зеркала и координаты, а не свидетельство исполнения. Каждый entrypoint — обычный вызов из уже работающего R0/тестового обработчика, не особая точка запуска языка.

Принимающий `dynamic` разрешает контекстный поиск. Обычные поля caller предоставляют чтение и заполнение собственного места без модификаторов. Непосредственную динамическую запись в выбранное caller-place разрешает `dynamic` у исходного поля, причём только там, где допустима соответствующая обычная лексическая запись. Приём типа, const/immutable, инициализация и время жизни сохраняют прежние правила. Отказ записи не меняет выбранное место, не создаёт копию и не вводит copy-back. Явные пути и явно переданные ссылки сохраняют обычные правила записи без дополнительного source dynamic.

`dynamic: int: x` фиксирует int и разрешает динамику. `dynamic: x` — полное объявление с вычисляемым типом и разрешением динамического связывания в одной форме; отдельного нединамического аналога такого объявления нет. В настоящем DATA/parent это формальный вход, в CODE — own local. Тип вычисляется по обычным правилам из допущенного actual/выбранного источника; `@` не подставляется. Заполнение own formal/local не делает его алиасом даже при dynamic у caller.

В вызовах ничего не меняется, кроме модификаторных ограничений: прежняя политика инвертируется, динамическое связывание по умолчанию не разрешено получателю, а прежний private удалён. Выбор вызова, namespace/кадр, уровни объявлений, resolver и владение местами остаются обычными. Для простых вспомогательных функций используются явные аргументы. Одноимённые поля в этих случаях — контрольные данные для проверки связывания; явная передача scale/bias показана в [fused_update](../array_expressions/fused_update.lm3).

| Источник | Проверяемое правило | Ожидание |
| --- | --- | --- |
| [001_typed_own.lm3](001_typed_own.lm3) | Типизированный dynamic-вход остаётся собственным | 95 |
| [002_computed_formal.lm3](002_computed_formal.lm3) | dynamic без явного типа объявляет формальный вход | 8, 13 |
| [003_computed_local.lm3](003_computed_local.lm3) | dynamic без явного типа в CODE объявляет собственный локал | 95 |
| [004_external_place.lm3](004_external_place.lm3) | Дальнее видимое dynamic-объявление допускает место caller | 9 |
| [005_lexical_and_default.lm3](005_lexical_and_default.lm3) | Непомеченный получатель лексический; свой default имеет приоритет | 10, 7, 20 |
| [006_unmarked_missing.lm3](006_unmarked_missing.lm3) | Обычный пустой вход не заполняется от caller | Отказ допуска uninit:int к int |
| [007_source_write_permission.lm3](007_source_write_permission.lm3) | Обычный источник разрешает чтение, но не прямую динамическую запись | 5, Отказ прямой динамической записи |
| [008_frame_value_binding.lm3](008_frame_value_binding.lm3) | Значение кадра без публикации: связывание, явный actual, общий DATA и LMX-проверка | 77, 7, 1 |
| [009_uninit_graph_write_rejected.lm3](009_uninit_graph_write_rejected.lm3) | Запись в отсутствующий payload исходного графа | Обычный отказ графовой записи |

[Полная семантика](../../LMX_semantics.ru.md#dynamic-binding); [договор записи](../../LMX_semantics.ru.md#dynamic-write-permission); [формы объявлений](../../TYPE_DECLARATION_FORMS.md#dynamic-computed-type).

## Связь с сохранением общего DATA

В отдельных примерах autofill ниже DATA-owner вызывающего и вызываемого различаются:
заполнение собственного формала не делает его алиасом локального места
CODE вызывающего. Это не означает создание нового DATA при каждом вызове.
Если нужный DATA-owner уже активен в сохранённом контексте, его места
переиспользуются на любой глубине, а весь обычный механизм аргументов
выполняется снова поверх них. Готовое пропущенное место не сбрасывается к
исходному default; явный actual проходит обычный приём в общее место.
Собственные CODE-локалы каждого вызова остаются отдельными. Конкретные
соседние, глубокие, рекурсивные и именованные вызовы — в
[DATA-frame примерах](../data_frames/README.md).

## Связывание вместо явного actual

Для обычного входа без required связывание позволяет не писать аргумент в вызове, если его значение уже доступно
по обычным правилам. В 008 caller объявляет `int: value` без инициализатора,
а CODE устанавливает `value := 7`. `FrameValueReader\read()` получает это
значение через принимающий `dynamic`, а `read(value := value)` показывает
явный эквивалент. Caller для чтения не нужен модификатор. Контрольный
`LexicalFrameValue\read()` использует общий активный DATA без `dynamic`.

Ни кадровое присваивание, ни передача не создают значения в исходной записи
графа. Отрицательный 009 специально пытается записать в неё значение и должен
быть отвергнут. Обычные читатели 008 не помечены `required` и используют допустимые
значения выбранных мест кадра. `required` требовал бы явный actual каждого вызова
и отверг бы пропуск независимо от связывания или удержанного значения. Пустое поле графа не заменяется фиктивным нулём.

Синхронизация исходников, полных блоков README и локальных копий:
`python3 -B docs/spec/examples/dynamic_binding/register.py`; проверка — `--check`.

<!-- generated-dynamic-binding-sources:start -->

## 001_typed_own: Типизированный dynamic-вход остаётся собственным

Вызов `RunTypedOwn\run()`: ожидается 95. Пустое принимающее x заполняется 5, затем собственное x становится 9. Caller x остаётся 5. Результат 95 кодирует обе проверки.

```lmx
TypedInput:
    dynamic: int: x
    return: int
    write:
        x := 9
        return: x

RunTypedOwn:
    return: int
    run:
        int: x 5
        int: received TypedInput\write()
        return: received * 10 + x
```

## 002_computed_formal: dynamic без явного типа объявляет формальный вход

Вызов `RunComputedActual\run()`: ожидается 8. x — одна обычная позиция формала. В первом случае admitted actual 7 определяет int и имеет приоритет; во втором ordinary caller x=12 даёт значение и тип. Signature/reflection/partial обязаны сохранить эту позицию и ссылку на исходное объявление, без подстановки @.

Вызов `RunComputedSource\run()`: ожидается 13. x — одна обычная позиция формала. В первом случае admitted actual 7 определяет int и имеет приоритет; во втором ordinary caller x=12 даёт значение и тип. Signature/reflection/partial обязаны сохранить эту позицию и ссылку на исходное объявление, без подстановки @.

```lmx
ComputedInput:
    dynamic: x
    return: int
    read:
        return: x + 1

RunComputedActual:
    return: int
    run:
        int: x 100
        return: ComputedInput\read(7)

RunComputedSource:
    return: int
    run:
        int: x 12
        return: ComputedInput\read()
```

## 003_computed_local: dynamic без явного типа в CODE объявляет собственный локал

Вызов `RunComputedLocal\run()`: ожидается 95. У LocalReader нет формального x. Достигнутое dynamic:x в CODE создаёт own local с вычисляемым int. Его заполнение от caller не превращает локал в alias; caller x остаётся 5.

```lmx
LocalReader:
    return: int
    read:
        dynamic: x
        x := 9
        return: x

RunComputedLocal:
    return: int
    run:
        int: x 5
        int: received LocalReader\read()
        return: received * 10 + x
```

## 004_external_place: Дальнее видимое dynamic-объявление допускает место caller

Вызов `RunExternalPlace\run()`: ожидается 9. Фактические DATA метода write — Worker. Видимое принимающее объявление x лежит выше, в ExternalContext. Caller объявляет своё x через dynamic, поэтому непосредственная динамическая запись допускается при обычных лексических условиях и видна сразу. Перенос объявления получателя в Worker/write создал бы собственный формал/локал; source dynamic не превращает его в alias.

```lmx
ExternalContext:
    dynamic: int: x
    Worker:
        write:
            x := 9

RunExternalPlace:
    return: int
    run:
        dynamic: int: x 5
        ExternalContext\Worker\write()
        return: x
```

## 005_lexical_and_default: Непомеченный получатель лексический; свой default имеет приоритет

Вызов `RunLexical\run()`: ожидается 10. В лексическом случае caller x=21 не перекрывает обычное объявление. При dynamic своё готовое значение 7 сохраняется; явный actual 20 заменяет default. Это три независимых ordinary calls.

Вызов `RunDefault\run()`: ожидается 7. В лексическом случае caller x=21 не перекрывает обычное объявление. При dynamic своё готовое значение 7 сохраняется; явный actual 20 заменяет default. Это три независимых ordinary calls.

Вызов `RunDefaultActual\run()`: ожидается 20. В лексическом случае caller x=21 не перекрывает обычное объявление. При dynamic своё готовое значение 7 сохраняется; явный actual 20 заменяет default. Это три независимых ordinary calls.

```lmx
LexicalSource:
    int: x 10
    Reader:
        return: int
        read:
            return: x

WithDefault:
    dynamic: int: x 7
    return: int
    read:
        return: x

RunLexical:
    return: int
    run:
        int: x 21
        return: LexicalSource\Reader\read()

RunDefault:
    return: int
    run:
        int: x 21
        return: WithDefault\read()

RunDefaultActual:
    return: int
    run:
        int: x 21
        return: WithDefault\read(20)
```

## 006_unmarked_missing: Обычный пустой вход не заполняется от caller

Вызов `RunUnmarkedMissing\run()`: ожидается "uninit:int is not admitted as int". Обычный пустой вход не получает одноимённый caller local. Возврат требует int, поэтому отдельный тип uninit:int отвергается обычным допуском; required не используется.

```lmx
PlainInput:
    int: x
    return: int
    read:
        return: x

RunUnmarkedMissing:
    return: int
    run:
        int: x 21
        return: PlainInput\read()
```

## 007_source_write_permission: Обычный источник разрешает чтение, но не прямую динамическую запись

Вызов `RunUnmarkedRead\run()`: ожидается 5. Чтение выбранного caller-place не требует dynamic у source. Принимающее внешнее x разрешает lookup; caller обычный int:x5.

Вызов `RunUnmarkedWrite\run()`: ожидается "ordinary refusal of direct dynamic write: selected caller source has no dynamic modifier". Выбрано то же caller-place, но его объявление не dynamic. Прямая динамическая запись отказывает; не разрешается искать дальний источник, создавать копию или делать copy-back. Имя диагностического исключения здесь не выдумывается.

```lmx
ExternalReadWrite:
    dynamic: int: x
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
        int: x 5
        return: ExternalReadWrite\Worker\read()

RunUnmarkedWrite:
    return: int
    run:
        int: x 5
        return: ExternalReadWrite\Worker\write()
```

## 008_frame_value_binding: Неявный и явный actual используют значение кадра

Вызов `FrameValueCaller\run()`: ожидается 77. Обычное int:value без инициализатора получает 7 только в кадре. Reader с принимающим dynamic получает 7 без actual, затем явная передача даёт 7. Исходные записи обоих value остаются uninit; ordinary type admission достигается внутри CODE читателя.

Вызов `LexicalFrameValue\run()`: ожидается 7. read и run используют активный DATA LexicalFrameValue. После value:=7 read() читает готовое кадровое значение без actual и без dynamic; исходный граф по-прежнему uninit.

Вызов `BindingChecks\check()`: ожидается 1. Тело check действительно вызывает оба примера и сравнивает 77 и 7, возвращая 0 при несовпадении и 1 после обеих проверок.

```lmx
FrameValueReader:
    dynamic: int: value
    return: int
    read:
        return: value

FrameValueCaller:
    int: value
    return: int
    run:
        value := 7
        int: bound FrameValueReader\read()
        int: direct FrameValueReader\read(value := value)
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

## 009_uninit_graph_write_rejected: Изменение кадра не создаёт payload исходного графа

Вызов `UninitializedGraphTarget\refused()`: ожидается "ordinary refusal: write to an uninitialized clean-graph field has no value payload". Кадровое value:=7 допустимо; следующий явный графовый store отклоняется транслятором/интерпретатором. Это не отказ P0, не crash и не timeout. Форма оставлена отрицательным примером, без инициализации исходного value нулём.

```lmx
# Expected ordinary refusal of the reached graph write, not a P0 syntax error.
UninitializedGraphTarget:
    int: value
    return: int
    refused:
        value := 7
        UninitializedGraphTarget\value := value
        return: value
```
