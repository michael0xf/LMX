# Проверки программ

Проверки программ — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `code\test`.

Проверка сравнивает полученное значение с ожидаемым и сохраняет сведения о несовпадении. Выбирайте форму сравнения по данным: числа, строки, память и массивы требуют разных проверок; runner объединяет отдельные проверки в запуск.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Проверки и сравнения](#purpose-assertions)
- [Запуск тестов](#purpose-execution)

<a id="purpose-assertions"></a>
## Проверки и сравнения

Проверки различают тип данных, точность и ожидаемое отношение; сообщение об ошибке сохраняет место и смысл несовпадения.

- `code\test\SDLTest_Assert` — Проверить утверждение, записать отказ в журнал и прервать выполнение при неуспехе.
- `code\test\SDLTest_AssertCheck` — Проверить утверждение теста и записать отказ в журнал, продолжив выполнение.
- `code\test\SDLTest_AssertPass` — Явно зафиксировать успех без проверки условия утверждения.
- `code\test\SDLTest_AssertSummaryToTestResult`
- `code\test\SDLTest_LogAssertSummary`
- `code\test\SDLTest_ResetAssertSummary`

<a id="purpose-execution"></a>
## Запуск тестов

Runner связывает подготовку, отдельные проверки и итог запуска.

### Тестовое окно и вывод

Вспомогательные методы отображают результаты и сведения в тестовом приложении.

- `code\test\SDLTest_CleanupTextDrawing`
- `code\test\SDLTest_CommonDrawWindowInfo` — Вывести средствами рендерера сведения об окне: положение, размер и другие параметры.
- `code\test\SDLTest_DrawCharacter` — Нарисовать символ текущим шрифтом.
- `code\test\SDLTest_DrawString` — Нарисовать строку UTF-8 текущим шрифтом.
- `code\test\SDLTest_TextWindowAddText` — Добавить текст в многострочное окно вывода.
- `code\test\SDLTest_TextWindowAddTextWithLength` — Добавить текст в многострочное окно вывода.
- `code\test\SDLTest_TextWindowClear` — Очистить текст многострочного окна вывода.
- `code\test\SDLTest_TextWindowCreate` — Создать многострочное окно вывода текста.
- `code\test\SDLTest_TextWindowDestroy` — Освободить память многострочного окна вывода.
- `code\test\SDLTest_TextWindowDisplay` — Показать многострочное окно вывода текста.

### Организация запуска

Runner задаёт начало, выполнение и завершение набора проверок.

- `code\test\SDLTest_CommonArg` — Обработать один общий аргумент.
- `code\test\SDLTest_CommonCreateState` — Разобрать параметры командной строки и создать общее состояние.
- `code\test\SDLTest_CommonDefaultArgs` — Обработать аргументы тестового приложения без пользовательских параметров.
- `code\test\SDLTest_CommonDestroyState` — Освободить объект общего состояния.
- `code\test\SDLTest_CommonEvent` — Обработать общие события тестовых окон при использовании обычного `SDL_main`.
- `code\test\SDLTest_CommonEventMainCallbacks` — Обработать общие события тестовых окон при использовании `SDL_AppEvent`.
- `code\test\SDLTest_CommonInit`
- `code\test\SDLTest_CommonLogUsage` — Записать в журнал справку по параметрам командной строки.
- `code\test\SDLTest_CommonQuit`
- `code\test\SDLTest_CompareMemory` — Сравнить два блока памяти на равенство.
- `code\test\SDLTest_CompareSurfaces` — Сравнить поверхность с эталонным изображением.
- `code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`
- `code\test\SDLTest_Crc32Calc` — Вычислить CRC-32 блока данных.
- `code\test\SDLTest_Crc32CalcBuffer`
- `code\test\SDLTest_Crc32CalcEnd`
- `code\test\SDLTest_Crc32CalcStart`
- `code\test\SDLTest_Crc32Done` — Освободить контекст CRC.
- `code\test\SDLTest_Crc32Init` — Инициализировать контекст CRC.
- `code\test\SDLTest_CreateTestSuiteRunner` — Создать исполнитель заданных наборов тестов.
- `code\test\SDLTest_DestroyTestSuiteRunner` — Удалить исполнитель наборов тестов.
- `code\test\SDLTest_ExecuteTestSuiteRunner` — Выполнить набор тестов с настроенными seed, ключом, фильтром и другими параметрами.
- `code\test\SDLTest_GenerateRunSeed` — Сгенерировать случайную строку seed для запуска тестового стенда.
- `code\test\SDLTest_Log` — Вывести сообщение с отметкой времени в категории `TEST` с приоритетом `INFO`.
- `code\test\SDLTest_LogAllocations` — Вывести в журнал ещё не освобождённые выделения памяти.
- `code\test\SDLTest_LogError` — Вывести сообщение с отметкой времени в категории `TEST` с приоритетом `ERROR`.
- `code\test\SDLTest_LogEscapedString` — Вывести заданные префикс и буфер.
- `code\test\SDLTest_LogMessage` — Вывести сообщение с отметкой времени в категории `TEST` с заданным приоритетом.
- `code\test\SDLTest_Md5Final`
- `code\test\SDLTest_Md5Init`
- `code\test\SDLTest_Md5Update` — Обновить хеш данными переменной длины.
- `code\test\SDLTest_PrintEvent` — Вывести подробности события.
- `code\test\SDLTest_RandFillAllocations` — Заполнить выделенные блоки случайными данными.
- `code\test\SDLTest_TrackAllocations` — Начать отслеживание выделений памяти SDL.

### Тестовые данные и случайные входы

Генераторы подготавливают значения для проверок и исследуют разные входные случаи.

- `code\test\SDLTest_FuzzerInit` — Инициализировать фаззер для теста.
- `code\test\SDLTest_GetFuzzerInvocationCount` — Получить число вызовов фаззера после последней инициализации.
- `code\test\SDLTest_RandomAsciiString` — Сгенерировать случайную строку с нулевым завершением.
- `code\test\SDLTest_RandomAsciiStringOfSize` — Сгенерировать случайную строку с нулевым завершением.
- `code\test\SDLTest_RandomAsciiStringWithMaximumLength` — Сгенерировать случайную строку с нулевым завершением.
- `code\test\SDLTest_RandomDouble`
- `code\test\SDLTest_RandomFloat`
- `code\test\SDLTest_RandomIntegerInRange`
- `code\test\SDLTest_RandomSint16`
- `code\test\SDLTest_RandomSint16BoundaryValue`
- `code\test\SDLTest_RandomSint32`
- `code\test\SDLTest_RandomSint32BoundaryValue`
- `code\test\SDLTest_RandomSint64`
- `code\test\SDLTest_RandomSint64BoundaryValue`
- `code\test\SDLTest_RandomSint8`
- `code\test\SDLTest_RandomSint8BoundaryValue`
- `code\test\SDLTest_RandomUint16`
- `code\test\SDLTest_RandomUint16BoundaryValue`
- `code\test\SDLTest_RandomUint32`
- `code\test\SDLTest_RandomUint32BoundaryValue`
- `code\test\SDLTest_RandomUint64`
- `code\test\SDLTest_RandomUint64BoundaryValue`
- `code\test\SDLTest_RandomUint8`
- `code\test\SDLTest_RandomUint8BoundaryValue`
- `code\test\SDLTest_RandomUnitDouble`
- `code\test\SDLTest_RandomUnitFloat`

[Все группы операторов](../operators.ru.md)
