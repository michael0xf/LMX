# Commander и формы L2

Проверка с Tool 216 из seed и TinyCC 0.9.27 под Linux. Воспроизводить на отдельном модуле в `src/modules` с рецептом из [validation/native](../../validation/native/recipe.lm2). Выражение программы указано под каждым примером.

## Имена записей из системных заголовков

[External types and ABI](../../../spec/L2_spec_en.md#lowlevel-abi), строки 936–942. Имя типа C может находиться в пространстве тегов записей. В системном заголовке `stat` одновременно является именем функции и тегом записи.

```lm2
include: "<sys/stat.h>"
Test:
    start:
        return: int
        run:
            s :c.stat sys.c\zero(c.stat)
            return: c.stat("." @s)
```

Программа `Test.start\run()`. В С получается `stat s = (stat){0};`. TinyCC сообщает `identifier expected`. Требуется `struct stat`. Для порта [локального API](port_api.h) нужны имена четырёх записей — `stat`, `pollfd`, `sockaddr_un` и `ucred`. В заголовке остались их typedef. Цикл, проверка владельца, работа с каналами и сокетами перенесены в [api.lm2](api.lm2).

## Группа методов с именем run

[Шаги пути](../../../../html/LMX_semantics.en.md), строки 2230–2234.

```lm2
F:
    run:
        return: int
        status:
            return: 0
```

Программа `F.run\status()` при `LMX_FLAT_GROUPS=*` завершается с кодом 11. Tool сообщает `a method that the unit calls is not written in it`. В `kernel/unit.lm2` около строки 2311 исключается группа `run`. Переименование одной группы в `drive` устраняет отказ.

## Поле с типизированным указателем C

[Грамматика](../../../../html/LMX_grammar.en.md), строка 1113, и [семантика пути](../../../../html/LMX_semantics.en.md), строки 2230 и 3556.

```lm2
include: "<stdio.h>"
F:
    import: @layout
    Data:
        x :@c.FILE 0
    ---
    test:
        return: int
        status:
            if: F\Data\x = 0
                return: 0
            return: 1
```

Программа `F.test\status()` даёт код 15 и `a form is not written yet: path_level x`. Локальная переменная `:@c.FILE` проходит. В состоянии хранится непрозрачный дескриптор.

## Адрес поля локальной записи

[Семантика пути](../../../../html/LMX_semantics.en.md), строки 2230–2234. Для [сеансов](port_sessions.h) требуются теги `winsize` и `sigaction`. Через typedef для второго тега воспроизводится отдельная ошибка.

```lm2
include: "<port_sessions.h>"
Test:
    start:
        return: int
        run:
            ignore :c.NcSignalAction sys.c\zero(c.NcSignalAction)
            return: c.sigemptyset(@ignore\sa_mask)
```

Программа `Test.start\run()`. В С получается `sigemptyset(&ignore->sa_mask)`, хотя `ignore` — значение записи. TinyCC сообщает `pointer expected`. Форма с явным указателем `disposition :@c.NcSignalAction @ignore` и `@disposition\sa_mask` проходит.

## Поле записи C, вложенной по значению

[Доступ к полям записи по её ABI](../../../spec/L2_spec_en.md#lowlevel-address), строка 918. [Шаги пути](../../../../html/LMX_semantics.en.md#references), строки 2230–2234.

```lm2
include: "<port_operations.h>"
FsCheck:
    test:
        return: int
        run:
            s :c.CmdFsStat sys.c\zero(c.CmdFsStat)
            return: s\st_ctim\tv_nsec != 0
```

Программа `FsCheck.test\run()`. В Linux `st_ctim` хранит саму `struct timespec`. Tool 216 выдаёт `(&s)->st_ctim->tv_nsec`, и TinyCC сообщает `pointer expected`. Здесь нужен доступ `(&s)->st_ctim.tv_nsec`. В [operations.lm2](operations.lm2) время сначала присваивается локальной переменной `t :c.timespec s\st_ctim`, затем читается `t\tv_nsec`. Та же форма работает с `st_mtim` в [text.lm2](text.lm2).

[Общий заголовок](port_operations.h) этих двух модулей содержит только `typedef struct stat CmdFsStat` по причине, описанной в разделе об именах системных записей. Работа с дескрипторами, чтение и запись, проверка версий и публикация выполняются на L2.

## Макрос C в индексе указателя

[Внешние имена](../../../spec/L2_spec_en.md#lowlevel-abi), строки 936–942. [Индекс](../../../spec/L2_spec_en.md#lowlevel-address), строки 918–926.

```lm2
include: "<port_linux.h>"
Sample:
    start:
        return: int
        run:
            t :c.NcLineSettings sys.c\zero(c.NcLineSettings)
            cc :@byte (cast: (@byte) t\c_cc)
            cc[c.VMIN] := (cast: (byte) 1)
            return: 0
```

Проверено на ядре 216 вызовом Sample.start\run(). Код 15, «an operation whose operands only a conversion joins cc[». В [console.lm2](console.lm2) индекс сначала записан в minimum :int c.VMIN. Присваивание через cc[minimum] проходит.

## Размер типизированного указателя

[Размер и вызовы C](../../../spec/L2_spec_en.md#lowlevel-abi), строки 954–956.

```lm2
Sample:
    start:
        return: int
        run:
            return: sizeof(@char) = 0
```

Проверено на ядре 216 вызовом Sample.start\run(). Tool выдаёт sizeof(l_Types_arena_to_ref_lmx_character_8cb193319501efa4 *). TinyCC сообщает «identifier expected». Для таблицы адресов строк в [switcher.lm2](switcher.lm2) сейчас берётся размер непрозрачного указателя sizeof(@).

## Адрес первого элемента массива в записи C

[Поля и индексы](../../../spec/L2_spec_en.md#lowlevel-address), строки 918–926. [Сырая память C](../../../spec/L2_spec_en.md#lowlevel-array), строка 931.

```lm2
include: "<port_api.h>"
Sample:
    start:
        return: int
        run:
            addr :c.NcApiAddress sys.c\zero(c.NcApiAddress)
            path :@char @addr\sun_path[0]
            return: path = 0
```

Проверено на ядре 216 вызовом Sample.start\run(). Код 15, «path_index_member sun_path[». В [api.lm2](api.lm2) передача всего поля addr\sun_path в c.strcpy проходит после проверки длины.

## Координаты ошибки исполнения на ядре 226

Сохраните пример в `zero.lmx` и выполните `lmx_commander run: "zero.lmx"`.

```lmx
Div:
    n :int
    return: int
    run:
        return: 5 / n
Div\run(0)
```

Проверено на Linux. Код завершения 1, сообщение `zero.lmx: an operation with no value`. Нужна строка 5. При незакрытой скобке Reader возвращает строку и столбец в `P0Document`, и [Commander](script.lm2) печатает обе координаты. При делении на ноль [Interpreter](../../../../src/kernel/interpreter/interpreter.lm2) возвращает из `arena_group_method_arguments_result_rule_to_int\run` причину без адреса выражения или позиции. Для привязки нужен адрес исходной ячейки и её позиция в тексте либо сама позиция. Повторное исполнение для поиска места ошибки может повторить и действия программы.
