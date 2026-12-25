# Проверки программ

Проверки программ — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `code.test`.

Проверка сравнивает полученное значение с ожидаемым и сохраняет сведения о несовпадении. Выбирайте форму сравнения по данным: числа, строки, память и массивы требуют разных проверок; runner объединяет отдельные проверки в запуск.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/code.lm2#L2610) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`code.test\SDLTest_Assert`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a163052d2ec9dc)

  Проверка, которая записывает результат в журнал и прерывает исполнение при неуспехе.

  **Форма вызова `SDLTest_Assert`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_assert.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-57)

  Источник: [SDL_test_assert.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-51) · [Описание LMX: platform_extra_sdl3.lmx:4534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4534) · [SDL_test_assert.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-57) · [Описание LMX: platform_extra_sdl3.lmx:4534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a163052d2ec9dc).

  <a id="reading-method-capi_d8a163052d2ec9dc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_AssertCheck`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c360ed11dedcd)

  Проверка для тестов, которая записывает результат в журнал, но не прерывает исполнение при неуспехе. Обновляет счётчики проверок.

  **Результат:** Значение assertCondition; вызывающий код может использовать его, чтобы при необходимости прервать исполнение.

  **Форма вызова `SDLTest_AssertCheck`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_assert.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-75)

  Источник: [SDL_test_assert.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-59) · [Описание LMX: platform_extra_sdl3.lmx:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4535) · [SDL_test_assert.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-67) · [Описание LMX: platform_extra_sdl3.lmx:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4535)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d3c360ed11dedcd).

  <a id="reading-method-capi_8d3c360ed11dedcd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_AssertPass`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_878c41950e712463)

  Явно отметить проверку как пройденную без проверки условия. Обновляет счётчик проверок.

  **Форма вызова `SDLTest_AssertPass`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_assert.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-101)

  Источник: [SDL_test_assert.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-69) · [Описание LMX: platform_extra_sdl3.lmx:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4536) · [SDL_test_assert.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-74) · [Описание LMX: platform_extra_sdl3.lmx:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_878c41950e712463).

  <a id="reading-method-capi_878c41950e712463"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3486)

  Преобразовать текущие сводные результаты проверок в результат теста.

  **Результат:** TEST_RESULT_PASSED, TEST_RESULT_FAILED или TEST_RESULT_NO_ASSERT.

  **Форма вызова [`SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3486):**

  ```lm2
  code.test\sdl\SDLTest_AssertSummaryToTestResult()
  ```

  <a id="worked-capi_032d2e792e125afa"></a>
  **Пример на LMX · `SDLTest_AssertSummaryToTestResult`**

  Сверим ответ `SDLTest_AssertSummaryToTestResult` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := code.test\sdl\SDLTest_AssertSummaryToTestResult()
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразует текущее состояние проверок в результат теста.

  </details>

  **Реализация C:** [SDL_test_assert.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-144)

  Источник: [SDL_test_assert.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-141) · [SDL_test_assert.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-86) · [LMX adapter: code.lm2:3479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_032d2e792e125afa).

  <a id="reading-method-capi_032d2e792e125afa"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3524)

  Сводка журналов всех утверждений (всего, успешно, неудачно) с момента последнего сброса как INFO или ERROR.

  **Форма вызова [`SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3524):**

  ```lm2
  code.test\sdl\SDLTest_LogAssertSummary()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сводка журналов всех утверждений (всего, успешно, неудачно) с момента последнего сброса как INFO (сбой == 0) или ERROR (сбой > 0).

  </details>

  **Реализация C:** [SDL_test_assert.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-130)

  Источник: [SDL_test_assert.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-126) · [SDL_test_assert.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-81) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fd6a6eee46c1162).

  <a id="reading-method-capi_5fd6a6eee46c1162"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3536)

  Сбрасывает счетчики сводки утверждений в ноль.

  **Форма вызова [`SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3536):**

  ```lm2
  code.test\sdl\SDLTest_ResetAssertSummary()
  ```

  **Реализация C:** [SDL_test_assert.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=ru#line-120)

  Источник: [SDL_test_assert.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-76) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507) · [SDL_test_assert.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=ru#line-79) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_231e6af9d127d00e).

  <a id="reading-method-capi_231e6af9d127d00e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`code.test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3512)

  Очистка texture, используемых function рисования шрифтов.

  **Форма вызова [`SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3512):**

  ```lm2
  code.test\sdl\SDLTest_CleanupTextDrawing()
  ```

  **Реализация C:** [SDL_test_font.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-157)

  Источник: [SDL_test_font.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-158) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507) · [SDL_test_font.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-161) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2e7cf43a401cc8f).

  <a id="reading-method-capi_b2e7cf43a401cc8f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3309)

  Отрисовывает различную информацию об окне (положение, размер и т. д.) в средство визуализации.

  **Форма вызова [`SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3309):**

  ```lm2
  code.test\sdl\SDLTest_CommonDrawWindowInfo(input_renderer input_window input_usedHeight)
  ```

  **Реализация C:** [SDL_test_common.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-2792)

  Источник: [SDL_test_common.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-277) · [LMX adapter: code.lm2:3300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3300) · [SDL_test_common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-285) · [LMX adapter: code.lm2:3300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dff39573fe2b6e2e).

  <a id="reading-method-capi_dff39573fe2b6e2e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L3278)

  Нарисуйте string текущим установленным шрифтом.

  **Результат:** true в случае успеха, false в случае неудачи.

  **Форма вызова [`SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L3278):**

  ```lm2
  code.test\sdl\SDLTest_DrawCharacter(input_renderer input_x input_y input_c)
  ```

  **Реализация C:** [SDL_test_font.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-27)

  Источник: [SDL_test_font.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-47) · [LMX adapter: code.lm2:3266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3266) · [SDL_test_font.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-57) · [LMX adapter: code.lm2:3266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55df08411ca6dffc).

  <a id="reading-method-capi_55df08411ca6dffc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L3295)

  Нарисуйте string UTF-8  с использованием текущего установленного шрифта.

  **Результат:** true в случае успеха, false в случае неудачи.

  **Форма вызова [`SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L3295):**

  ```lm2
  code.test\sdl\SDLTest_DrawString(input_renderer input_x input_y input_s)
  ```

  <a id="worked-capi_052cd529e09f7567"></a>
  **Пример на LMX · `SDLTest_DrawString`**

  Сохраним ответ `SDLTest_DrawString` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool code.test\sdl\SDLTest_DrawString(renderer x y s)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В настоящее время шрифт поддерживает только символы из наборов Basic Latin и Latin-1 Supplement.

  </details>

  **Реализация C:** [SDL_test_font.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-35)

  Источник: [SDL_test_font.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-59) · [LMX adapter: code.lm2:3283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3283) · [SDL_test_font.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-71) · [LMX adapter: code.lm2:3283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_052cd529e09f7567).

  <a id="reading-method-capi_052cd529e09f7567"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_TextWindowAddText`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534eff25bb3d12b2)

  Добавить текст в окно вывода многострочного текста

  **Форма вызова `SDLTest_TextWindowAddText`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавляет UTF-8 text в конец текущего текста. Символ новой строки начинает новую строку текста. Символ возврата удаляет последний символ или, если строка пуста, удаляет строку и переходит к концу предыдущей строки.

  ... дополнительные parameter, соответствующие token % в строке `fmt`, если таковые имеются

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_test_font.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-74)

  Источник: [SDL_test_font.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-110) · [Описание LMX: platform_extra_sdl3.lmx:4607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4607) · [SDL_test_font.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-123) · [Описание LMX: platform_extra_sdl3.lmx:4607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4607)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_534eff25bb3d12b2).

  <a id="reading-method-capi_534eff25bb3d12b2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L3249)

  Добавить текст в окно вывода многострочного текста

  **Форма вызова [`SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L3249):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowAddTextWithLength(input_textwin input_text input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавляет UTF-8 text в конец текущего текста. Символ новой строки начинает новую строку текста. Символ возврата удаляет последний символ или, если строка пуста, удаляет строку и переходит к концу предыдущей строки.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_test_font.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-86)

  Источник: [SDL_test_font.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-125) · [LMX adapter: code.lm2:3240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3240) · [SDL_test_font.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-138) · [LMX adapter: code.lm2:3240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3240)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27141d3aae5d8b44).

  <a id="reading-method-capi_27141d3aae5d8b44"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3639)

  Очистить текст в окне вывода многострочного текста

  **Форма вызова [`SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3639):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowClear(input_textwin)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_test_font.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-135)

  Источник: [SDL_test_font.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-140) · [LMX adapter: code.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3634) · [SDL_test_font.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-147) · [LMX adapter: code.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3634)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5714a2aea1dc11d9).

  <a id="reading-method-capi_5714a2aea1dc11d9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L2888)

  Создать окно вывода многострочного текста

  **Результат:** новое окно или NULL в случае сбоя.

  **Форма вызова [`SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L2888):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowCreate(input_x input_y input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_test_font.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-40)

  Источник: [SDL_test_font.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-84) · [LMX adapter: code.lm2:2878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2878) · [SDL_test_font.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-96) · [LMX adapter: code.lm2:2878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2878)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e3e961b3cd4aa7d).

  <a id="reading-method-capi_8e3e961b3cd4aa7d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3645)

  Освободите память, связанную с окном вывода многострочного текста.

  **Форма вызова [`SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3645):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowDestroy(input_textwin)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_test_font.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-148)

  Источник: [SDL_test_font.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-149) · [LMX adapter: code.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3634) · [SDL_test_font.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-156) · [LMX adapter: code.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3634)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ad38e5d8dd34961).

  <a id="reading-method-capi_8ad38e5d8dd34961"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3261)

  Отображение окна вывода многострочного текста

  **Форма вызова [`SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3261):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowDisplay(input_textwin input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызывать в каждом frame для отображения текста.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_test_font.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=ru#line-62)

  Источник: [SDL_test_font.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-98) · [LMX adapter: code.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3254) · [SDL_test_font.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=ru#line-108) · [LMX adapter: code.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1bc7e26e18f91b3).

  <a id="reading-method-capi_e1bc7e26e18f91b3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`code.test\SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L3126)

  Обработайте один общий argument.

  **Результат:** количество обработанных argument (например, 1 для --fullscreen, 2 для --video [videodriver] или -1 в случае ошибки.

  **Форма вызова [`SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L3126):**

  ```lm2
  code.test\sdl\SDLTest_CommonArg(input_state input_index)
  ```

  **Реализация C:** [SDL_test_common.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-784)

  Источник: [SDL_test_common.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-195) · [LMX adapter: code.lm2:3117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3117) · [SDL_test_common.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-203) · [LMX adapter: code.lm2:3117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0eb5d86c8958a162).

  <a id="reading-method-capi_0eb5d86c8958a162"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L3365)

  Анализ parameter командной строки и создание общего состояния.

  **Результат:** недавно выделенный object общего состояния.

  **Форма вызова [`SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L3365):**

  ```lm2
  code.test\sdl\SDLTest_CommonCreateState(input_argv input_flags)
  ```

  **Реализация C:** [SDL_test_common.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-701)

  Источник: [SDL_test_common.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-176) · [LMX adapter: code.lm2:3356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3356) · [SDL_test_common.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-184) · [LMX adapter: code.lm2:3356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a2388622c76a21d).

  <a id="reading-method-capi_6a2388622c76a21d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L3142)

  Простая обработка argument, когда тестовому приложению не нужны специальные argument.

  **Результат:** false, если приложение должно закрыться, в противном случае — true.

  **Форма вызова [`SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L3142):**

  ```lm2
  code.test\sdl\SDLTest_CommonDefaultArgs(input_state input_argc input_argv)
  ```

  **Реализация C:** [SDL_test_common.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-826)

  Источник: [SDL_test_common.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-229) · [LMX adapter: code.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3131) · [SDL_test_common.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-238) · [LMX adapter: code.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d7806a67602cdc3).

  <a id="reading-method-capi_4d7806a67602cdc3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3563)

  Освободите общий object состояния.

  **Форма вызова [`SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3563):**

  ```lm2
  code.test\sdl\SDLTest_CommonDestroyState(input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перед вызовом этой function вам следует вызвать SDL_Quit().

  </details>

  **Реализация C:** [SDL_test_common.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-779)

  Источник: [SDL_test_common.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-186) · [LMX adapter: code.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3558) · [SDL_test_common.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-193) · [LMX adapter: code.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2eb3a577b3c01e02).

  <a id="reading-method-capi_2eb3a577b3c01e02"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3156)

  Общий event handler для тестовых окон, если вы используете стандартный SDL_main.

  **Форма вызова [`SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3156):**

  ```lm2
  code.test\sdl\SDLTest_CommonEvent(input_state input_event input_done)
  ```

  **Реализация C:** [SDL_test_common.c:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-2749)

  Источник: [SDL_test_common.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-249) · [LMX adapter: code.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3147) · [SDL_test_common.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-256) · [LMX adapter: code.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9efc560d4197637).

  <a id="reading-method-capi_d9efc560d4197637"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3170)

  Общий event handler для тестовых окон, если вы используете SDL_AppEvent.

  **Результат:** Значение, подходящее для возврата из SDL_AppEvent().

  **Форма вызова [`SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3170):**

  ```lm2
  code.test\sdl\SDLTest_CommonEventMainCallbacks(input_state input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это освобождает _not_ что-либо в `event`.

  </details>

  **Реализация C:** [SDL_test_common.c:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-2284)

  Источник: [SDL_test_common.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-258) · [LMX adapter: code.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3161) · [SDL_test_common.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-267) · [LMX adapter: code.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4aacf60c815bd8c6).

  <a id="reading-method-capi_4aacf60c815bd8c6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3554)

  Открыть тестовое окно.

  **Результат:** true, если инициализация прошла успешно, в противном случае — false

  **Форма вызова [`SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3554):**

  ```lm2
  code.test\sdl\SDLTest_CommonInit(input_state)
  ```

  **Реализация C:** [SDL_test_common.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-1224)

  Источник: [SDL_test_common.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-220) · [LMX adapter: code.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3547) · [SDL_test_common.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-227) · [LMX adapter: code.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc8631eacfd90776).

  <a id="reading-method-capi_dc8631eacfd90776"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3112)

  Регистрирует информацию об использовании командной строки.

  **Форма вызова [`SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3112):**

  ```lm2
  code.test\sdl\SDLTest_CommonLogUsage(input_state input_argv0 input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом регистрируются соответствующие параметры командной строки для используемых подсистем, а также другие общие параметры, а также любые параметры, специфичные для приложения.
  При этом используется function SDL_Log() и разделяется вывод для удобства работы с символьными терминалами 80.

  </details>

  **Реализация C:** [SDL_test_common.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-801)

  Источник: [SDL_test_common.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-206) · [LMX adapter: code.lm2:3102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3102) · [SDL_test_common.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-218) · [LMX adapter: code.lm2:3102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d44d51384f1df75d).

  <a id="reading-method-capi_d44d51384f1df75d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3569)

  Закройте тестовое окно.

  **Форма вызова [`SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3569):**

  ```lm2
  code.test\sdl\SDLTest_CommonQuit(input_state)
  ```

  **Реализация C:** [SDL_test_common.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-2756)

  Источник: [SDL_test_common.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-269) · [LMX adapter: code.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3558) · [SDL_test_common.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-275) · [LMX adapter: code.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bf716d27bc91e1e).

  <a id="reading-method-capi_1bf716d27bc91e1e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L3082)

  Сравнивает блоки memory 2 на равенство.

  **Результат:** 0, если левый и правый блоки memory равны, ненулевой, если они не равны.

  **Форма вызова [`SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L3082):**

  ```lm2
  code.test\sdl\SDLTest_CompareMemory(input_actual input_size_actual input_reference input_size_reference)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_test_compare.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=ru#line-250)

  Источник: [SDL_test_compare.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=ru#line-57) · [LMX adapter: code.lm2:3069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3069) · [SDL_test_compare.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=ru#line-69) · [LMX adapter: code.lm2:3069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9df95b6f10054b30).

  <a id="reading-method-capi_9df95b6f10054b30"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L3326)

  Сравнивает поверхность и данные эталонного изображения на предмет равенства.

  **Результат:** 0, если сравнение удалось, >0 (=количество пикселей, для которых сравнение не удалось), если сравнение не удалось, -1, если какая-либо из поверхностей была NULL, -2 , если размеры поверхностей различаются.

  **Форма вызова [`SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L3326):**

  ```lm2
  code.test\sdl\SDLTest_CompareSurfaces(input_surface input_referenceSurface input_allowable_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сравнить поверхности

  </details>

  **Реализация C:** [SDL_test_compare.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=ru#line-37)

  Источник: [SDL_test_compare.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=ru#line-36) · [SDL_test_compare.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=ru#line-45) · [LMX adapter: code.lm2:3314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29618459b4e77723).

  <a id="reading-method-capi_29618459b4e77723"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L3335)

  **Форма вызова [`SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L3335):**

  ```lm2
  code.test\sdl\SDLTest_CompareSurfacesIgnoreTransparentPixels(input_surface input_referenceSurface input_allowable_error)
  ```

  **Реализация C:** [SDL_test_compare.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=ru#line-142)

  Источник: [SDL_test_compare.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=ru#line-55) · [LMX adapter: code.lm2:3314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3314) · [SDL_test_compare.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5334caecdb104eb2).

  <a id="reading-method-capi_5334caecdb104eb2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L3210)

  вычислить crc32 из блока данных

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L3210):**

  ```lm2
  code.test\sdl\SDLTest_Crc32Calc(input_crcContext input_inBuf input_inLen input_crc32)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершите расчет CRC32 на блоке memory.

  </details>

  **Реализация C:** [SDL_test_crc32.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-68)

  Источник: [SDL_test_crc32.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-67) · [SDL_test_crc32.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=ru#line-84) · [LMX adapter: code.lm2:3197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f67edca75a42f74a).

  <a id="reading-method-capi_f67edca75a42f74a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L3219)

  Включить блок memory в crc

  **Форма вызова [`SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L3219):**

  ```lm2
  code.test\sdl\SDLTest_Crc32CalcBuffer(input_crcContext input_inBuf input_inLen input_crc32)
  ```

  **Реализация C:** [SDL_test_crc32.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-123)

  Источник: [SDL_test_crc32.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-121) · [SDL_test_crc32.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=ru#line-101) · [LMX adapter: code.lm2:3197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dba0018fdad40a93).

  <a id="reading-method-capi_dba0018fdad40a93"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3184)

  Завершить расчет CRC

  **Форма вызова [`SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3184):**

  ```lm2
  code.test\sdl\SDLTest_Crc32CalcEnd(input_crcContext input_crc32)
  ```

  **Реализация C:** [SDL_test_crc32.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-105)

  Источник: [SDL_test_crc32.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-103) · [SDL_test_crc32.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=ru#line-100) · [LMX adapter: code.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5bede672c19dfef).

  <a id="reading-method-capi_f5bede672c19dfef"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3192)

  Та же процедура, разбитая на три этапа

  **Форма вызова [`SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3192):**

  ```lm2
  code.test\sdl\SDLTest_Crc32CalcStart(input_crcContext input_crc32)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начать расчет CRC

  </details>

  **Реализация C:** [SDL_test_crc32.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-87)

  Источник: [SDL_test_crc32.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-85) · [SDL_test_crc32.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=ru#line-98) · [LMX adapter: code.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad3821105a8651e).

  <a id="reading-method-capi_6ad3821105a8651e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3581)

  очистить context CRC

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3581):**

  ```lm2
  code.test\sdl\SDLTest_Crc32Done(input_crcContext)
  ```

  <a id="worked-capi_b7e4be03eb413e17"></a>
  **Пример на LMX · `SDLTest_Crc32Done`**

  Сохраним ответ `SDLTest_Crc32Done` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool code.test\sdl\SDLTest_Crc32Done(crcContext)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [SDL_test_crc32.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-153)

  Источник: [SDL_test_crc32.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=ru#line-103) · [LMX adapter: code.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3574) · [SDL_test_crc32.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=ru#line-113) · [LMX adapter: code.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7e4be03eb413e17).

  <a id="reading-method-capi_b7e4be03eb413e17"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3588)

  Инициализируйте context CRC.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3588):**

  ```lm2
  code.test\sdl\SDLTest_Crc32Init(input_crcContext)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. function инициализирует таблицу crc, необходимую для всех вычислений crc.

  Используется компонентом выполнения теста.
  Исходный код предоставлен А. Шиффлером для проекта GSOC.

  </details>

  **Реализация C:** [SDL_test_crc32.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-30)

  Источник: [SDL_test_crc32.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=ru#line-22) · [SDL_test_crc32.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=ru#line-71) · [LMX adapter: code.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94bbf4b3f87526f3).

  <a id="reading-method-capi_94bbf4b3f87526f3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3097)

  Создайте новый исполнитель набора тестов, который будет выполнять заданные наборы тестов. Он зарегистрирует argument интерфейса жгута в общем состоянии SDL.

  **Результат:** результат тестового запуска: 0, если все тесты пройдены, 1, если какие-либо тесты не пройдены.

  **Форма вызова [`SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3097):**

  ```lm2
  code.test\sdl\SDLTest_CreateTestSuiteRunner(input_state input_testSuites)
  ```

  **Реализация C:** [SDL_test_harness.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-821)

  Источник: [SDL_test_harness.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=ru#line-117) · [LMX adapter: code.lm2:3087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3087) · [SDL_test_harness.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=ru#line-126) · [LMX adapter: code.lm2:3087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3087)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78dc7a18ef3c421a).

  <a id="reading-method-capi_78dc7a18ef3c421a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3629)

  Уничтожьте средство запуска набора тестов. Он отменит регистрацию argument командной строки в общем состоянии SDL.

  **Форма вызова [`SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3629):**

  ```lm2
  code.test\sdl\SDLTest_DestroyTestSuiteRunner(input_runner)
  ```

  **Реализация C:** [SDL_test_harness.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-856)

  Источник: [SDL_test_harness.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=ru#line-128) · [LMX adapter: code.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3624) · [SDL_test_harness.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=ru#line-134) · [LMX adapter: code.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3624)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87eaf041a0d1cdba).

  <a id="reading-method-capi_87eaf041a0d1cdba"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3620)

  Выполните набор тестов, используя настроенное начальное число запуска, ключ выполнения, фильтр и т. д.

  **Результат:** результат тестового запуска: 0, если все тесты пройдены, 1, если какие-либо тесты не пройдены.

  Результат тестового запуска; 0, если все тесты пройдены, 1, если какие-либо тесты не пройдены.

  **Форма вызова [`SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3620):**

  ```lm2
  code.test\sdl\SDLTest_ExecuteTestSuiteRunner(input_runner)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните набор тестов, используя заданное начальное число запуска и ключ выполнения.

  string фильтра сопоставляется с именем набора (полное сравнение) для выбора одного набора или, если ни один набор не соответствует, она сопоставляется с именами тестов (полное сравнение) для выбора одного теста.

  </details>

  **Реализация C:** [SDL_test_harness.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-357)

  Источник: [SDL_test_harness.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-347) · [SDL_test_harness.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=ru#line-136) · [LMX adapter: code.lm2:3612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_235cfe5d075ccde0).

  <a id="reading-method-capi_235cfe5d075ccde0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L3351)

  Генерирует исходную string случайного запуска для жгута. Сгенерированное начальное число будет содержать буквенно-цифровые символы (0-9A-Z).

  **Результат:** Исходная string с нулевым завершением, равная входному buffer в случае успеха, NULL в случае неудачи.

  **Форма вызова [`SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L3351):**

  ```lm2
  code.test\sdl\SDLTest_GenerateRunSeed(input_buffer input_length)
  ```

  **Реализация C:** [SDL_test_harness.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=ru#line-68)

  Источник: [SDL_test_harness.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=ru#line-101) · [LMX adapter: code.lm2:3340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3340) · [SDL_test_harness.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=ru#line-110) · [LMX adapter: code.lm2:3340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3340)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d531324085bc83c).

  <a id="reading-method-capi_1d531324085bc83c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Log`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87075ec1a955b8e4)

  Печатает данное сообщение с отметкой времени в категории TEST и приоритетом INFO.

  **Форма вызова `SDLTest_Log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_log.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=ru#line-109)

  Источник: [SDL_test_log.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=ru#line-53) · [Описание LMX: platform_extra_sdl3.lmx:4567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4567) · [SDL_test_log.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=ru#line-58) · [Описание LMX: platform_extra_sdl3.lmx:4567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87075ec1a955b8e4).

  <a id="reading-method-capi_87075ec1a955b8e4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3518)

  Распечатайте журнал всех невыполненных ассигнований

  **Форма вызова [`SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3518):**

  ```lm2
  code.test\sdl\SDLTest_LogAllocations()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: это можно вызвать после SDL_Quit()

  </details>

  **Реализация C:** [SDL_test_memory.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=ru#line-359)

  Источник: [SDL_test_memory.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=ru#line-53) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507) · [SDL_test_memory.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=ru#line-58) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2db9bcc188efc32).

  <a id="reading-method-capi_c2db9bcc188efc32"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b0fb5171c651842)

  Печатает данное сообщение с отметкой времени в категории TEST и приоритетом ERROR.

  **Форма вызова `SDLTest_LogError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_log.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=ru#line-121)

  Источник: [SDL_test_log.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=ru#line-70) · [Описание LMX: platform_extra_sdl3.lmx:4570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4570) · [SDL_test_log.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=ru#line-75) · [Описание LMX: platform_extra_sdl3.lmx:4570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b0fb5171c651842).

  <a id="reading-method-capi_3b0fb5171c651842"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L3064)

  Печатает заданный префикс и buffer. Непечатаемые символы в необработанных данных заменяются печатными альтернативами.

  **Форма вызова [`SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L3064):**

  ```lm2
  code.test\sdl\SDLTest_LogEscapedString(input_prefix input_buffer input_size)
  ```

  **Реализация C:** [SDL_test_log.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=ru#line-139)

  Источник: [SDL_test_log.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=ru#line-60) · [LMX adapter: code.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3054) · [SDL_test_log.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=ru#line-68) · [LMX adapter: code.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_972012bd5d51e978).

  <a id="reading-method-capi_972012bd5d51e978"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0125dc42f7663f47)

  Печатает данное сообщение с отметкой времени в категории TEST и заданным приоритетом.

  **Форма вызова `SDLTest_LogMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [SDL_test_log.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=ru#line-97)

  Источник: [SDL_test_log.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=ru#line-45) · [Описание LMX: platform_extra_sdl3.lmx:4572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4572) · [SDL_test_log.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=ru#line-51) · [Описание LMX: platform_extra_sdl3.lmx:4572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-4572)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0125dc42f7663f47).

  <a id="reading-method-capi_0125dc42f7663f47"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3600)

  полное вычисление дайджеста

  **Форма вызова [`SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3600):**

  ```lm2
  code.test\sdl\SDLTest_Md5Final(input_mdContext)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Процедура MD5Final завершает вычисление дайджеста сообщения и завершается желаемым дайджестом сообщения в mdContext->digest[0...15].

  </details>

  **Реализация C:** [SDL_test_md5.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-186)

  Источник: [SDL_test_md5.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-181) · [SDL_test_md5.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=ru#line-105) · [LMX adapter: code.lm2:3593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd210fd4eb079d50).

  <a id="reading-method-capi_bd210fd4eb079d50"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3607)

  инициализировать context

  **Форма вызова [`SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3607):**

  ```lm2
  code.test\sdl\SDLTest_Md5Init(input_mdContext)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Процедура MD5Init инициализирует context дайджеста сообщения mdContext. Все field установлены на ноль.

  </details>

  **Реализация C:** [SDL_test_md5.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-111)

  Источник: [SDL_test_md5.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-106) · [SDL_test_md5.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=ru#line-80) · [LMX adapter: code.lm2:3593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7a46637a19e82b9).

  <a id="reading-method-capi_b7a46637a19e82b9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L3235)

  обновить дайджест из данных переменной длины

  **Форма вызова [`SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L3235):**

  ```lm2
  code.test\sdl\SDLTest_Md5Update(input_mdContext input_inBuf input_inLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Процедура MD5Update обновляет context дайджеста сообщения, чтобы учесть присутствие каждого из символов inBuf[0..inLen-1]
   в сообщении, дайджест которого вычисляется.

  </details>

  **Реализация C:** [SDL_test_md5.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-134)

  Источник: [SDL_test_md5.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=ru#line-128) · [SDL_test_md5.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=ru#line-91) · [LMX adapter: code.lm2:3224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4414471d7655621c).

  <a id="reading-method-capi_4414471d7655621c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3655)

  Распечатайте подробную информацию о событии.

  **Форма вызова [`SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3655):**

  ```lm2
  code.test\sdl\SDLTest_PrintEvent(input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При необходимости это автоматически вызывается функцией SDLTest_CommonEvent().

  </details>

  **Реализация C:** [SDL_test_common.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=ru#line-1656)

  Источник: [SDL_test_common.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-240) · [LMX adapter: code.lm2:3650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3650) · [SDL_test_common.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=ru#line-247) · [LMX adapter: code.lm2:3650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7410e463c123a179).

  <a id="reading-method-capi_7410e463c123a179"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3530)

  Заполните распределения случайными данными

  **Форма вызова [`SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3530):**

  ```lm2
  code.test\sdl\SDLTest_RandFillAllocations()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: это неявно вызывает SDLTest_TrackAllocations().

  </details>

  **Реализация C:** [SDL_test_memory.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=ru#line-352)

  Источник: [SDL_test_memory.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=ru#line-46) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507) · [SDL_test_memory.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=ru#line-51) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce71b6d798558c19).

  <a id="reading-method-capi_ce71b6d798558c19"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3542)

  Начните отслеживать распределение memory SDL

  **Форма вызова [`SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3542):**

  ```lm2
  code.test\sdl\SDLTest_TrackAllocations()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эту function следует вызывать перед любыми другими function SDL для полного отслеживания.

  </details>

  **Реализация C:** [SDL_test_memory.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=ru#line-289)

  Источник: [SDL_test_memory.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=ru#line-39) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507) · [SDL_test_memory.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=ru#line-44) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a37389a2b736f927).

  <a id="reading-method-capi_a37389a2b736f927"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Тестовые данные и случайные входы

Генераторы подготавливают значения для проверок и исследуют разные входные случаи.

| Аргументы | Назначение и применение |
| --- | --- |
| `execKey` | Начальное состояние генератора, позволяющее воспроизвести тестовые входы. |
| `size`, `maxLength` | Точная или предельная длина создаваемой ASCII-строки. |
| `min`, `max`, `boundary1`, `boundary2`, `validDomain` | Границы числового диапазона. `validDomain` выбирает граничные значения внутри интервала либо рядом с ним снаружи. |

- [`code.test\SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2873)

  Инициализирует фаззер для теста

  **Форма вызова [`SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2873):**

  ```lm2
  code.test\sdl\SDLTest_FuzzerInit(input_execKey)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Разметка документации doxygen для function находится в заголовочном файле.

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-46)

  Источник: [SDL_test_fuzzer.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-42) · [SDL_test_fuzzer.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-54) · [LMX adapter: code.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2868)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7eb5d3177373864c).

  <a id="reading-method-capi_7eb5d3177373864c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3493)

  Получите количество вызовов фаззера с момента последнего ...FuzzerInit.

  **Результат:** количество вызовов.

  **Форма вызова [`SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3493):**

  ```lm2
  code.test\sdl\SDLTest_GetFuzzerInvocationCount()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-52)

  Источник: [SDL_test_fuzzer.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-358) · [LMX adapter: code.lm2:3479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3479) · [SDL_test_fuzzer.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-363) · [LMX adapter: code.lm2:3479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19643ae878f58e1d).

  <a id="reading-method-capi_19643ae878f58e1d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3504)

  Генерирует случайную string с нулевым завершением. Минимальная длина string — символ 1, максимальная длина string — символы 255, и она может содержать символы ASCII от 32 до 126.

  **Результат:** вновь выделенная случайная string; или NULL, если длина недопустима или string невозможно выделить.

  **Форма вызова [`SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3504):**

  ```lm2
  code.test\sdl\SDLTest_RandomAsciiString()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Возвращенную string необходимо освободить.

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-449)

  Источник: [SDL_test_fuzzer.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-321) · [LMX adapter: code.lm2:3496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3496) · [SDL_test_fuzzer.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-330) · [LMX adapter: code.lm2:3496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7d2a7726f9edcfb).

  <a id="reading-method-capi_b7d2a7726f9edcfb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L2913)

  Генерирует случайную string с нулевым завершением. Длина string определяется parameter size. string может содержать символы ASCII от 32 до 126.

  **Результат:** вновь выделенная случайная string; или NULL, если размер недействителен или string невозможно выделить.

  **Форма вызова [`SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L2913):**

  ```lm2
  code.test\sdl\SDLTest_RandomAsciiStringOfSize(input_size)
  ```

  <a id="worked-capi_95221ea3ce7337ef"></a>
  **Пример на LMX · `SDLTest_RandomAsciiStringOfSize`**

  Сохраним адрес, возвращённый `SDLTest_RandomAsciiStringOfSize`, и проверим его перед обращением к данным.

  ```lm2
  address :@char code.test\sdl\SDLTest_RandomAsciiStringOfSize(size)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Возвращенную string необходимо освободить.

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-470)

  Источник: [SDL_test_fuzzer.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-345) · [LMX adapter: code.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2905) · [SDL_test_fuzzer.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-356) · [LMX adapter: code.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2905)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95221ea3ce7337ef).

  <a id="reading-method-capi_95221ea3ce7337ef"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L2901)

  Генерирует случайную string с нулевым завершением. Максимальная длина string определяется parameter maxLength. string может содержать символы ASCII от 32 до 126.

  **Результат:** вновь выделенная случайная string; или NULL, если maxLength недействителен или string невозможно выделить.

  **Форма вызова [`SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L2901):**

  ```lm2
  code.test\sdl\SDLTest_RandomAsciiStringWithMaximumLength(input_maxLength)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Возвращенную string необходимо освободить.

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-454)

  Источник: [SDL_test_fuzzer.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-332) · [LMX adapter: code.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2893) · [SDL_test_fuzzer.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-343) · [LMX adapter: code.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2893)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c24a04c3f96b517).

  <a id="reading-method-capi_7c24a04c3f96b517"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3455)

  **Результат:** случайный double.

  **Форма вызова [`SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3455):**

  ```lm2
  code.test\sdl\SDLTest_RandomDouble()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-434)

  Источник: [SDL_test_fuzzer.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-134) · [LMX adapter: code.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3449) · [SDL_test_fuzzer.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-138) · [LMX adapter: code.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d58ec776a8b0d227).

  <a id="reading-method-capi_d58ec776a8b0d227"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3470)

  **Результат:** случайный float.

  **Форма вызова [`SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3470):**

  ```lm2
  code.test\sdl\SDLTest_RandomFloat()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-414)

  Источник: [SDL_test_fuzzer.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-128) · [LMX adapter: code.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3464) · [SDL_test_fuzzer.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-132) · [LMX adapter: code.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3464)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ccc9bdd03e0af11).

  <a id="reading-method-capi_5ccc9bdd03e0af11"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2863)

  Возвращает integer в диапазоне [мин, максимум] (включительно). Минимальные и максимальные значения могут быть отрицательными. Если Max меньше min, значения меняются местами. Минимальное и максимальное значения — одно и то же, это значение будет возвращено.

  **Результат:** сгенерированное случайное integer в диапазоне

  **Форма вызова [`SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2863):**

  ```lm2
  code.test\sdl\SDLTest_RandomIntegerInRange(input_min input_max)
  ```

  **Реализация C:** [SDL_test_fuzzer.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-131)

  Источник: [SDL_test_fuzzer.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-308) · [LMX adapter: code.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2854) · [SDL_test_fuzzer.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-319) · [LMX adapter: code.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2854)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e01639aad3e018a8).

  <a id="reading-method-capi_e01639aad3e018a8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3376)

  Возвращает случайный Sint16

  **Результат:** сгенерированное integer со знаком

  **Форма вызова [`SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3376):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint16()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-78)

  Источник: [SDL_test_fuzzer.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-83) · [LMX adapter: code.lm2:3369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3369) · [SDL_test_fuzzer.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-88) · [LMX adapter: code.lm2:3369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_991ede5a172d6200).

  <a id="reading-method-capi_991ede5a172d6200"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2930)

  Возвращает случайное граничное значение для Sint16 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или SINT16_MIN с набором ошибок

  **Форма вызова [`SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2930):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint16BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примеры использования:
  RandomSint16BoundaryValue(-10, 20, true) возвращает -11, -10, 19 или 20 RandomSint16BoundaryValue(-100, -10, false) возвращает -101 или -9 RandomSint16BoundaryValue(SINT16_MIN, 99, false) возвращает 100 RandomSint16BoundaryValue(SINT16_MIN, SINT16_MAX, false) возвращает SINT16_MIN (== значение ошибки) с установленной ошибкой

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-374)

  Источник: [SDL_test_fuzzer.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-245) · [LMX adapter: code.lm2:2918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2918) · [SDL_test_fuzzer.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-264) · [LMX adapter: code.lm2:2918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2918)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3f94c7abdc0e565).

  <a id="reading-method-capi_c3f94c7abdc0e565"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3386)

  Возвращает случайное integer

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3386):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint32()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-92)

  Источник: [SDL_test_fuzzer.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-90) · [LMX adapter: code.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3379) · [SDL_test_fuzzer.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-95) · [LMX adapter: code.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82260a6eff307f9b).

  <a id="reading-method-capi_82260a6eff307f9b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2947)

  Возвращает случайное граничное значение для Sint32 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или SINT32_MIN с набором ошибок

  **Форма вызова [`SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2947):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint32BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примеры использования:
  RandomSint32BoundaryValue(-10, 20, true) возвращает -11, -10, 19 или 20 RandomSint32BoundaryValue(-100, -10, false) возвращает -101 или -9 RandomSint32BoundaryValue(SINT32_MIN, 99, false) возвращает 100 RandomSint32BoundaryValue(SINT32_MIN, SINT32_MAX, false) возвращает SINT32_MIN (== значение ошибки)

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-384)

  Источник: [SDL_test_fuzzer.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-266) · [LMX adapter: code.lm2:2935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2935) · [SDL_test_fuzzer.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-285) · [LMX adapter: code.lm2:2935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2935)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22c6750471a01a2a).

  <a id="reading-method-capi_22c6750471a01a2a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3396)

  Возвращает случайный Sint64.

  **Результат:** сгенерированное integer со знаком

  **Форма вызова [`SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3396):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint64()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-115)

  Источник: [SDL_test_fuzzer.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-111) · [LMX adapter: code.lm2:3389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3389) · [SDL_test_fuzzer.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-116) · [LMX adapter: code.lm2:3389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03b36cf3170d0916).

  <a id="reading-method-capi_03b36cf3170d0916"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2964)

  Возвращает случайное граничное значение для Sint64 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или SINT64_MIN с набором ошибок

  **Форма вызова [`SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2964):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint64BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примеры использования:
  RandomSint64BoundaryValue(-10, 20, true) возвращает -11, -10, 19 или 20 RandomSint64BoundaryValue(-100, -10, false) возвращает -101 или -9 RandomSint64BoundaryValue(SINT64_MIN, 99, false) возвращает 100 RandomSint64BoundaryValue(SINT64_MIN, SINT64_MAX, false) возвращает SINT64_MIN (== значение ошибки) и набор ошибок

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-399)

  Источник: [SDL_test_fuzzer.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-287) · [LMX adapter: code.lm2:2952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2952) · [SDL_test_fuzzer.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-306) · [LMX adapter: code.lm2:2952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b63dffe26f94270).

  <a id="reading-method-capi_7b63dffe26f94270"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3406)

  Возвращает случайный Sint8

  **Результат:** сгенерированное integer со знаком

  **Форма вызова [`SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3406):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint8()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-64)

  Источник: [SDL_test_fuzzer.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-69) · [LMX adapter: code.lm2:3399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3399) · [SDL_test_fuzzer.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-74) · [LMX adapter: code.lm2:3399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c10a893abba7a8b).

  <a id="reading-method-capi_2c10a893abba7a8b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2981)

  Возвращает случайное граничное значение для Sint8 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или SINT8_MIN с набором ошибок

  **Форма вызова [`SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2981):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint8BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примеры использования:
  RandomSint8BoundaryValue(-10, 20, true) возвращает -11, -10, 19 или 20 RandomSint8BoundaryValue(-100, -10, false) возвращает -101 или -9 RandomSint8BoundaryValue(SINT8_MIN, 99, false) возвращает 100 RandomSint8BoundaryValue(SINT8_MIN, SINT8_MAX, false) возвращает SINT8_MIN (== значение ошибки) с установленной ошибкой

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-364)

  Источник: [SDL_test_fuzzer.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-224) · [LMX adapter: code.lm2:2969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2969) · [SDL_test_fuzzer.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-243) · [LMX adapter: code.lm2:2969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2969)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff07f46909ec47c8).

  <a id="reading-method-capi_ff07f46909ec47c8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3416)

  Возвращает случайный Uint16

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3416):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint16()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-71)

  Источник: [SDL_test_fuzzer.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-76) · [LMX adapter: code.lm2:3409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3409) · [SDL_test_fuzzer.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-81) · [LMX adapter: code.lm2:3409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af4c621b2151c65b).

  <a id="reading-method-capi_af4c621b2151c65b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2998)

  Возвращает случайное граничное значение для Uint16 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или 0 с набором ошибок

  **Форма вызова [`SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2998):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint16BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примеры использования:
  RandomUint16BoundaryValue(10, 20, true) возвращает 10, 11, 19 or 20 RandomUint16BoundaryValue(1, 20, false) возвращает 0 или 21 RandomUint16BoundaryValue(0, 99, false) возвращает 100 RandomUint16BoundaryValue(0, 0xFFFF, false) возвращает 0 (набор ошибок)

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-247)

  Источник: [SDL_test_fuzzer.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-161) · [LMX adapter: code.lm2:2986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2986) · [SDL_test_fuzzer.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-180) · [LMX adapter: code.lm2:2986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b10f5e269c7614f9).

  <a id="reading-method-capi_b10f5e269c7614f9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3426)

  Возвращает случайное положительное integer

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3426):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint32()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-85)

  Источник: [SDL_test_fuzzer.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-97) · [LMX adapter: code.lm2:3419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3419) · [SDL_test_fuzzer.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-102) · [LMX adapter: code.lm2:3419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86b08295347e6758).

  <a id="reading-method-capi_86b08295347e6758"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3015)

  Возвращает случайное граничное значение для Uint32 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или 0 с набором ошибок

  **Форма вызова [`SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3015):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint32BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примеры использования:
  RandomUint32BoundaryValue(10, 20, true) возвращает 10, 11, 19 or 20 RandomUint32BoundaryValue(1, 20, false) возвращает 0 или 21 RandomUint32BoundaryValue(0, 99, false) возвращает 100 RandomUint32BoundaryValue(0, 0xFFFFFFFF, false) возвращает 0 (с установленной ошибкой)

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-256)

  Источник: [SDL_test_fuzzer.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-182) · [LMX adapter: code.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3003) · [SDL_test_fuzzer.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-201) · [LMX adapter: code.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3003)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f55a76a879b4d4f4).

  <a id="reading-method-capi_f55a76a879b4d4f4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3436)

  Возвращает случайный Uint64.

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3436):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint64()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-99)

  Источник: [SDL_test_fuzzer.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-104) · [LMX adapter: code.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3429) · [SDL_test_fuzzer.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-109) · [LMX adapter: code.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3429)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1521680e07816c9d).

  <a id="reading-method-capi_1521680e07816c9d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3032)

  Возвращает случайное граничное значение для Uint64 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или 0 с набором ошибок

  **Форма вызова [`SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3032):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint64BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примеры использования:
  RandomUint64BoundaryValue(10, 20, true) возвращает 10, 11, 19 or 20 RandomUint64BoundaryValue(1, 20, false) возвращает 0 или 21 RandomUint64BoundaryValue(0, 99, false) возвращает 100 RandomUint64BoundaryValue(0, 0xFFFFFFFFFFFFFFFF, false) возвращает 0 (с установленной ошибкой)

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-269)

  Источник: [SDL_test_fuzzer.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-203) · [LMX adapter: code.lm2:3020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3020) · [SDL_test_fuzzer.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-222) · [LMX adapter: code.lm2:3020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3020)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f00ff95009c82561).

  <a id="reading-method-capi_f00ff95009c82561"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3446)

  Возвращает случайный Uint8

  **Результат:** сгенерированное integer

  **Форма вызова [`SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3446):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint8()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-57)

  Источник: [SDL_test_fuzzer.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-62) · [LMX adapter: code.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3439) · [SDL_test_fuzzer.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-67) · [LMX adapter: code.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3439)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23a1e0bdd04f3111).

  <a id="reading-method-capi_23a1e0bdd04f3111"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3049)

  Возвращает случайное граничное значение для Uint8 в заданных границах. Границы являются инклюзивными, см. примеры использования ниже. Если validDomain имеет значение true, function вернет только действительные границы, в противном случае возможны и недопустимые границы. Если boundary1 > boundary2, значения меняются местами.

  **Результат:** случайное граничное значение для данного диапазона и домена или 0 с набором ошибок

  **Форма вызова [`SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3049):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint8BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примеры использования:
  RandomUint8BoundaryValue(10, 20, true) возвращает 10, 11, 19 or 20 RandomUint8BoundaryValue(1, 20, false) возвращает 0 или 21 RandomUint8BoundaryValue(0, 99, false) возвращает 100 RandomUint8BoundaryValue(0, 255, false) возвращает 0 (набор ошибок)

  </details>

  **Реализация C:** [SDL_test_fuzzer.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-238)

  Источник: [SDL_test_fuzzer.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-140) · [LMX adapter: code.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3037) · [SDL_test_fuzzer.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-159) · [LMX adapter: code.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3037)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24ddb31b7e992bc5).

  <a id="reading-method-capi_24ddb31b7e992bc5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3461)

  **Результат:** случайный double в диапазоне [0.0 - 1.0]

  **Форма вызова [`SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3461):**

  ```lm2
  code.test\sdl\SDLTest_RandomUnitDouble()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-429)

  Источник: [SDL_test_fuzzer.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-123) · [LMX adapter: code.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3449) · [SDL_test_fuzzer.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-126) · [LMX adapter: code.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34208470aff74081).

  <a id="reading-method-capi_34208470aff74081"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`code.test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3476)

  **Результат:** случайный float в диапазоне [0.0 - 1.0]

  **Форма вызова [`SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3476):**

  ```lm2
  code.test\sdl\SDLTest_RandomUnitFloat()
  ```

  **Реализация C:** [SDL_test_fuzzer.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=ru#line-409)

  Источник: [SDL_test_fuzzer.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-118) · [LMX adapter: code.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3464) · [SDL_test_fuzzer.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=ru#line-121) · [LMX adapter: code.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-3464)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cddbab3691860360).

  <a id="reading-method-capi_cddbab3691860360"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
