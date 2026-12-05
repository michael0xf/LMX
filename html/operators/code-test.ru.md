# Проверки программ

Проверки программ — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `code\test`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Содержание

- [Проверки и сравнения](#purpose-assertions)
- [Запуск тестов](#purpose-execution)

<a id="purpose-assertions"></a>
## Проверки и сравнения

- [`code\test\SDLTest_Assert`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4534) — Проверить утверждение, записать отказ в журнал и прервать выполнение при неуспехе.
- [`code\test\SDLTest_AssertCheck`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4535) — Проверить утверждение теста и записать отказ в журнал, продолжив выполнение.
- [`code\test\SDLTest_AssertPass`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4536) — Явно зафиксировать успех без проверки условия утверждения.
- [`code\test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4537)
- [`code\test\SDLTest_LogAssertSummary`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4569)
- [`code\test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4603)

<a id="purpose-execution"></a>
## Запуск тестов

- [`code\test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4538)
- [`code\test\SDLTest_CommonArg`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4539) — Обработать один общий аргумент.
- [`code\test\SDLTest_CommonCreateState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4540) — Разобрать параметры командной строки и создать общее состояние.
- [`code\test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4541) — Обработать аргументы тестового приложения без пользовательских параметров.
- [`code\test\SDLTest_CommonDestroyState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4542) — Освободить объект общего состояния.
- [`code\test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4543) — Вывести средствами рендерера сведения об окне: положение, размер и другие параметры.
- [`code\test\SDLTest_CommonEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4544) — Обработать общие события тестовых окон при использовании обычного `SDL_main`.
- [`code\test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4545) — Обработать общие события тестовых окон при использовании `SDL_AppEvent`.
- [`code\test\SDLTest_CommonInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4546)
- [`code\test\SDLTest_CommonLogUsage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4547) — Записать в журнал справку по параметрам командной строки.
- [`code\test\SDLTest_CommonQuit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4548)
- [`code\test\SDLTest_CompareMemory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4549) — Сравнить два блока памяти на равенство.
- [`code\test\SDLTest_CompareSurfaces`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4550) — Сравнить поверхность с эталонным изображением.
- [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4551)
- [`code\test\SDLTest_Crc32Calc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4552) — Вычислить CRC-32 блока данных.
- [`code\test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4553)
- [`code\test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4554)
- [`code\test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4555)
- [`code\test\SDLTest_Crc32Done`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4556) — Освободить контекст CRC.
- [`code\test\SDLTest_Crc32Init`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4557) — Инициализировать контекст CRC.
- [`code\test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4558) — Создать исполнитель заданных наборов тестов.
- [`code\test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4559) — Удалить исполнитель наборов тестов.
- [`code\test\SDLTest_DrawCharacter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4560) — Нарисовать символ текущим шрифтом.
- [`code\test\SDLTest_DrawString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4561) — Нарисовать строку UTF-8 текущим шрифтом.
- [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4562) — Выполнить набор тестов с настроенными seed, ключом, фильтром и другими параметрами.
- [`code\test\SDLTest_FuzzerInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4564) — Инициализировать фаззер для теста.
- [`code\test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4565) — Сгенерировать случайную строку seed для запуска тестового стенда.
- [`code\test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4566) — Получить число вызовов фаззера после последней инициализации.
- [`code\test\SDLTest_Log`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4567) — Вывести сообщение с отметкой времени в категории `TEST` с приоритетом `INFO`.
- [`code\test\SDLTest_LogAllocations`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4568) — Вывести в журнал ещё не освобождённые выделения памяти.
- [`code\test\SDLTest_LogError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4570) — Вывести сообщение с отметкой времени в категории `TEST` с приоритетом `ERROR`.
- [`code\test\SDLTest_LogEscapedString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4571) — Вывести заданные префикс и буфер.
- [`code\test\SDLTest_LogMessage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4572) — Вывести сообщение с отметкой времени в категории `TEST` с заданным приоритетом.
- [`code\test\SDLTest_Md5Final`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4573)
- [`code\test\SDLTest_Md5Init`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4574)
- [`code\test\SDLTest_Md5Update`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4575) — Обновить хеш данными переменной длины.
- [`code\test\SDLTest_PrintEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4577) — Вывести подробности события.
- [`code\test\SDLTest_RandFillAllocations`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4578) — Заполнить выделенные блоки случайными данными.
- [`code\test\SDLTest_RandomAsciiString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4579) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4580) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4581) — Сгенерировать случайную строку с нулевым завершением.
- [`code\test\SDLTest_RandomDouble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4582)
- [`code\test\SDLTest_RandomFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4583)
- [`code\test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4584)
- [`code\test\SDLTest_RandomSint16`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4585)
- [`code\test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4586)
- [`code\test\SDLTest_RandomSint32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4587)
- [`code\test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4588)
- [`code\test\SDLTest_RandomSint64`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4589)
- [`code\test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4590)
- [`code\test\SDLTest_RandomSint8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4591)
- [`code\test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4592)
- [`code\test\SDLTest_RandomUint16`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4593)
- [`code\test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4594)
- [`code\test\SDLTest_RandomUint32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4595)
- [`code\test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4596)
- [`code\test\SDLTest_RandomUint64`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4597)
- [`code\test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4598)
- [`code\test\SDLTest_RandomUint8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4599)
- [`code\test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4600)
- [`code\test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4601)
- [`code\test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4602)
- [`code\test\SDLTest_TextWindowAddText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4607) — Добавить текст в многострочное окно вывода.
- [`code\test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4608) — Добавить текст в многострочное окно вывода.
- [`code\test\SDLTest_TextWindowClear`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4609) — Очистить текст многострочного окна вывода.
- [`code\test\SDLTest_TextWindowCreate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4610) — Создать многострочное окно вывода текста.
- [`code\test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4611) — Освободить память многострочного окна вывода.
- [`code\test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4612) — Показать многострочное окно вывода текста.
- [`code\test\SDLTest_TrackAllocations`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4613) — Начать отслеживание выделений памяти SDL.

[Все группы операторов](../operators.ru.md)
