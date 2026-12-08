# Проверки программ

Проверки программ — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\test`.

Проверка сравнивает полученное значение с ожидаемым и сохраняет сведения о несовпадении. Выбирайте форму сравнения по данным: числа, строки, память и массивы требуют разных проверок; runner объединяет отдельные проверки в запуск.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L2635) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

  Проверка, которая записывает результат в журнал и прерывает исполнение при неуспехе.

  **Форма вызова `SDLTest_Assert`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_assert.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-57)

  Источник: [SDL_test_assert.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L51) · [SDL_test_assert.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a163052d2ec9dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_AssertCheck`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c360ed11dedcd)

  Проверка для тестов, которая записывает результат в журнал, но не прерывает исполнение при неуспехе. Обновляет счётчики проверок.

  **Результат:** Значение assertCondition; вызывающий код может использовать его, чтобы при необходимости прервать исполнение.

  **Форма вызова `SDLTest_AssertCheck`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_assert.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-75)

  Источник: [SDL_test_assert.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L59) · [SDL_test_assert.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d3c360ed11dedcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_AssertPass`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_878c41950e712463)

  Явно отметить проверку как пройденную без проверки условия. Обновляет счётчик проверок.

  **Форма вызова `SDLTest_AssertPass`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_assert.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-101)

  Источник: [SDL_test_assert.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L69) · [SDL_test_assert.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_878c41950e712463).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3535)

  Преобразовать текущие сводные результаты проверок в результат теста.

  **Результат:** TEST_RESULT_PASSED, TEST_RESULT_FAILED или TEST_RESULT_NO_ASSERT.

  **Форма вызова [`SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3535):**

  ```lm2
  code\test\sdl\SDLTest_AssertSummaryToTestResult()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_assert.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-144)

  Источник: [SDL_test_assert.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_assert.c#L141) · [SDL_test_assert.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_032d2e792e125afa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3573)

  Сводка журналов всех утверждений (всего, успешно, неудачно) с момента последнего сброса как INFO или ERROR.

  **Форма вызова [`SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3573):**

  ```lm2
  code\test\sdl\SDLTest_LogAssertSummary()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_assert.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-130)

  Источник: [SDL_test_assert.c:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_assert.c#L126) · [SDL_test_assert.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fd6a6eee46c1162).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3585)

  Сбрасывает счетчики сводки утверждений в ноль.

  **Форма вызова [`SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3585):**

  ```lm2
  code\test\sdl\SDLTest_ResetAssertSummary()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_assert.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-120)

  Источник: [SDL_test_assert.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L76) · [SDL_test_assert.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_231e6af9d127d00e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`code\test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3561)

  Очистка texture, используемых function рисования шрифтов.

  **Форма вызова [`SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3561):**

  ```lm2
  code\test\sdl\SDLTest_CleanupTextDrawing()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_font.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-157)

  Источник: [SDL_test_font.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L158) · [SDL_test_font.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2e7cf43a401cc8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3357)

  Отрисовывает различную информацию об окне (положение, размер и т. д.) в средство визуализации.

  **Форма вызова [`SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3357):**

  ```lm2
  code\test\sdl\SDLTest_CommonDrawWindowInfo(input_renderer input_window input_usedHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-2792)

  Источник: [SDL_test_common.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L277) · [SDL_test_common.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dff39573fe2b6e2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L3325)

  Нарисуйте string текущим установленным шрифтом.

  **Результат:** true в случае успеха, false в случае неудачи.

  **Форма вызова [`SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L3325):**

  ```lm2
  code\test\sdl\SDLTest_DrawCharacter(input_renderer input_x input_y input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_font.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-27)

  Источник: [SDL_test_font.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L47) · [SDL_test_font.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55df08411ca6dffc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L3343)

  Нарисуйте string UTF-8  с использованием текущего установленного шрифта.

  **Результат:** true в случае успеха, false в случае неудачи.

  **Форма вызова [`SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L3343):**

  ```lm2
  code\test\sdl\SDLTest_DrawString(input_renderer input_x input_y input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_font.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-35)

  Источник: [SDL_test_font.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L59) · [SDL_test_font.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_052cd529e09f7567).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowAddText`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534eff25bb3d12b2)

  Добавить текст в окно вывода многострочного текста

  **Форма вызова `SDLTest_TextWindowAddText`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_font.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-74)

  Источник: [SDL_test_font.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L110) · [SDL_test_font.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_534eff25bb3d12b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L3295)

  Добавить текст в окно вывода многострочного текста

  **Форма вызова [`SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L3295):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowAddTextWithLength(input_textwin input_text input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_font.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-86)

  Источник: [SDL_test_font.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L125) · [SDL_test_font.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27141d3aae5d8b44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3688)

  Очистить текст в окне вывода многострочного текста

  **Форма вызова [`SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3688):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowClear(input_textwin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_font.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-135)

  Источник: [SDL_test_font.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L140) · [SDL_test_font.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5714a2aea1dc11d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L2926)

  Создать окно вывода многострочного текста

  **Результат:** новое окно или NULL в случае сбоя.

  **Форма вызова [`SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L2926):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowCreate(input_x input_y input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_font.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-40)

  Источник: [SDL_test_font.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L84) · [SDL_test_font.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e3e961b3cd4aa7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3694)

  Освободите память, связанную с окном вывода многострочного текста.

  **Форма вызова [`SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3694):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowDestroy(input_textwin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_font.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-148)

  Источник: [SDL_test_font.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L149) · [SDL_test_font.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ad38e5d8dd34961).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3307)

  Отображение окна вывода многострочного текста

  **Форма вызова [`SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3307):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowDisplay(input_textwin input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_font.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-62)

  Источник: [SDL_test_font.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L98) · [SDL_test_font.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1bc7e26e18f91b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`code\test\SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L3172)

  Обработайте один общий argument.

  **Результат:** количество обработанных argument (например, 1 для --fullscreen, 2 для --video [videodriver] или -1 в случае ошибки.

  **Форма вызова [`SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L3172):**

  ```lm2
  code\test\sdl\SDLTest_CommonArg(input_state input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-784)

  Источник: [SDL_test_common.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L195) · [SDL_test_common.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0eb5d86c8958a162).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L3414)

  Анализ parameter командной строки и создание общего состояния.

  **Результат:** недавно выделенный object общего состояния.

  **Форма вызова [`SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L3414):**

  ```lm2
  code\test\sdl\SDLTest_CommonCreateState(input_argv input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-701)

  Источник: [SDL_test_common.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L176) · [SDL_test_common.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a2388622c76a21d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L3188)

  Простая обработка argument, когда тестовому приложению не нужны специальные argument.

  **Результат:** false, если приложение должно закрыться, в противном случае — true.

  **Форма вызова [`SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L3188):**

  ```lm2
  code\test\sdl\SDLTest_CommonDefaultArgs(input_state input_argc input_argv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-826)

  Источник: [SDL_test_common.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L229) · [SDL_test_common.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d7806a67602cdc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3612)

  Освободите общий object состояния.

  **Форма вызова [`SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3612):**

  ```lm2
  code\test\sdl\SDLTest_CommonDestroyState(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-779)

  Источник: [SDL_test_common.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L186) · [SDL_test_common.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2eb3a577b3c01e02).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3202)

  Общий event handler для тестовых окон, если вы используете стандартный SDL_main.

  **Форма вызова [`SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3202):**

  ```lm2
  code\test\sdl\SDLTest_CommonEvent(input_state input_event input_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-2749)

  Источник: [SDL_test_common.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L249) · [SDL_test_common.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9efc560d4197637).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3216)

  Общий event handler для тестовых окон, если вы используете SDL_AppEvent.

  **Результат:** Значение, подходящее для возврата из SDL_AppEvent().

  **Форма вызова [`SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3216):**

  ```lm2
  code\test\sdl\SDLTest_CommonEventMainCallbacks(input_state input_event)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-2284)

  Источник: [SDL_test_common.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L258) · [SDL_test_common.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4aacf60c815bd8c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3603)

  Открыть тестовое окно.

  **Результат:** true, если инициализация прошла успешно, в противном случае — false

  **Форма вызова [`SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3603):**

  ```lm2
  code\test\sdl\SDLTest_CommonInit(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-1224)

  Источник: [SDL_test_common.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L220) · [SDL_test_common.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc8631eacfd90776).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3158)

  Регистрирует информацию об использовании командной строки.

  **Форма вызова [`SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3158):**

  ```lm2
  code\test\sdl\SDLTest_CommonLogUsage(input_state input_argv0 input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-801)

  Источник: [SDL_test_common.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L206) · [SDL_test_common.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d44d51384f1df75d).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3618)

  Закройте тестовое окно.

  **Форма вызова [`SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3618):**

  ```lm2
  code\test\sdl\SDLTest_CommonQuit(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-2756)

  Источник: [SDL_test_common.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L269) · [SDL_test_common.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bf716d27bc91e1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L3128)

  Сравнивает блоки memory 2 на равенство.

  **Результат:** 0, если левый и правый блоки memory равны, ненулевой, если они не равны.

  **Форма вызова [`SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L3128):**

  ```lm2
  code\test\sdl\SDLTest_CompareMemory(input_actual input_size_actual input_reference input_size_reference)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_compare.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=ru#line-250)

  Источник: [SDL_test_compare.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L57) · [SDL_test_compare.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9df95b6f10054b30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L3375)

  Сравнивает поверхность и данные эталонного изображения на предмет равенства.

  **Результат:** 0, если сравнение удалось, >0 (=количество пикселей, для которых сравнение не удалось), если сравнение не удалось, -1, если какая-либо из поверхностей была NULL, -2 , если размеры поверхностей различаются.

  **Форма вызова [`SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L3375):**

  ```lm2
  code\test\sdl\SDLTest_CompareSurfaces(input_surface input_referenceSurface input_allowable_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_compare.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=ru#line-37)

  Источник: [SDL_test_compare.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_compare.c#L36) · [SDL_test_compare.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29618459b4e77723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L3384)

  **Форма вызова [`SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L3384):**

  ```lm2
  code\test\sdl\SDLTest_CompareSurfacesIgnoreTransparentPixels(input_surface input_referenceSurface input_allowable_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_compare.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=ru#line-142)

  Источник: [SDL_test_compare.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L55) · [SDL_test_compare.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_compare.c#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5334caecdb104eb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L3256)

  вычислить crc32 из блока данных

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L3256):**

  ```lm2
  code\test\sdl\SDLTest_Crc32Calc(input_crcContext input_inBuf input_inLen input_crc32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_crc32.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-68)

  Источник: [SDL_test_crc32.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L67) · [SDL_test_crc32.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f67edca75a42f74a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L3265)

  Включить блок memory в crc

  **Форма вызова [`SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L3265):**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcBuffer(input_crcContext input_inBuf input_inLen input_crc32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_crc32.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-123)

  Источник: [SDL_test_crc32.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L121) · [SDL_test_crc32.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dba0018fdad40a93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3230)

  Завершить расчет CRC

  **Форма вызова [`SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3230):**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcEnd(input_crcContext input_crc32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_crc32.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-105)

  Источник: [SDL_test_crc32.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L103) · [SDL_test_crc32.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5bede672c19dfef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3238)

  Та же процедура, разбитая на три этапа

  **Форма вызова [`SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3238):**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcStart(input_crcContext input_crc32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_crc32.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-87)

  Источник: [SDL_test_crc32.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L85) · [SDL_test_crc32.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad3821105a8651e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3630)

  очистить context CRC

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3630):**

  ```lm2
  code\test\sdl\SDLTest_Crc32Done(input_crcContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_crc32.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-153)

  Источник: [SDL_test_crc32.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L103) · [SDL_test_crc32.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7e4be03eb413e17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3637)

  Инициализируйте context CRC.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3637):**

  ```lm2
  code\test\sdl\SDLTest_Crc32Init(input_crcContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_crc32.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-30)

  Источник: [SDL_test_crc32.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_crc32.c#L22) · [SDL_test_crc32.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94bbf4b3f87526f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3143)

  Создайте новый исполнитель набора тестов, который будет выполнять заданные наборы тестов. Он зарегистрирует argument интерфейса жгута в общем состоянии SDL.

  **Результат:** результат тестового запуска: 0, если все тесты пройдены, 1, если какие-либо тесты не пройдены.

  **Форма вызова [`SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3143):**

  ```lm2
  code\test\sdl\SDLTest_CreateTestSuiteRunner(input_state input_testSuites)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_harness.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-821)

  Источник: [SDL_test_harness.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L117) · [SDL_test_harness.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78dc7a18ef3c421a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3678)

  Уничтожьте средство запуска набора тестов. Он отменит регистрацию argument командной строки в общем состоянии SDL.

  **Форма вызова [`SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3678):**

  ```lm2
  code\test\sdl\SDLTest_DestroyTestSuiteRunner(input_runner)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_harness.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-856)

  Источник: [SDL_test_harness.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L128) · [SDL_test_harness.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87eaf041a0d1cdba).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3669)

  Выполните набор тестов, используя настроенное начальное число запуска, ключ выполнения, фильтр и т. д.

  **Результат:** результат тестового запуска: 0, если все тесты пройдены, 1, если какие-либо тесты не пройдены.

  Результат тестового запуска; 0, если все тесты пройдены, 1, если какие-либо тесты не пройдены.

  **Форма вызова [`SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3669):**

  ```lm2
  code\test\sdl\SDLTest_ExecuteTestSuiteRunner(input_runner)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_harness.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-357)

  Источник: [SDL_test_harness.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_harness.c#L347) · [SDL_test_harness.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_235cfe5d075ccde0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L3400)

  Генерирует исходную string случайного запуска для жгута. Сгенерированное начальное число будет содержать буквенно-цифровые символы (0-9A-Z).

  **Результат:** Исходная string с нулевым завершением, равная входному buffer в случае успеха, NULL в случае неудачи.

  **Форма вызова [`SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L3400):**

  ```lm2
  code\test\sdl\SDLTest_GenerateRunSeed(input_buffer input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_harness.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-68)

  Источник: [SDL_test_harness.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L101) · [SDL_test_harness.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d531324085bc83c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Log`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87075ec1a955b8e4)

  Печатает данное сообщение с отметкой времени в категории TEST и приоритетом INFO.

  **Форма вызова `SDLTest_Log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_log.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=ru#line-109)

  Источник: [SDL_test_log.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L53) · [SDL_test_log.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87075ec1a955b8e4).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3567)

  Распечатайте журнал всех невыполненных ассигнований

  **Форма вызова [`SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3567):**

  ```lm2
  code\test\sdl\SDLTest_LogAllocations()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_memory.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=ru#line-359)

  Источник: [SDL_test_memory.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L53) · [SDL_test_memory.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2db9bcc188efc32).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b0fb5171c651842)

  Печатает данное сообщение с отметкой времени в категории TEST и приоритетом ERROR.

  **Форма вызова `SDLTest_LogError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_log.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=ru#line-121)

  Источник: [SDL_test_log.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L70) · [SDL_test_log.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b0fb5171c651842).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L3110)

  Печатает заданный префикс и buffer. Непечатаемые символы в необработанных данных заменяются печатными альтернативами.

  **Форма вызова [`SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L3110):**

  ```lm2
  code\test\sdl\SDLTest_LogEscapedString(input_prefix input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_log.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=ru#line-139)

  Источник: [SDL_test_log.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L60) · [SDL_test_log.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_972012bd5d51e978).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0125dc42f7663f47)

  Печатает данное сообщение с отметкой времени в категории TEST и заданным приоритетом.

  **Форма вызова `SDLTest_LogMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_log.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=ru#line-97)

  Источник: [SDL_test_log.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L45) · [SDL_test_log.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0125dc42f7663f47).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3649)

  полное вычисление дайджеста

  **Форма вызова [`SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3649):**

  ```lm2
  code\test\sdl\SDLTest_Md5Final(input_mdContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_md5.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-186)

  Источник: [SDL_test_md5.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_md5.c#L181) · [SDL_test_md5.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd210fd4eb079d50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3656)

  инициализировать context

  **Форма вызова [`SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3656):**

  ```lm2
  code\test\sdl\SDLTest_Md5Init(input_mdContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_md5.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-111)

  Источник: [SDL_test_md5.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_md5.c#L106) · [SDL_test_md5.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7a46637a19e82b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L3281)

  обновить дайджест из данных переменной длины

  **Форма вызова [`SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L3281):**

  ```lm2
  code\test\sdl\SDLTest_Md5Update(input_mdContext input_inBuf input_inLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_md5.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-134)

  Источник: [SDL_test_md5.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_md5.c#L128) · [SDL_test_md5.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4414471d7655621c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3704)

  Распечатайте подробную информацию о событии.

  **Форма вызова [`SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3704):**

  ```lm2
  code\test\sdl\SDLTest_PrintEvent(input_event)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_common.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-1656)

  Источник: [SDL_test_common.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L240) · [SDL_test_common.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7410e463c123a179).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3579)

  Заполните распределения случайными данными

  **Форма вызова [`SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3579):**

  ```lm2
  code\test\sdl\SDLTest_RandFillAllocations()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_memory.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=ru#line-352)

  Источник: [SDL_test_memory.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L46) · [SDL_test_memory.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce71b6d798558c19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3591)

  Начните отслеживать распределение memory SDL

  **Форма вызова [`SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3591):**

  ```lm2
  code\test\sdl\SDLTest_TrackAllocations()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_memory.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=ru#line-289)

  Источник: [SDL_test_memory.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L39) · [SDL_test_memory.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a37389a2b736f927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Тестовые данные и случайные входы

Генераторы подготавливают значения для проверок и исследуют разные входные случаи.

| Аргументы | Назначение и применение |
| --- | --- |
| `execKey` | Начальное состояние генератора, позволяющее воспроизвести тестовые входы. |
| `size`, `maxLength` | Точная или предельная длина создаваемой ASCII-строки. |
| `min`, `max`, `boundary1`, `boundary2`, `validDomain` | Границы числового диапазона. `validDomain` выбирает граничные значения внутри интервала либо рядом с ним снаружи. |

- [`code\test\SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2888)

  Инициализирует фаззер для теста

  **Форма вызова [`SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2888):**

  ```lm2
  code\test\sdl\SDLTest_FuzzerInit(input_execKey)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-46)

  Источник: [SDL_test_fuzzer.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/test/SDL_test_fuzzer.c#L42) · [SDL_test_fuzzer.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7eb5d3177373864c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3542)

  Получите количество вызовов фаззера с момента последнего ...FuzzerInit.

  **Результат:** количество вызовов.

  **Форма вызова [`SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3542):**

  ```lm2
  code\test\sdl\SDLTest_GetFuzzerInvocationCount()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-52)

  Источник: [SDL_test_fuzzer.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L358) · [SDL_test_fuzzer.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19643ae878f58e1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3553)

  Генерирует случайную string с нулевым завершением. Минимальная длина string — символ 1, максимальная длина string — символы 255, и она может содержать символы ASCII от 32 до 126.

  **Результат:** вновь выделенная случайная string; или NULL, если длина недопустима или string невозможно выделить.

  **Форма вызова [`SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3553):**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiString()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-449)

  Источник: [SDL_test_fuzzer.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L321) · [SDL_test_fuzzer.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7d2a7726f9edcfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L2951)

  Генерирует случайную string с нулевым завершением. Длина string определяется parameter size. string может содержать символы ASCII от 32 до 126.

  **Результат:** вновь выделенная случайная string; или NULL, если размер недействителен или string невозможно выделить.

  **Форма вызова [`SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L2951):**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiStringOfSize(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-470)

  Источник: [SDL_test_fuzzer.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L345) · [SDL_test_fuzzer.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95221ea3ce7337ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L2939)

  Генерирует случайную string с нулевым завершением. Максимальная длина string определяется parameter maxLength. string может содержать символы ASCII от 32 до 126.

  **Результат:** вновь выделенная случайная string; или NULL, если maxLength недействителен или string невозможно выделить.

  **Форма вызова [`SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L2939):**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiStringWithMaximumLength(input_maxLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-454)

  Источник: [SDL_test_fuzzer.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L332) · [SDL_test_fuzzer.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c24a04c3f96b517).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3504)

  **Результат:** случайный double.

  **Форма вызова [`SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3504):**

  ```lm2
  code\test\sdl\SDLTest_RandomDouble()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-434)

  Источник: [SDL_test_fuzzer.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L134) · [SDL_test_fuzzer.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d58ec776a8b0d227).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3519)

  **Результат:** случайный float.

  **Форма вызова [`SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3519):**

  ```lm2
  code\test\sdl\SDLTest_RandomFloat()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-414)

  Источник: [SDL_test_fuzzer.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L128) · [SDL_test_fuzzer.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ccc9bdd03e0af11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2828)

  Возвращает integer в диапазоне [мин, максимум] (включительно). Минимальные и максимальные значения могут быть отрицательными. Если Max меньше min, значения меняются местами. Минимальное и максимальное значения — одно и то же, это значение будет возвращено.

  **Результат:** сгенерированное случайное integer в диапазоне

  **Форма вызова [`SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2828):**

  ```lm2
  code\test\sdl\SDLTest_RandomIntegerInRange(input_min input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-131)

  Источник: [SDL_test_fuzzer.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L308) · [SDL_test_fuzzer.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e01639aad3e018a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3425)

  Возвращает случайный Sint16

  **Результат:** сгенерированное integer со знаком

  **Форма вызова [`SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3425):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint16()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-78)

  Источник: [SDL_test_fuzzer.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L83) · [SDL_test_fuzzer.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_991ede5a172d6200).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2969)

  Возвращает случайное граничное значение для Sint16 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или SINT16_MIN с набором ошибок

  **Форма вызова [`SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2969):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint16BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-374)

  Источник: [SDL_test_fuzzer.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L245) · [SDL_test_fuzzer.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3f94c7abdc0e565).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3435)

  Возвращает случайное integer

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3435):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint32()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-92)

  Источник: [SDL_test_fuzzer.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L90) · [SDL_test_fuzzer.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82260a6eff307f9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2987)

  Возвращает случайное граничное значение для Sint32 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или SINT32_MIN с набором ошибок

  **Форма вызова [`SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2987):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint32BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-384)

  Источник: [SDL_test_fuzzer.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L266) · [SDL_test_fuzzer.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22c6750471a01a2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3445)

  Возвращает случайный Sint64.

  **Результат:** сгенерированное integer со знаком

  **Форма вызова [`SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3445):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint64()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-115)

  Источник: [SDL_test_fuzzer.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L111) · [SDL_test_fuzzer.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03b36cf3170d0916).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3005)

  Возвращает случайное граничное значение для Sint64 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или SINT64_MIN с набором ошибок

  **Форма вызова [`SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3005):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint64BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-399)

  Источник: [SDL_test_fuzzer.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L287) · [SDL_test_fuzzer.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b63dffe26f94270).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3455)

  Возвращает случайный Sint8

  **Результат:** сгенерированное integer со знаком

  **Форма вызова [`SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3455):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint8()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-64)

  Источник: [SDL_test_fuzzer.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L69) · [SDL_test_fuzzer.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c10a893abba7a8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3023)

  Возвращает случайное граничное значение для Sint8 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или SINT8_MIN с набором ошибок

  **Форма вызова [`SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3023):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint8BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-364)

  Источник: [SDL_test_fuzzer.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L224) · [SDL_test_fuzzer.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff07f46909ec47c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3465)

  Возвращает случайный Uint16

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3465):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint16()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-71)

  Источник: [SDL_test_fuzzer.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L76) · [SDL_test_fuzzer.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af4c621b2151c65b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3041)

  Возвращает случайное граничное значение для Uint16 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или 0 с набором ошибок

  **Форма вызова [`SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3041):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint16BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-247)

  Источник: [SDL_test_fuzzer.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L161) · [SDL_test_fuzzer.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b10f5e269c7614f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3475)

  Возвращает случайное положительное integer

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3475):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint32()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-85)

  Источник: [SDL_test_fuzzer.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L97) · [SDL_test_fuzzer.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86b08295347e6758).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3059)

  Возвращает случайное граничное значение для Uint32 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или 0 с набором ошибок

  **Форма вызова [`SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3059):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint32BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-256)

  Источник: [SDL_test_fuzzer.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L182) · [SDL_test_fuzzer.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f55a76a879b4d4f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3485)

  Возвращает случайный Uint64.

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3485):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint64()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-99)

  Источник: [SDL_test_fuzzer.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L104) · [SDL_test_fuzzer.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1521680e07816c9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3077)

  Возвращает случайное граничное значение для Uint64 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или 0 с набором ошибок

  **Форма вызова [`SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3077):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint64BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-269)

  Источник: [SDL_test_fuzzer.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L203) · [SDL_test_fuzzer.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f00ff95009c82561).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3495)

  Возвращает случайный Uint8

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3495):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint8()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-57)

  Источник: [SDL_test_fuzzer.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L62) · [SDL_test_fuzzer.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23a1e0bdd04f3111).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3095)

  Возвращает случайное граничное значение для Uint8 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или 0 с набором ошибок

  **Форма вызова [`SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3095):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint8BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_test_fuzzer.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-238)

  Источник: [SDL_test_fuzzer.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L140) · [SDL_test_fuzzer.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24ddb31b7e992bc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3510)

  **Результат:** случайный double в диапазоне [0.0 - 1.0]

  **Форма вызова [`SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3510):**

  ```lm2
  code\test\sdl\SDLTest_RandomUnitDouble()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-429)

  Источник: [SDL_test_fuzzer.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L123) · [SDL_test_fuzzer.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34208470aff74081).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3525)

  **Результат:** случайный float в диапазоне [0.0 - 1.0]

  **Форма вызова [`SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3525):**

  ```lm2
  code\test\sdl\SDLTest_RandomUnitFloat()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_test_fuzzer.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-409)

  Источник: [SDL_test_fuzzer.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L118) · [SDL_test_fuzzer.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cddbab3691860360).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
