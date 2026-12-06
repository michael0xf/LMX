# Проверки программ

Проверки программ — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\test`.

Проверка сравнивает полученное значение с ожидаемым и сохраняет сведения о несовпадении. Выбирайте форму сравнения по данным: числа, строки, память и массивы требуют разных проверок; runner объединяет отдельные проверки в запуск.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L2325) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`code\test\SDLTest_Assert`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a163052d2ec9dc)

  Assert that logs and break execution flow on failures.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [SDL_test_assert.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L51) · [SDL_test_assert.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a163052d2ec9dc).

- [`code\test\SDLTest_AssertCheck`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c360ed11dedcd)

  Assert for test cases that logs but does not break execution flow on failures. Updates assertion counters.

  **Результат:** the assertCondition so it can be used to externally to break execution flow if desired.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [SDL_test_assert.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L59) · [SDL_test_assert.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c360ed11dedcd).

- [`code\test\SDLTest_AssertPass`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_878c41950e712463)

  Explicitly pass without checking an assertion condition. Updates assertion counter.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [SDL_test_assert.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L69) · [SDL_test_assert.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_878c41950e712463).

- [`code\test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L2981)

  Converts the current assert summary state to a test result.

  **Результат:** TEST_RESULT_PASSED, TEST_RESULT_FAILED, or TEST_RESULT_NO_ASSERT

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_AssertSummaryToTestResult()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_assert.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_assert.c#L141) · [SDL_test_assert.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_032d2e792e125afa).

- [`code\test\SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3019)

  Logs summary of all assertions (total, pass, fail) since last reset as INFO or ERROR.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_LogAssertSummary()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_assert.c:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_assert.c#L126) · [SDL_test_assert.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fd6a6eee46c1162).

- [`code\test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3031)

  Resets the assert summary counters to zero.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_ResetAssertSummary()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_assert.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L76) · [SDL_test_assert.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_231e6af9d127d00e).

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

- [`code\test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3007)

  Cleanup textures used by font drawing functions.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CleanupTextDrawing()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_font.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L158) · [SDL_test_font.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2e7cf43a401cc8f).

- [`code\test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L2805)

  Draws various window information (position, size, etc.) to the renderer.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonDrawWindowInfo(renderer := input_renderer; window := input_window; usedHeight := input_usedHeight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L277) · [SDL_test_common.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dff39573fe2b6e2e).

- [`code\test\SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L2773)

  Draw a string in the currently set font.

  **Результат:** true on success, false on failure.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_DrawCharacter(renderer := input_renderer; x := input_x; y := input_y; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_font.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L47) · [SDL_test_font.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55df08411ca6dffc).

- [`code\test\SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L2791)

  Draw a UTF-8 string in the currently set font.

  **Результат:** true on success, false on failure.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_DrawString(renderer := input_renderer; x := input_x; y := input_y; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_font.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L59) · [SDL_test_font.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_052cd529e09f7567).

- [`code\test\SDLTest_TextWindowAddText`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534eff25bb3d12b2)

  Add text to a multi-line text output window

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [SDL_test_font.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L110) · [SDL_test_font.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534eff25bb3d12b2).

- [`code\test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L2743)

  Add text to a multi-line text output window

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_TextWindowAddTextWithLength(textwin := input_textwin; text := input_text; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_font.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L125) · [SDL_test_font.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27141d3aae5d8b44).

- [`code\test\SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3134)

  Clear the text in a multi-line text output window

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_TextWindowClear(textwin := input_textwin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_font.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L140) · [SDL_test_font.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5714a2aea1dc11d9).

- [`code\test\SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L2376)

  Create a multi-line text output window

  **Результат:** the new window, or NULL on failure.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_TextWindowCreate(x := input_x; y := input_y; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_font.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L84) · [SDL_test_font.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e3e961b3cd4aa7d).

- [`code\test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3140)

  Free the storage associated with a multi-line text output window

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_TextWindowDestroy(textwin := input_textwin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_font.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L149) · [SDL_test_font.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ad38e5d8dd34961).

- [`code\test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L2755)

  Display a multi-line text output window

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_TextWindowDisplay(textwin := input_textwin; renderer := input_renderer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_font.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L98) · [SDL_test_font.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1bc7e26e18f91b3).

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

- [`code\test\SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L2636)

  Process one common argument.

  **Результат:** the number of arguments processed (i.e. 1 for --fullscreen, 2 for --video [videodriver], or -1 on error.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonArg(state := input_state; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L195) · [SDL_test_common.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0eb5d86c8958a162).

- [`code\test\SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L2860)

  Parse command line parameters and create common state.

  **Результат:** a newly allocated common state object.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonCreateState(argv := input_argv; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L176) · [SDL_test_common.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a2388622c76a21d).

- [`code\test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L2652)

  Easy argument handling when test app doesn't need any custom args.

  **Результат:** false if app should quit, true otherwise.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonDefaultArgs(state := input_state; argc := input_argc; argv := input_argv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L229) · [SDL_test_common.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d7806a67602cdc3).

- [`code\test\SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3058)

  Free the common state object.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonDestroyState(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L186) · [SDL_test_common.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2eb3a577b3c01e02).

- [`code\test\SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L2666)

  Common event handler for test windows if you use a standard SDL_main.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonEvent(state := input_state; event := input_event; done := input_done)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L249) · [SDL_test_common.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9efc560d4197637).

- [`code\test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L2607)

  Common event handler for test windows if you use SDL_AppEvent.

  **Результат:** Value suitable for returning from SDL_AppEvent().

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonEventMainCallbacks(state := input_state; event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L258) · [SDL_test_common.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aacf60c815bd8c6).

- [`code\test\SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3049)

  Open test window.

  **Результат:** true if initialization succeeded, false otherwise

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonInit(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L220) · [SDL_test_common.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc8631eacfd90776).

- [`code\test\SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L2622)

  Logs command line usage info.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonLogUsage(state := input_state; argv0 := input_argv0; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L206) · [SDL_test_common.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d44d51384f1df75d).

- [`code\test\SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3064)

  Close test window.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CommonQuit(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L269) · [SDL_test_common.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bf716d27bc91e1e).

- [`code\test\SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L2578)

  Compares 2 memory blocks for equality

  **Результат:** 0 if the left and right memory block are equal, non-zero if they are non-equal.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CompareMemory(actual := input_actual; size_actual := input_size_actual; reference := input_reference; size_reference := input_size_reference)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_compare.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L57) · [SDL_test_compare.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9df95b6f10054b30).

- [`code\test\SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L2823)

  Compares a surface and with reference image data for equality

  **Результат:** 0 if comparison succeeded, >0 (=number of pixels for which the comparison failed) if comparison failed, -1 if any of the surfaces were NULL, -2 if the surface sizes differ.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CompareSurfaces(surface := input_surface; referenceSurface := input_referenceSurface; allowable_error := input_allowable_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_compare.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_compare.c#L36) · [SDL_test_compare.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29618459b4e77723).

- [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L2830)

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CompareSurfacesIgnoreTransparentPixels(surface := input_surface; referenceSurface := input_referenceSurface; allowable_error := input_allowable_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_compare.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5334caecdb104eb2).

- [`code\test\SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L2704)

  calculate a crc32 from a data block

  **Результат:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Crc32Calc(crcContext := input_crcContext; inBuf := input_inBuf; inLen := input_inLen; crc32 := input_crc32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_crc32.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L67) · [SDL_test_crc32.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f67edca75a42f74a).

- [`code\test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L2713)

  Include memory block in crc

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcBuffer(crcContext := input_crcContext; inBuf := input_inBuf; inLen := input_inLen; crc32 := input_crc32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_crc32.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L121) · [SDL_test_crc32.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dba0018fdad40a93).

- [`code\test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L2679)

  Finish crc calculation

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcEnd(crcContext := input_crcContext; crc32 := input_crc32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_crc32.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L103) · [SDL_test_crc32.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5bede672c19dfef).

- [`code\test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L2686)

  Same routine broken down into three steps

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcStart(crcContext := input_crcContext; crc32 := input_crc32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_crc32.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L85) · [SDL_test_crc32.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad3821105a8651e).

- [`code\test\SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3076)

  clean up CRC context

  **Результат:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Crc32Done(crcContext := input_crcContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_crc32.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L103) · [SDL_test_crc32.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7e4be03eb413e17).

- [`code\test\SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3083)

  Initialize the CRC context

  **Результат:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Crc32Init(crcContext := input_crcContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_crc32.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L22) · [SDL_test_crc32.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94bbf4b3f87526f3).

- [`code\test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L2593)

  Create a new test suite runner, that will execute the given test suites. It will register the harness cli arguments to the common SDL state.

  **Результат:** the test run result: 0 when all tests passed, 1 if any tests failed.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_CreateTestSuiteRunner(state := input_state; testSuites := input_testSuites)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_harness.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L117) · [SDL_test_harness.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78dc7a18ef3c421a).

- [`code\test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3124)

  Destroy a test suite runner. It will unregister the harness cli arguments to the common SDL state.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_DestroyTestSuiteRunner(runner := input_runner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_harness.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L128) · [SDL_test_harness.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87eaf041a0d1cdba).

- [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3115)

  Execute a test suite, using the configured run seed, execution key, filter, etc.

  **Результат:** the test run result: 0 when all tests passed, 1 if any tests failed.

  Test run result; 0 when all tests passed, 1 if any tests failed.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_ExecuteTestSuiteRunner(runner := input_runner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_harness.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_harness.c#L347) · [SDL_test_harness.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_235cfe5d075ccde0).

- [`code\test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L2846)

  Generates a random run seed string for the harness. The generated seed will contain alphanumeric characters (0-9A-Z).

  **Результат:** A null-terminated seed string and equal to the in put buffer on success, NULL on failure

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_GenerateRunSeed(buffer := input_buffer; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_harness.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L101) · [SDL_test_harness.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d531324085bc83c).

- [`code\test\SDLTest_Log`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87075ec1a955b8e4)

  Prints given message with a timestamp in the TEST category and INFO priority.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [SDL_test_log.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L53) · [SDL_test_log.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87075ec1a955b8e4).

- [`code\test\SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3013)

  Print a log of any outstanding allocations

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_LogAllocations()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_memory.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L53) · [SDL_test_memory.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2db9bcc188efc32).

- [`code\test\SDLTest_LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b0fb5171c651842)

  Prints given message with a timestamp in the TEST category and the ERROR priority.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [SDL_test_log.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L70) · [SDL_test_log.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b0fb5171c651842).

- [`code\test\SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L2560)

  Prints given prefix and buffer. Non-printible characters in the raw data are substituted by printible alternatives.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_LogEscapedString(prefix := input_prefix; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_log.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L60) · [SDL_test_log.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_972012bd5d51e978).

- [`code\test\SDLTest_LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0125dc42f7663f47)

  Prints given message with a timestamp in the TEST category and given priority.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [SDL_test_log.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L45) · [SDL_test_log.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0125dc42f7663f47).

- [`code\test\SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3095)

  complete digest computation

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Md5Final(mdContext := input_mdContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_md5.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_md5.c#L181) · [SDL_test_md5.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd210fd4eb079d50).

- [`code\test\SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3102)

  initialize the context

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Md5Init(mdContext := input_mdContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_md5.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_md5.c#L106) · [SDL_test_md5.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7a46637a19e82b9).

- [`code\test\SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L2729)

  update digest from variable length data

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_Md5Update(mdContext := input_mdContext; inBuf := input_inBuf; inLen := input_inLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_md5.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_md5.c#L128) · [SDL_test_md5.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4414471d7655621c).

- [`code\test\SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L2358)

  Print the details of an event.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_PrintEvent(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_common.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L240) · [SDL_test_common.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7410e463c123a179).

- [`code\test\SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3025)

  Fill allocations with random data

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandFillAllocations()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_memory.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L46) · [SDL_test_memory.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce71b6d798558c19).

- [`code\test\SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3037)

  Start tracking SDL memory allocations

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_TrackAllocations()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_memory.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L39) · [SDL_test_memory.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a37389a2b736f927).

### Тестовые данные и случайные входы

Генераторы подготавливают значения для проверок и исследуют разные входные случаи.

| Аргументы | Назначение и применение |
| --- | --- |
| `execKey` | Начальное состояние генератора, позволяющее воспроизвести тестовые входы. |
| `size`, `maxLength` | Точная или предельная длина создаваемой ASCII-строки. |
| `min`, `max`, `boundary1`, `boundary2`, `validDomain` | Границы числового диапазона. `validDomain` выбирает граничные значения внутри интервала либо рядом с ним снаружи. |

- [`code\test\SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2348)

  Initializes the fuzzer for a test

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_FuzzerInit(execKey := input_execKey)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_fuzzer.c#L42) · [SDL_test_fuzzer.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7eb5d3177373864c).

- [`code\test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L2988)

  Get the invocation count for the fuzzer since last ...FuzzerInit.

  **Результат:** the invocation count.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_GetFuzzerInvocationCount()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L358) · [SDL_test_fuzzer.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19643ae878f58e1d).

- [`code\test\SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L2999)

  Generates random null-terminated string. The minimum length for the string is 1 character, maximum length for the string is 255 characters and it can contain ASCII characters from 32 to 126.

  **Результат:** a newly allocated random string; or NULL if length was invalid or string could not be allocated.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiString()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L321) · [SDL_test_fuzzer.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7d2a7726f9edcfb).

- [`code\test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L2401)

  Generates random null-terminated string. The length for the string is defined by the size parameter. String can contain ASCII characters from 32 to 126.

  **Результат:** a newly allocated random string; or NULL if size was invalid or string could not be allocated.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiStringOfSize(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L345) · [SDL_test_fuzzer.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95221ea3ce7337ef).

- [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L2389)

  Generates random null-terminated string. The maximum length for the string is defined by the maxLength parameter. String can contain ASCII characters from 32 to 126.

  **Результат:** a newly allocated random string; or NULL if maxLength was invalid or string could not be allocated.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiStringWithMaximumLength(maxLength := input_maxLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L332) · [SDL_test_fuzzer.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c24a04c3f96b517).

- [`code\test\SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L2950)

  **Результат:** a random double.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomDouble()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L134) · [SDL_test_fuzzer.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d58ec776a8b0d227).

- [`code\test\SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L2965)

  **Результат:** a random float.

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomFloat()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L128) · [SDL_test_fuzzer.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ccc9bdd03e0af11).

- [`code\test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2338)

  Returns integer in range [min, max] (inclusive). Min and max values can be negative values. If Max in smaller than min, then the values are swapped. Min and max are the same value, that value will be returned.

  **Результат:** a generated random integer in range

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomIntegerInRange(min := input_min; max := input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L308) · [SDL_test_fuzzer.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e01639aad3e018a8).

- [`code\test\SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L2871)

  Returns a random Sint16

  **Результат:** a generated signed integer

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomSint16()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L83) · [SDL_test_fuzzer.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_991ede5a172d6200).

- [`code\test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2419)

  Returns a random boundary value for Sint16 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Результат:** a random boundary value for the given range and domain or SINT16_MIN with error set

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomSint16BoundaryValue(boundary1 := input_boundary1; boundary2 := input_boundary2; validDomain := input_validDomain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L245) · [SDL_test_fuzzer.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f94c7abdc0e565).

- [`code\test\SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L2881)

  Returns a random integer

  **Результат:** a generated integer

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomSint32()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L90) · [SDL_test_fuzzer.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82260a6eff307f9b).

- [`code\test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2437)

  Returns a random boundary value for Sint32 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Результат:** a random boundary value for the given range and domain or SINT32_MIN with error set

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomSint32BoundaryValue(boundary1 := input_boundary1; boundary2 := input_boundary2; validDomain := input_validDomain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L266) · [SDL_test_fuzzer.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22c6750471a01a2a).

- [`code\test\SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L2891)

  Returns random Sint64.

  **Результат:** a generated signed integer

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomSint64()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L111) · [SDL_test_fuzzer.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03b36cf3170d0916).

- [`code\test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2455)

  Returns a random boundary value for Sint64 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Результат:** a random boundary value for the given range and domain or SINT64_MIN with error set

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomSint64BoundaryValue(boundary1 := input_boundary1; boundary2 := input_boundary2; validDomain := input_validDomain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L287) · [SDL_test_fuzzer.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b63dffe26f94270).

- [`code\test\SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L2901)

  Returns a random Sint8

  **Результат:** a generated signed integer

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomSint8()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L69) · [SDL_test_fuzzer.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c10a893abba7a8b).

- [`code\test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2473)

  Returns a random boundary value for Sint8 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Результат:** a random boundary value for the given range and domain or SINT8_MIN with error set

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomSint8BoundaryValue(boundary1 := input_boundary1; boundary2 := input_boundary2; validDomain := input_validDomain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L224) · [SDL_test_fuzzer.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff07f46909ec47c8).

- [`code\test\SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L2911)

  Returns a random Uint16

  **Результат:** a generated integer

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUint16()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L76) · [SDL_test_fuzzer.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af4c621b2151c65b).

- [`code\test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2491)

  Returns a random boundary value for Uint16 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Результат:** a random boundary value for the given range and domain or 0 with error set

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUint16BoundaryValue(boundary1 := input_boundary1; boundary2 := input_boundary2; validDomain := input_validDomain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L161) · [SDL_test_fuzzer.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b10f5e269c7614f9).

- [`code\test\SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L2921)

  Returns a random positive integer

  **Результат:** a generated integer

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUint32()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L97) · [SDL_test_fuzzer.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86b08295347e6758).

- [`code\test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2509)

  Returns a random boundary value for Uint32 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Результат:** a random boundary value for the given range and domain or 0 with error set

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUint32BoundaryValue(boundary1 := input_boundary1; boundary2 := input_boundary2; validDomain := input_validDomain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L182) · [SDL_test_fuzzer.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f55a76a879b4d4f4).

- [`code\test\SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L2931)

  Returns random Uint64.

  **Результат:** a generated integer

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUint64()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L104) · [SDL_test_fuzzer.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1521680e07816c9d).

- [`code\test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2527)

  Returns a random boundary value for Uint64 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Результат:** a random boundary value for the given range and domain or 0 with error set

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUint64BoundaryValue(boundary1 := input_boundary1; boundary2 := input_boundary2; validDomain := input_validDomain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L203) · [SDL_test_fuzzer.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f00ff95009c82561).

- [`code\test\SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L2941)

  Returns a random Uint8

  **Результат:** a generated integer

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUint8()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L62) · [SDL_test_fuzzer.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a1e0bdd04f3111).

- [`code\test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2545)

  Returns a random boundary value for Uint8 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Результат:** a random boundary value for the given range and domain or 0 with error set

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUint8BoundaryValue(boundary1 := input_boundary1; boundary2 := input_boundary2; validDomain := input_validDomain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_test_fuzzer.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L140) · [SDL_test_fuzzer.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24ddb31b7e992bc5).

- [`code\test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L2956)

  **Результат:** a random double in range [0.0 - 1.0]

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUnitDouble()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L123) · [SDL_test_fuzzer.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34208470aff74081).

- [`code\test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L2971)

  **Результат:** a random float in range [0.0 - 1.0]

  **Форма вызова:**

  ```lm2
  code\test\sdl\SDLTest_RandomUnitFloat()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_test_fuzzer.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L118) · [SDL_test_fuzzer.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cddbab3691860360).

[Все группы операторов](../operators.ru.md)
