# Проверки программ

Проверки программ — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\test`.

Проверка сравнивает полученное значение с ожидаемым и сохраняет сведения о несовпадении. Выбирайте форму сравнения по данным: числа, строки, память и массивы требуют разных проверок; runner объединяет отдельные проверки в запуск.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L2667) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`code\test\SDLTest_Assert`](../../docs/core_catalog/bindings/code.lm2#L2710) — Проверить утверждение, записать отказ в журнал и прервать выполнение при неуспехе.
- [`code\test\SDLTest_AssertCheck`](../../docs/core_catalog/bindings/code.lm2#L2715) — Проверить утверждение теста и записать отказ в журнал, продолжив выполнение.
- [`code\test\SDLTest_AssertPass`](../../docs/core_catalog/bindings/code.lm2#L2788) — Явно зафиксировать успех без проверки условия утверждения.
- [`code\test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3004)
- [`code\test\SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3024)
- [`code\test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3099)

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

- [`code\test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3009)
- [`code\test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3195) — Вывести средствами рендерера сведения об окне: положение, размер и другие параметры.
- [`code\test\SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L2818) — Нарисовать символ текущим шрифтом.
- [`code\test\SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L2832) — Нарисовать строку UTF-8 текущим шрифтом.
- [`code\test\SDLTest_TextWindowAddText`](../../docs/core_catalog/bindings/code.lm2#L2905) — Добавить текст в многострочное окно вывода.
- [`code\test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L2967) — Добавить текст в многострочное окно вывода.
- [`code\test\SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3275) — Очистить текст многострочного окна вывода.
- [`code\test\SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L2676) — Создать многострочное окно вывода текста.
- [`code\test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3280) — Освободить память многострочного окна вывода.
- [`code\test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3291) — Показать многострочное окно вывода текста.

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

- [`code\test\SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L2855) — Обработать один общий аргумент.
- [`code\test\SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L2892) — Разобрать параметры командной строки и создать общее состояние.
- [`code\test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L2868) — Обработать аргументы тестового приложения без пользовательских параметров.
- [`code\test\SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3220) — Освободить объект общего состояния.
- [`code\test\SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3265) — Обработать общие события тестовых окон при использовании обычного `SDL_main`.
- [`code\test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3253) — Обработать общие события тестовых окон при использовании `SDL_AppEvent`.
- [`code\test\SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3225)
- [`code\test\SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3242) — Записать в журнал справку по параметрам командной строки.
- [`code\test\SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3230)
- [`code\test\SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L2994) — Сравнить два блока памяти на равенство.
- [`code\test\SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L2918) — Сравнить поверхность с эталонным изображением.
- [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L2923)
- [`code\test\SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L2937) — Вычислить CRC-32 блока данных.
- [`code\test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L2942)
- [`code\test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3153)
- [`code\test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3158)
- [`code\test\SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3137) — Освободить контекст CRC.
- [`code\test\SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3142) — Инициализировать контекст CRC.
- [`code\test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L2880) — Создать исполнитель заданных наборов тестов.
- [`code\test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3205) — Удалить исполнитель наборов тестов.
- [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3210) — Выполнить набор тестов с настроенными seed, ключом, фильтром и другими параметрами.
- [`code\test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L2844) — Сгенерировать случайную строку seed для запуска тестового стенда.
- [`code\test\SDLTest_Log`](../../docs/core_catalog/bindings/code.lm2#L2799) — Вывести сообщение с отметкой времени в категории `TEST` с приоритетом `INFO`.
- [`code\test\SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3019) — Вывести в журнал ещё не освобождённые выделения памяти.
- [`code\test\SDLTest_LogError`](../../docs/core_catalog/bindings/code.lm2#L2804) — Вывести сообщение с отметкой времени в категории `TEST` с приоритетом `ERROR`.
- [`code\test\SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L2955) — Вывести заданные префикс и буфер.
- [`code\test\SDLTest_LogMessage`](../../docs/core_catalog/bindings/code.lm2#L2776) — Вывести сообщение с отметкой времени в категории `TEST` с заданным приоритетом.
- [`code\test\SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3178)
- [`code\test\SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3183)
- [`code\test\SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L2980) — Обновить хеш данными переменной длины.
- [`code\test\SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3168) — Вывести подробности события.
- [`code\test\SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3029) — Заполнить выделенные блоки случайными данными.
- [`code\test\SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3104) — Начать отслеживание выделений памяти SDL.

### Тестовые данные и случайные входы

Генераторы подготавливают значения для проверок и исследуют разные входные случаи.

| Аргументы | Назначение и применение |
| --- | --- |
| `execKey` | Начальное состояние генератора, позволяющее воспроизвести тестовые входы. |
| `size`, `maxLength` | Точная или предельная длина создаваемой ASCII-строки. |
| `min`, `max`, `boundary1`, `boundary2`, `validDomain` | Границы числового диапазона. `validDomain` выбирает граничные значения внутри интервала либо рядом с ним снаружи. |

- [`code\test\SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L3115) — Инициализировать фаззер для теста.
- [`code\test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3014) — Получить число вызовов фаззера после последней инициализации.
- [`code\test\SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3034) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L2697) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L2687) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3039)
- [`code\test\SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3044)
- [`code\test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L3126)
- [`code\test\SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3049)
- [`code\test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2728)
- [`code\test\SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3054)
- [`code\test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2733)
- [`code\test\SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3059)
- [`code\test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2738)
- [`code\test\SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3064)
- [`code\test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2743)
- [`code\test\SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3069)
- [`code\test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2748)
- [`code\test\SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3074)
- [`code\test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2753)
- [`code\test\SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3079)
- [`code\test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2758)
- [`code\test\SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3084)
- [`code\test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2763)
- [`code\test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3089)
- [`code\test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3094)

[Все группы операторов](../operators.ru.md)
