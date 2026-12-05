# Проверки программ

Проверки программ — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\test`.

Проверка сравнивает полученное значение с ожидаемым и сохраняет сведения о несовпадении. Выбирайте форму сравнения по данным: числа, строки, память и массивы требуют разных проверок; runner объединяет отдельные проверки в запуск.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L2944) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Проверки и сравнения](#purpose-assertions)
- [Запуск тестов](#purpose-execution)

<a id="purpose-assertions"></a>
## Проверки и сравнения

Проверки различают тип данных, точность и ожидаемое отношение; сообщение об ошибке сохраняет место и смысл несовпадения.

| Аргументы | Назначение и применение |
| --- | --- |
| `assertCondition` | Ноль означает неуспешную проверку, ненулевое значение — успешную. |
| `assertDescription`, `varargs` | Текст или строка формата сообщения и дополнительные значения. `AssertPass` записывает успешную проверку без условия. |

- [`code\test\SDLTest_Assert`](../../docs/core_catalog/bindings/code.lm2#L4365) — Проверить утверждение, записать отказ в журнал и прервать выполнение при неуспехе.
- [`code\test\SDLTest_AssertCheck`](../../docs/core_catalog/bindings/code.lm2#L4366) — Проверить утверждение теста и записать отказ в журнал, продолжив выполнение.
- [`code\test\SDLTest_AssertPass`](../../docs/core_catalog/bindings/code.lm2#L4367) — Явно зафиксировать успех без проверки условия утверждения.
- [`code\test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L4368)
- [`code\test\SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L4399)
- [`code\test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L4432)

<a id="purpose-execution"></a>
## Запуск тестов

Runner связывает подготовку, отдельные проверки и итог запуска.

### Тестовое окно и вывод

Вспомогательные методы отображают результаты и сведения в тестовом приложении.

| Аргументы | Назначение и применение |
| --- | --- |
| `renderer`, `window`, `textwin` | `renderer` и окно SDL либо объект текстового окна, создаваемый, обновляемый или удаляемый методом. |
| `x`, `y`, `w`, `h`, `usedHeight` | Координаты и размеры области вывода в пикселях; `usedHeight` получает занятую высоту. |
| `c`, `s`, `text`, `len` | Символ или текст для вывода; `len` ограничивает число читаемых байт. |
| `fmt`, `varargs` | Строка формата и подставляемые значения. |

- [`code\test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L4369)
- [`code\test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L4374) — Вывести средствами рендерера сведения об окне: положение, размер и другие параметры.
- [`code\test\SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L4391) — Нарисовать символ текущим шрифтом.
- [`code\test\SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L4392) — Нарисовать строку UTF-8 текущим шрифтом.
- [`code\test\SDLTest_TextWindowAddText`](../../docs/core_catalog/bindings/code.lm2#L4433) — Добавить текст в многострочное окно вывода.
- [`code\test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L4434) — Добавить текст в многострочное окно вывода.
- [`code\test\SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L4435) — Очистить текст многострочного окна вывода.
- [`code\test\SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L4436) — Создать многострочное окно вывода текста.
- [`code\test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L4437) — Освободить память многострочного окна вывода.
- [`code\test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L4438) — Показать многострочное окно вывода текста.

### Организация запуска

Runner задаёт начало, выполнение и завершение набора проверок.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `argc`, `argv`, `argv0`, `flags`, `index`, `options` | Состояние SDLTest, командная строка и параметры запуска; `index` выбирает обрабатываемый аргумент, `flags` — подсистемы SDL. |
| `runner`, `testSuites` | Созданный исполнитель тестов и массив наборов тестов для его подготовки. |
| `event`, `done` | Обрабатываемое событие; `done` получает признак завершения цикла. |
| `actual`, `size_actual`, `reference`, `size_reference`, `surface`, `referenceSurface`, `allowable_error` | Фактические и эталонные данные/поверхности; размеры памяти заданы в байтах, `allowable_error` — допустимая ошибка сравнения пикселей. |
| `crcContext`, `mdContext`, `inBuf`, `inLen`, `crc32` | Состояние `crc32` или MD5, очередная порция из `inLen` байт и выход `crc32`. `Md5Final` записывает итог в поле digest контекста. |
| `fmt`, `varargs`, `priority`, `prefix`, `buffer`, `size`, `length` | Формат и значения для журнала, важность сообщения, префикс и исходный буфер. `LogEscapedString` читает `size` байт; `GenerateRunSeed` получает требуемую длину `length`. |

- [`code\test\SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L4370) — Обработать один общий аргумент.
- [`code\test\SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L4371) — Разобрать параметры командной строки и создать общее состояние.
- [`code\test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L4372) — Обработать аргументы тестового приложения без пользовательских параметров.
- [`code\test\SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L4373) — Освободить объект общего состояния.
- [`code\test\SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L4375) — Обработать общие события тестовых окон при использовании обычного `SDL_main`.
- [`code\test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L4376) — Обработать общие события тестовых окон при использовании `SDL_AppEvent`.
- [`code\test\SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L4377)
- [`code\test\SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L4378) — Записать в журнал справку по параметрам командной строки.
- [`code\test\SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L4379)
- [`code\test\SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L4380) — Сравнить два блока памяти на равенство.
- [`code\test\SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L4381) — Сравнить поверхность с эталонным изображением.
- [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L4382)
- [`code\test\SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L4383) — Вычислить CRC-32 блока данных.
- [`code\test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L4384)
- [`code\test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L4385)
- [`code\test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L4386)
- [`code\test\SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L4387) — Освободить контекст CRC.
- [`code\test\SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L4388) — Инициализировать контекст CRC.
- [`code\test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L4389) — Создать исполнитель заданных наборов тестов.
- [`code\test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L4390) — Удалить исполнитель наборов тестов.
- [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L4393) — Выполнить набор тестов с настроенными seed, ключом, фильтром и другими параметрами.
- [`code\test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L4395) — Сгенерировать случайную строку seed для запуска тестового стенда.
- [`code\test\SDLTest_Log`](../../docs/core_catalog/bindings/code.lm2#L4397) — Вывести сообщение с отметкой времени в категории `TEST` с приоритетом `INFO`.
- [`code\test\SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L4398) — Вывести в журнал ещё не освобождённые выделения памяти.
- [`code\test\SDLTest_LogError`](../../docs/core_catalog/bindings/code.lm2#L4400) — Вывести сообщение с отметкой времени в категории `TEST` с приоритетом `ERROR`.
- [`code\test\SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L4401) — Вывести заданные префикс и буфер.
- [`code\test\SDLTest_LogMessage`](../../docs/core_catalog/bindings/code.lm2#L4402) — Вывести сообщение с отметкой времени в категории `TEST` с заданным приоритетом.
- [`code\test\SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L4403)
- [`code\test\SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L4404)
- [`code\test\SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L4405) — Обновить хеш данными переменной длины.
- [`code\test\SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L4406) — Вывести подробности события.
- [`code\test\SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L4407) — Заполнить выделенные блоки случайными данными.
- [`code\test\SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L4439) — Начать отслеживание выделений памяти SDL.

### Тестовые данные и случайные входы

Генераторы подготавливают значения для проверок и исследуют разные входные случаи.

| Аргументы | Назначение и применение |
| --- | --- |
| `execKey` | Начальное состояние генератора, позволяющее воспроизвести тестовые входы. |
| `size`, `maxLength` | Точная или предельная длина создаваемой ASCII-строки. |
| `min`, `max`, `boundary1`, `boundary2`, `validDomain` | Границы числового диапазона. `validDomain` выбирает граничные значения внутри интервала либо рядом с ним снаружи. |

- [`code\test\SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L4394) — Инициализировать фаззер для теста.
- [`code\test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L4396) — Получить число вызовов фаззера после последней инициализации.
- [`code\test\SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L4408) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L4409) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L4410) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L4411)
- [`code\test\SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L4412)
- [`code\test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L4413)
- [`code\test\SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L4414)
- [`code\test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L4415)
- [`code\test\SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L4416)
- [`code\test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L4417)
- [`code\test\SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L4418)
- [`code\test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L4419)
- [`code\test\SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L4420)
- [`code\test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L4421)
- [`code\test\SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L4422)
- [`code\test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L4423)
- [`code\test\SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L4424)
- [`code\test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L4425)
- [`code\test\SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L4426)
- [`code\test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L4427)
- [`code\test\SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L4428)
- [`code\test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L4429)
- [`code\test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L4430)
- [`code\test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L4431)

[Все группы операторов](../operators.ru.md)
