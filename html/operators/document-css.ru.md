# Стили CSS

Стили CSS — библиотека LibCSS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\css`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibCSS | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L24419) | Разбор CSS и подбор стилей с представлением поддерживаемых числовых значений в формате с фиксированной точкой. |

## Содержание

- [Таблицы стилей](#purpose-stylesheet)
- [Выбор и каскад стилей](#purpose-selection)
- [Свойства и значения](#purpose-properties)
- [Контексты и ресурсы](#purpose-resources)

<a id="purpose-stylesheet"></a>
## Таблицы стилей

Таблицу стилей создают, подают в неё текст и сообщают о конце данных. Контекст выбора хранит порядок таблиц; этот порядок участвует в каскаде.

| Аргументы | Назначение и использование |
| --- | --- |
| `sheet`, `ctx`, `parent`, `stylesheet`, `child` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `url`, `media`, `origin`, `index`, `disabled`, `data`, `len`, `params` | CSS-текст с длиной, базовый URL и параметры таблицы. Origin/media/index задают происхождение, условия и место таблицы в каскаде; disabled отключает её участие. |

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L25585)

  Добавить таблицу стилей в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L25585):**

  ```lm2
  document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
  ```

  **Реализация C:** [select.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-309)

  Источник: [select.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-300) · [select.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:25572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25572)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_dc9481c01608de7d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:205 (libcss: css_select_ctx_append_sheet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:25572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25572)

- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L25637)

  Подсчитайте количество листов верхнего уровня в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L25637):**

  ```lm2
  document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
  ```

  **Реализация C:** [select.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-428)

  Источник: [select.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-421) · [select.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:25628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25628)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e44b4587256a2cb8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:214 (libcss: css_select_ctx_count_sheets)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:25628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25628)

- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L25653)

  Получить лист из context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L25653):**

  ```lm2
  document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
  ```

  **Реализация C:** [select.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-446)

  Источник: [select.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-438) · [select.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:25642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25642)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_68e8cb54a596970c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:215 (libcss: css_select_ctx_get_sheet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:25642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25642)

- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L25605)

  Вставка таблицы стилей в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L25605):**

  ```lm2
  document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
  ```

  **Реализация C:** [select.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-330)

  Источник: [select.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-320) · [select.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:25590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25590)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_af5f0b8f85d20410).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:208 (libcss: css_select_ctx_insert_sheet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-208) · [Адаптер LMX: document.lm2:25590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25590)

- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L25567)

  Удаление листа из context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L25567):**

  ```lm2
  document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
  ```

  **Реализация C:** [select.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-394)

  Источник: [select.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-387) · [select.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:25558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25558)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_273e3251e86975fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:211 (libcss: css_select_ctx_remove_sheet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:25558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25558)

- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L25718)

  Добавить исходные данные в таблицу стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L25718):**

  ```lm2
  document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
  ```

  **Реализация C:** [stylesheet.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-314)

  Источник: [stylesheet.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-306) · [stylesheet.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:25707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25707)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c524fac499dafeeb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:142 (libcss: css_stylesheet_append_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:25707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25707)

  <a id="scenario-more_data_css_stylesheet"></a>
  **Загрузить таблицу стилей и включить её в каскад**

  Разберём правило CSS для цвета и размера заголовка. Контекст выбора хранит таблицы, участвующие в каскаде — порядке применения правил к элементам.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libcss.lm2"

  CssStylesheet:
      return: int
      run:
          []char: text := "h1 { color: red; font-size: 20px; }\0"
          CssNative\Parameters: options
          Standard\memset(@options, 0, sizeof(options))
          @document\css\libcss\css_stylesheet: sheet
          @document\css\libcss\css_select_ctx: context
          size_t: before
          size_t: after
          uint32_t: count
          options\params_version := CssNative\CSS_STYLESHEET_PARAMS_VERSION_1()
          options\level := CssNative\CSS_LEVEL_21()
          options\charset := "UTF-8"
          options\url := "fixture.css"
          options\resolve := CssNative\resolveUrlCallback()
          Standard\assert(document\css\css_stylesheet_create(@options, @sheet) = CssNative\CSS_OK())
          Standard\assert(document\css\css_stylesheet_size(sheet, @before) = CssNative\CSS_OK())
          document\css\libcss\css_error: status := document\css\css_stylesheet_append_data(sheet, (cast: (const: @uint8_t) @text[0]), Standard\strlen(@text[0]))
          Standard\assert(status = CssNative\CSS_OK() || status = CssNative\CSS_NEEDDATA())
          Standard\assert(document\css\css_stylesheet_data_done(sheet) = CssNative\CSS_OK())
          Standard\assert(document\css\css_stylesheet_size(sheet, @after) = CssNative\CSS_OK() && after > before)
          Standard\assert(document\css\css_select_ctx_create(@context) = CssNative\CSS_OK())
          Standard\assert(document\css\css_select_ctx_append_sheet(context, sheet, CssNative\CSS_ORIGIN_AUTHOR(), 0) = CssNative\CSS_OK())
          Standard\assert(document\css\css_select_ctx_count_sheets(context, @count) = CssNative\CSS_OK() && count = 1)
          Standard\assert(document\css\css_select_ctx_remove_sheet(context, sheet) = CssNative\CSS_OK())
          Standard\assert(document\css\css_select_ctx_count_sheets(context, @count) = CssNative\CSS_OK() && count = 0)
          Standard\assert(document\css\css_select_ctx_destroy(context) = CssNative\CSS_OK())
          Standard\assert(document\css\css_stylesheet_destroy(sheet) = CssNative\CSS_OK())
          Standard\puts("CSS rule parsed; cascade sheet count: 1 -> 0")
          return: 0
  ```

  После разбора таблица занимает больше памяти; добавление и удаление меняют число таблиц в контексте с нуля на один и обратно. Контекст освобождаем до самой таблицы.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_css_stylesheet.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_css_stylesheet.lm3&lang=ru&ref=main#line-1)

- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L25503)

  Создать таблицу стилей

  **Результат:** CSS_OK при успехе, CSS_BADPARM при неверных parameter, CSS_NOMEM при нехватке memory

  **Форма вызова [`css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L25503):**

  ```lm2
  document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
  ```

  **Реализация C:** [stylesheet.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-128)

  Источник: [stylesheet.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-119) · [stylesheet.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:25494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25494)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8d68065ab8641ff8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:138 (libcss: css_stylesheet_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:25494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25494)

- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L26174)

  Пометить, что были просмотрены последние данные таблицы стилей

  **Результат:** CSS_OK в случае успеха, CSS_IMPORTS_PENDING, если ожидается импорт, в противном случае соответствующая ошибка

  **Форма вызова [`css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L26174):**

  ```lm2
  document\css\libcss\css_stylesheet_data_done(input_sheet)
  ```

  **Реализация C:** [stylesheet.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-334)

  Источник: [stylesheet.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-326) · [stylesheet.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:26167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26167)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2b5b28013e80c753).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:144 (libcss: css_stylesheet_data_done)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:26167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26167)

- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L26181)

  Уничтожить таблицу стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L26181):**

  ```lm2
  document\css\libcss\css_stylesheet_destroy(input_sheet)
  ```

  **Реализация C:** [stylesheet.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-255)

  Источник: [stylesheet.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-249) · [stylesheet.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:26167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26167)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ea5c46202801267a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:140 (libcss: css_stylesheet_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:26167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26167)

- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L25773)

  Получить отключенный статус таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L25773):**

  ```lm2
  document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
  ```

  **Реализация C:** [stylesheet.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-557)

  Источник: [stylesheet.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-550) · [stylesheet.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:25764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25764)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5dd3193ae10b4656).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:158 (libcss: css_stylesheet_get_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:25764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25764)

- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L25746)

  Получить уровень языка таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L25746):**

  ```lm2
  document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
  ```

  **Реализация C:** [stylesheet.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-470)

  Источник: [stylesheet.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-463) · [stylesheet.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:25737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25737)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_9715894bede9ee21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:151 (libcss: css_stylesheet_get_language_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:25737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25737)

- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L25689)

  Получить заголовок, связанный с таблицей стилей

  **Результат:** CSS_Ok в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L25689):**

  ```lm2
  document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
  ```

  **Реализация C:** [stylesheet.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-505)

  Источник: [stylesheet.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-498) · [stylesheet.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:25680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25680)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_48c7077751189a02).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:154 (libcss: css_stylesheet_get_title)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:25680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25680)

- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L25702)

  Получите URL, связанный с таблицей стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L25702):**

  ```lm2
  document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
  ```

  **Реализация C:** [stylesheet.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-488)

  Источник: [stylesheet.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-481) · [stylesheet.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:25693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25693)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_dcd5aaa34bbe30e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:153 (libcss: css_stylesheet_get_url)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:25693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25693)

- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L25807)

  Получить следующий ожидающий импорт для родительской таблицы стилей.

  **Результат:** CSS_OK в случае успеха, CSS_INVALID, если не осталось ожидающих импорта

  Клиент должен разрешить абсолютный URL импортированной таблицы стилей, используя родительский URL в качестве основы. Затем он должен получить импортированную таблицу стилей и полностью проанализировать ее, включая выборку любых таблиц стилей, которые он может импортировать. Полученный лист затем необходимо зарегистрировать у родителя с помощью css_stylesheet_register_import().

  Затем клиент должен снова вызвать эту function, чтобы определить, есть ли дальнейшие импорты для родительской таблицы стилей, и, если да, обработать их, как описано выше.

  Если клиент не может получить импортированную таблицу стилей, он должен зарегистрировать на ее месте пустую таблицу стилей с родительским элементом.

  **Форма вызова [`css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L25807):**

  ```lm2
  document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
  ```

  **Реализация C:** [stylesheet.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-400)

  Источник: [stylesheet.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-378) · [stylesheet.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:25791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25791)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bfa6e43f326a21d8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:146 (libcss: css_stylesheet_next_pending_import)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:25791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25791)

- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L25760)

  Определите, разрешен ли необычный синтаксический анализ в таблице стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L25760):**

  ```lm2
  document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
  ```

  **Реализация C:** [stylesheet.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-522)

  Источник: [stylesheet.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-515) · [stylesheet.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:25751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25751)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e9f2366b60474298).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:155 (libcss: css_stylesheet_quirks_allowed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:25751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25751)

- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L26163)

  Зарегистрируйте импортированную таблицу стилей с ее родителем

  **Результат:** CSS_OK в случае успеха, CSS_INVALID, если нет незавершенных импортов, в противном случае соответствующая ошибка.

  Право собственности на импортированную таблицу стилей сохраняется за клиентом.

  **Форма вызова [`css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L26163):**

  ```lm2
  document\css\libcss\css_stylesheet_register_import(input_parent input_child)
  ```

  **Реализация C:** [stylesheet.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-437)

  Источник: [stylesheet.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-426) · [stylesheet.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:26153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26153)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2b5c74fa3e4286fb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:148 (libcss: css_stylesheet_register_import)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:26153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26153)

- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L25732)

  Установить отключенное состояние таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L25732):**

  ```lm2
  document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
  ```

  **Реализация C:** [stylesheet.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-574)

  Источник: [stylesheet.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-567) · [stylesheet.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:25723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25723)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_9c46cefc8d04c715).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:159 (libcss: css_stylesheet_set_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:25723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25723)

- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L25821)

  Определить резидентный размер таблицы стилей в memory

  **Результат:** CSS_OK об успехе.

  **Форма вызова [`css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L25821):**

  ```lm2
  document\css\libcss\css_stylesheet_size(input_sheet input_size)
  ```

  <a id="worked-capi_722bc72dad943bde"></a>
  **Пример на LMX · `css_stylesheet_size`**

  Вызовем `css_stylesheet_size` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\css\libcss\css_error: observed := document\css\libcss\css_stylesheet_size(sheet size)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Возвращаемый размер не будет включать размер встроенных string или импортированных таблиц стилей.

  </details>

  **Реализация C:** [stylesheet.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-596)

  Источник: [stylesheet.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-586) · [stylesheet.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:25812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25812)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_722bc72dad943bde).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:161 (libcss: css_stylesheet_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:25812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25812)

- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L25786)

  Определите, использовался ли необычный синтаксический анализ в таблице стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L25786):**

  ```lm2
  document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
  ```

  **Реализация C:** [stylesheet.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-540)

  Источник: [stylesheet.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-533) · [stylesheet.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:25777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25777)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8643f22bc690e4db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: stylesheet.h:156 (libcss: css_stylesheet_used_quirks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:25777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25777)

<a id="purpose-selection"></a>
## Выбор и каскад стилей

После выбора стиля computed-методы читают вычисленные свойства: размеры, размещение, цвета и текст. Результаты наследования и композиции стилей обрабатываются отдельно от разбора CSS.

### Размещение и размеры

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `root` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx`, `available_px`, `px_out` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L25831)

  **Форма вызова [`css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L25831):**

  ```lm2
  document\css\libcss\css_computed_align_content(input_style)
  ```

  **Реализация C:** [computed.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1200)

  Источник: [computed.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c9b9ba8bac8023fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:496 (libcss: css_computed_align_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L25836)

  **Форма вызова [`css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L25836):**

  ```lm2
  document\css\libcss\css_computed_align_items(input_style)
  ```

  **Реализация C:** [computed.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1205)

  Источник: [computed.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a8fde3542ff7b2c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:499 (libcss: css_computed_align_items)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L25841)

  **Форма вызова [`css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L25841):**

  ```lm2
  document\css\libcss\css_computed_align_self(input_style)
  ```

  **Реализация C:** [computed.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1210)

  Источник: [computed.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c6be7d348fd6cbec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:502 (libcss: css_computed_align_self)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L25276)

  **Форма вызова [`css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L25276):**

  ```lm2
  document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  **Реализация C:** [computed.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-965)

  Источник: [computed.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:25261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25261)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0c042d9d479727f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:380 (libcss: css_computed_background_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:25261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25261)

- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L24883)

  **Форма вызова [`css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L24883):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_color(input_style input_color)
  ```

  **Реализация C:** [computed.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-659)

  Источник: [computed.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b268fa4c85a36298).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:219 (libcss: css_computed_border_bottom_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L25856)

  **Форма вызова [`css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L25856):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_style(input_style)
  ```

  **Реализация C:** [computed.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1123)

  Источник: [computed.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ff7c95481ed2e994).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:449 (libcss: css_computed_border_bottom_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-449) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L24997)

  **Форма вызова [`css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L24997):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-436)

  Источник: [computed.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3d86e28379dbba51).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:171 (libcss: css_computed_border_bottom_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L25861)

  **Форма вызова [`css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L25861):**

  ```lm2
  document\css\libcss\css_computed_border_collapse(input_style)
  ```

  **Реализация C:** [computed.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-729)

  Источник: [computed.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f1ab169b2c491612).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:265 (libcss: css_computed_border_collapse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L24889)

  **Форма вызова [`css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L24889):**

  ```lm2
  document\css\libcss\css_computed_border_left_color(input_style input_color)
  ```

  **Реализация C:** [computed.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-665)

  Источник: [computed.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bd9814eeea6c655a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:223 (libcss: css_computed_border_left_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L25866)

  **Форма вызова [`css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L25866):**

  ```lm2
  document\css\libcss\css_computed_border_left_style(input_style)
  ```

  **Реализация C:** [computed.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1128)

  Источник: [computed.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7c4b48a30bf906b8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:452 (libcss: css_computed_border_left_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L25005)

  **Форма вызова [`css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L25005):**

  ```lm2
  document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-442)

  Источник: [computed.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7686248e1008f84b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:175 (libcss: css_computed_border_left_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L24895)

  **Форма вызова [`css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L24895):**

  ```lm2
  document\css\libcss\css_computed_border_right_color(input_style input_color)
  ```

  **Реализация C:** [computed.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-653)

  Источник: [computed.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3de720b500d46295).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:215 (libcss: css_computed_border_right_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L25871)

  **Форма вызова [`css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L25871):**

  ```lm2
  document\css\libcss\css_computed_border_right_style(input_style)
  ```

  **Реализация C:** [computed.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1118)

  Источник: [computed.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e5a624529e0d35da).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:446 (libcss: css_computed_border_right_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L25013)

  **Форма вызова [`css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L25013):**

  ```lm2
  document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-430)

  Источник: [computed.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_87179eb7351cd6b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:167 (libcss: css_computed_border_right_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L25287)

  **Форма вызова [`css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L25287):**

  ```lm2
  document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  **Реализация C:** [computed.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-364)

  Источник: [computed.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:25261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25261)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8614575738748f5b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:126 (libcss: css_computed_border_spacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:25261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25261)

- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L24901)

  **Форма вызова [`css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L24901):**

  ```lm2
  document\css\libcss\css_computed_border_top_color(input_style input_color)
  ```

  **Реализация C:** [computed.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-647)

  Источник: [computed.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_907c27bafcd5e22a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:211 (libcss: css_computed_border_top_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L25876)

  **Форма вызова [`css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L25876):**

  ```lm2
  document\css\libcss\css_computed_border_top_style(input_style)
  ```

  **Реализация C:** [computed.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1113)

  Источник: [computed.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fb978c63ada390a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:443 (libcss: css_computed_border_top_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L25021)

  **Форма вызова [`css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L25021):**

  ```lm2
  document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-424)

  Источник: [computed.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d9c0a2fd9a8f56e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:163 (libcss: css_computed_border_top_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L25028)

  **Форма вызова [`css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L25028):**

  ```lm2
  document\css\libcss\css_computed_bottom(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-560)

  Источник: [computed.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4b8122c60dbd7531).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:203 (libcss: css_computed_bottom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L25881)

  **Форма вызова [`css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L25881):**

  ```lm2
  document\css\libcss\css_computed_box_sizing(input_style)
  ```

  **Реализация C:** [computed.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-671)

  Источник: [computed.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3ba6ba5a12f344b9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:227 (libcss: css_computed_box_sizing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L25906)

  **Форма вызова [`css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L25906):**

  ```lm2
  document\css\libcss\css_computed_clear(input_style)
  ```

  **Реализация C:** [computed.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-887)

  Источник: [computed.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bcdcad5b71b006f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:330 (libcss: css_computed_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L25299)

  **Форма вызова [`css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L25299):**

  ```lm2
  document\css\libcss\css_computed_column_count(input_style input_column_count)
  ```

  **Реализация C:** [computed.c:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-987)

  Источник: [computed.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25292)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_555951df40efa7cf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:394 (libcss: css_computed_column_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:25292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25292)

- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L25911)

  **Форма вызова [`css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L25911):**

  ```lm2
  document\css\libcss\css_computed_column_fill(input_style)
  ```

  **Реализация C:** [computed.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-993)

  Источник: [computed.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7925b92ceb40ab97).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:398 (libcss: css_computed_column_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L25036)

  **Форма вызова [`css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L25036):**

  ```lm2
  document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-998)

  Источник: [computed.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_39044cf8c064c97d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:401 (libcss: css_computed_column_gap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L24913)

  **Форма вызова [`css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L24913):**

  ```lm2
  document\css\libcss\css_computed_column_rule_color(input_style input_color)
  ```

  **Реализация C:** [computed.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1010)

  Источник: [computed.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_37b6a1339cb0672d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:405 (libcss: css_computed_column_rule_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L25916)

  **Форма вызова [`css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L25916):**

  ```lm2
  document\css\libcss\css_computed_column_rule_style(input_style)
  ```

  **Реализация C:** [computed.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1022)

  Источник: [computed.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cf069582bf9726bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:409 (libcss: css_computed_column_rule_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L25044)

  **Форма вызова [`css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L25044):**

  ```lm2
  document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1027)

  Источник: [computed.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_51bbe120cad17832).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:412 (libcss: css_computed_column_rule_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L25921)

  **Форма вызова [`css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L25921):**

  ```lm2
  document\css\libcss\css_computed_column_span(input_style)
  ```

  **Реализация C:** [computed.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1041)

  Источник: [computed.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_929e9fa2233bf63e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:416 (libcss: css_computed_column_span)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L25052)

  **Форма вызова [`css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L25052):**

  ```lm2
  document\css\libcss\css_computed_column_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1046)

  Источник: [computed.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bd4f832aa4197d4c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:419 (libcss: css_computed_column_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L24809)

  **Форма вызова [`css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L24809):**

  ```lm2
  document\css\libcss\css_computed_display(input_style input_root)
  ```

  **Реализация C:** [computed.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1052)

  Источник: [computed.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:24802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24802)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f2e12e301a92e3fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:427 (libcss: css_computed_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:24802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24802)

- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L25931)

  **Форма вызова [`css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L25931):**

  ```lm2
  document\css\libcss\css_computed_display_static(input_style)
  ```

  **Реализация C:** [computed.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1092)

  Источник: [computed.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2d28df76be62e36d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:430 (libcss: css_computed_display_static)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L25060)

  **Форма вызова [`css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L25060):**

  ```lm2
  document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1215)

  Источник: [computed.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-505) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0a51c432d9732be4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:505 (libcss: css_computed_flex_basis)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-505) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L25941)

  **Форма вызова [`css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L25941):**

  ```lm2
  document\css\libcss\css_computed_flex_direction(input_style)
  ```

  **Реализация C:** [computed.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1221)

  Источник: [computed.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-510) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ec9c11a060b2f9f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:510 (libcss: css_computed_flex_direction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-510) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L24954)

  **Форма вызова [`css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L24954):**

  ```lm2
  document\css\libcss\css_computed_flex_grow(input_style input_number)
  ```

  **Реализация C:** [computed.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1226)

  Источник: [computed.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:24947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24947)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_6b451636e7a028d7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:513 (libcss: css_computed_flex_grow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:24947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24947)

- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L24960)

  **Форма вызова [`css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L24960):**

  ```lm2
  document\css\libcss\css_computed_flex_shrink(input_style input_number)
  ```

  **Реализация C:** [computed.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1232)

  Источник: [computed.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:24947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24947)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d88d157253acfde2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:517 (libcss: css_computed_flex_shrink)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:24947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24947)

- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L25946)

  **Форма вызова [`css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L25946):**

  ```lm2
  document\css\libcss\css_computed_flex_wrap(input_style)
  ```

  **Реализация C:** [computed.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1238)

  Источник: [computed.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_180e044cf9db5661).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:521 (libcss: css_computed_flex_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L25951)

  **Форма вызова [`css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L25951):**

  ```lm2
  document\css\libcss\css_computed_float(input_style)
  ```

  **Реализация C:** [computed.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-826)

  Источник: [computed.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2f2045241c1ad7c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:310 (libcss: css_computed_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L25075)

  **Форма вызова [`css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L25075):**

  ```lm2
  document\css\libcss\css_computed_height(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-676)

  Источник: [computed.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2d601333ca5cdb21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:230 (libcss: css_computed_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L25971)

  **Форма вызова [`css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L25971):**

  ```lm2
  document\css\libcss\css_computed_justify_content(input_style)
  ```

  **Реализация C:** [computed.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1243)

  Источник: [computed.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b34dc0eb3875bba6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:524 (libcss: css_computed_justify_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L25082)

  **Форма вызова [`css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L25082):**

  ```lm2
  document\css\libcss\css_computed_left(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-598)

  Источник: [computed.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0e15381201183947).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:207 (libcss: css_computed_left)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L25100)

  **Форма вызова [`css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L25100):**

  ```lm2
  document\css\libcss\css_computed_line_height(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-682)

  Источник: [computed.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d4c1d50bbda43084).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:234 (libcss: css_computed_line_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L25976)

  **Форма вызова [`css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L25976):**

  ```lm2
  document\css\libcss\css_computed_list_style_position(input_style)
  ```

  **Реализация C:** [computed.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1163)

  Источник: [computed.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3feeb693ea11d685).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:473 (libcss: css_computed_list_style_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L25108)

  **Форма вызова [`css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L25108):**

  ```lm2
  document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-712)

  Источник: [computed.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d850f76876251c6f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:254 (libcss: css_computed_margin_bottom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L25116)

  **Форма вызова [`css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L25116):**

  ```lm2
  document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-718)

  Источник: [computed.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_11bf1fa480f71350).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:258 (libcss: css_computed_margin_left)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L25124)

  **Форма вызова [`css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L25124):**

  ```lm2
  document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-706)

  Источник: [computed.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_427ee470c36d7a2b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:250 (libcss: css_computed_margin_right)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L25132)

  **Форма вызова [`css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L25132):**

  ```lm2
  document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-700)

  Источник: [computed.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d80a55932e4195f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:246 (libcss: css_computed_margin_top)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L25140)

  **Форма вызова [`css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L25140):**

  ```lm2
  document\css\libcss\css_computed_max_height(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-744)

  Источник: [computed.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_251e5b2d31c3aa2d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:274 (libcss: css_computed_max_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L25148)

  **Форма вызова [`css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L25148):**

  ```lm2
  document\css\libcss\css_computed_max_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-750)

  Источник: [computed.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_21467ef9da445572).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:278 (libcss: css_computed_max_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L25156)

  **Форма вызова [`css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L25156):**

  ```lm2
  document\css\libcss\css_computed_min_height(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-844)

  Источник: [computed.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_86b67ba2c7176de2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:319 (libcss: css_computed_min_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L25164)

  **Форма вызова [`css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L25164):**

  ```lm2
  document\css\libcss\css_computed_min_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-863)

  Источник: [computed.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_56d680a3572bfb45).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:323 (libcss: css_computed_min_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L25310)

  **Форма вызова [`css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L25310):**

  ```lm2
  document\css\libcss\css_computed_order(input_style input_order)
  ```

  **Реализация C:** [computed.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1248)

  Источник: [computed.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:25303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25303)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2149a281cbf7803f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:527 (libcss: css_computed_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:25303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25303)

- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L25172)

  **Форма вызова [`css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L25172):**

  ```lm2
  document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-351)

  Источник: [computed.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_51fa364151477df3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:122 (libcss: css_computed_outline_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L25991)

  **Форма вызова [`css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L25991):**

  ```lm2
  document\css\libcss\css_computed_overflow_x(input_style)
  ```

  **Реализация C:** [computed.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-916)

  Источник: [computed.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_14a1395eb7095fc1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:349 (libcss: css_computed_overflow_x)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L25996)

  **Форма вызова [`css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L25996):**

  ```lm2
  document\css\libcss\css_computed_overflow_y(input_style)
  ```

  **Реализация C:** [computed.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-921)

  Источник: [computed.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-352) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4d00ac3da1001fdf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:352 (libcss: css_computed_overflow_y)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-352) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L25180)

  **Форма вызова [`css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L25180):**

  ```lm2
  document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-904)

  Источник: [computed.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ea28883186608fb6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:341 (libcss: css_computed_padding_bottom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L25188)

  **Форма вызова [`css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L25188):**

  ```lm2
  document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-910)

  Источник: [computed.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_157eff0bf3c8a666).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:345 (libcss: css_computed_padding_left)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L25196)

  **Форма вызова [`css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L25196):**

  ```lm2
  document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-898)

  Источник: [computed.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a47d359787ba5b78).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:337 (libcss: css_computed_padding_right)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L25204)

  **Форма вызова [`css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L25204):**

  ```lm2
  document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-892)

  Источник: [computed.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5b0c98a5cfe15718).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:333 (libcss: css_computed_padding_top)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L26016)

  **Форма вызова [`css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L26016):**

  ```lm2
  document\css\libcss\css_computed_position(input_style)
  ```

  **Реализация C:** [computed.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-926)

  Источник: [computed.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3608aea2c7af298e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:355 (libcss: css_computed_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L25211)

  **Форма вызова [`css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L25211):**

  ```lm2
  document\css\libcss\css_computed_right(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-511)

  Источник: [computed.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0d0092a1c6adbca3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:199 (libcss: css_computed_right)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L26026)

  **Форма вызова [`css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L26026):**

  ```lm2
  document\css\libcss\css_computed_text_align(input_style)
  ```

  **Реализация C:** [computed.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1168)

  Источник: [computed.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_89fa87ae5ebce5b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:476 (libcss: css_computed_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L25233)

  **Форма вызова [`css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L25233):**

  ```lm2
  document\css\libcss\css_computed_top(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-472)

  Источник: [computed.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_853c7b6b9ea19a1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:195 (libcss: css_computed_top)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L25241)

  **Форма вызова [`css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L25241):**

  ```lm2
  document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-412)

  Источник: [computed.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cc009cefda557394).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:155 (libcss: css_computed_vertical_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L25248)

  **Форма вызова [`css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L25248):**

  ```lm2
  document\css\libcss\css_computed_width(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-807)

  Источник: [computed.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_596a5dc5062839e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:304 (libcss: css_computed_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L24865)

  Получите значение свойства ширины в пикселях устройства.

  **Результат:** CSS_WIDTH_SET или CSS_WIDTH_AUTO.

  **Форма вызова [`css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L24865):**

  ```lm2
  document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
  ```

  <a id="worked-capi_e0caeb8b00940f70"></a>
  **Пример на LMX · `css_computed_width_px`**

  Сравним результат `css_computed_width_px` с порогом 16, включая саму границу.

  ```lm2
  uint8_t: measured := document\css\libcss\css_computed_width_px(style unit_ctx available_px px_out)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если для available_px установлено отрицательное число (недопустимое), то, если для вычисления потребуется действительная доступная ширина, оно вернет CSS_WIDTH_AUTO.

  Это преобразует выражения `calc()` в используемые значения.

  </details>

  **Реализация C:** [computed.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-756)

  Источник: [computed.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:24852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24852) · [computed.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:24852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24852)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e0caeb8b00940f70).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:298 (libcss: css_computed_width_px)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:24852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24852)

### Фон, границы и видимость

| Аргументы | Назначение и использование |
| --- | --- |
| `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `color`, `opacity`, `z_index` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L25846)

  **Форма вызова [`css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L25846):**

  ```lm2
  document\css\libcss\css_computed_background_attachment(input_style)
  ```

  **Реализация C:** [computed.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-724)

  Источник: [computed.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ff8701bf1d5f9499).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:262 (libcss: css_computed_background_attachment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L24877)

  **Форма вызова [`css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L24877):**

  ```lm2
  document\css\libcss\css_computed_background_color(input_style input_color)
  ```

  **Реализация C:** [computed.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-688)

  Источник: [computed.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5f8197c9547d4fe0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:238 (libcss: css_computed_background_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L25388)

  **Форма вызова [`css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L25388):**

  ```lm2
  document\css\libcss\css_computed_background_image(input_style input_url)
  ```

  **Реализация C:** [computed.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-448)

  Источник: [computed.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:25381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25381)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1d46a1f8f2615577).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:179 (libcss: css_computed_background_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-179) · [Адаптер LMX: document.lm2:25381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25381)

- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L25851)

  **Форма вызова [`css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L25851):**

  ```lm2
  document\css\libcss\css_computed_background_repeat(input_style)
  ```

  **Реализация C:** [computed.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-882)

  Источник: [computed.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_6f14260b77dd80e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:327 (libcss: css_computed_background_repeat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L24907)

  **Форма вызова [`css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L24907):**

  ```lm2
  document\css\libcss\css_computed_color(input_style input_color)
  ```

  **Реализация C:** [computed.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-454)

  Источник: [computed.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_077db7f2875e6d82).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:183 (libcss: css_computed_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L24943)

  **Форма вызова [`css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L24943):**

  ```lm2
  document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
  ```

  **Реализация C:** [computed.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-937)

  Источник: [computed.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:24936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24936)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_706627dc2811a6e4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:362 (libcss: css_computed_fill_opacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:24936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24936)

- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L24971)

  **Форма вызова [`css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L24971):**

  ```lm2
  document\css\libcss\css_computed_opacity(input_style input_opacity)
  ```

  **Реализация C:** [computed.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-931)

  Источник: [computed.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:24964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24964)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_73b45efb3af53c48).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:358 (libcss: css_computed_opacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:24964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24964)

- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L24919)

  **Форма вызова [`css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L24919):**

  ```lm2
  document\css\libcss\css_computed_outline_color(input_style input_color)
  ```

  **Реализация C:** [computed.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-345)

  Источник: [computed.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_03bd466568cbad08).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:119 (libcss: css_computed_outline_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:24870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24870)

- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L25986)

  **Форма вызова [`css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L25986):**

  ```lm2
  document\css\libcss\css_computed_outline_style(input_style)
  ```

  **Реализация C:** [computed.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1143)

  Источник: [computed.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f4337afff33c482a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:461 (libcss: css_computed_outline_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L24982)

  **Форма вызова [`css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L24982):**

  ```lm2
  document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
  ```

  **Реализация C:** [computed.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-943)

  Источник: [computed.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:24975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24975)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_132ec53bd8cd6762).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:366 (libcss: css_computed_stroke_opacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:24975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24975)

- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L26046)

  **Форма вызова [`css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L26046):**

  ```lm2
  document\css\libcss\css_computed_visibility(input_style)
  ```

  <a id="worked-capi_98aec801991de0e3"></a>
  **Пример на LMX · `css_computed_visibility`**

  Сверим ответ `css_computed_visibility` с контрольным значением `expected` того же типа.

  ```lm2
  uint8_t: observed := document\css\libcss\css_computed_visibility(style)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [computed.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1158)

  Источник: [computed.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_98aec801991de0e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:470 (libcss: css_computed_visibility)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L25343)

  **Форма вызова [`css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L25343):**

  ```lm2
  document\css\libcss\css_computed_z_index(input_style input_z_index)
  ```

  **Реализация C:** [computed.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-694)

  Источник: [computed.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:25336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25336)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_baf343d3301bd45c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:242 (libcss: css_computed_z_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:25336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25336)

### Шрифт и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `names` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `result`, `results`, `media` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L25406)

  **Форма вызова [`css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L25406):**

  ```lm2
  document\css\libcss\css_computed_font_family(input_style input_names)
  ```

  **Реализация C:** [computed.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1107)

  Источник: [computed.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:25399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25399)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8fbe70a866e2a503).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:439 (libcss: css_computed_font_family)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:25399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25399)

- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L25068)

  **Форма вызова [`css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L25068):**

  ```lm2
  document\css\libcss\css_computed_font_size(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-418)

  Источник: [computed.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e0ecc82770deb999).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:159 (libcss: css_computed_font_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L25956)

  **Форма вызова [`css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L25956):**

  ```lm2
  document\css\libcss\css_computed_font_style(input_style)
  ```

  **Реализация C:** [computed.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-839)

  Источник: [computed.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d5f03bac5f2ed943).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:316 (libcss: css_computed_font_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L25961)

  **Форма вызова [`css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L25961):**

  ```lm2
  document\css\libcss\css_computed_font_variant(input_style)
  ```

  **Реализация C:** [computed.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1097)

  Источник: [computed.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ed42d0741c6d2334).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:433 (libcss: css_computed_font_variant)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25966)

  **Форма вызова [`css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25966):**

  ```lm2
  document\css\libcss\css_computed_font_weight(input_style)
  ```

  **Реализация C:** [computed.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1133)

  Источник: [computed.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cfd99f8008d17782).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:455 (libcss: css_computed_font_weight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L25092)

  **************************************************************************** Средства доступа к свойствам * *************************************************************************

  **Форма вызова [`css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L25092):**

  ```lm2
  document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-339)

  Источник: [computed.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-334) · [computed.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_978188605ba42988).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:115 (libcss: css_computed_letter_spacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L26031)

  **Форма вызова [`css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L26031):**

  ```lm2
  document\css\libcss\css_computed_text_decoration(input_style)
  ```

  **Реализация C:** [computed.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1102)

  Источник: [computed.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8b6397b6cfb44710).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:436 (libcss: css_computed_text_decoration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L25226)

  **Форма вызова [`css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L25226):**

  ```lm2
  document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-954)

  Источник: [computed.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_16ed1c995a3faf6f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:373 (libcss: css_computed_text_indent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L26036)

  **Форма вызова [`css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L26036):**

  ```lm2
  document\css\libcss\css_computed_text_transform(input_style)
  ```

  **Реализация C:** [computed.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-949)

  Источник: [computed.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5b10913bf6b5f5a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:370 (libcss: css_computed_text_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L26051)

  **Форма вызова [`css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L26051):**

  ```lm2
  document\css\libcss\css_computed_white_space(input_style)
  ```

  **Реализация C:** [computed.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-960)

  Источник: [computed.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bc15e74a25dbe04c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:377 (libcss: css_computed_white_space)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L25256)

  **Форма вызова [`css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L25256):**

  ```lm2
  document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-371)

  Источник: [computed.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_45aac5a3de0e3522).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:131 (libcss: css_computed_word_spacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L26056)

  **Форма вызова [`css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L26056):**

  ```lm2
  document\css\libcss\css_computed_writing_mode(input_style)
  ```

  **Реализация C:** [computed.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-377)

  Источник: [computed.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2075d58ced58983f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:313 (libcss: css_computed_writing_mode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L25553)

  Поиск context выбора для определенных гарнитур шрифтов

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L25553):**

  ```lm2
  document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
  ```

  **Реализация C:** [select.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1567)

  Источник: [select.c:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1557) · [select.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:25538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25538)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4d55caf1b0213847).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:228 (libcss: css_select_font_faces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:25538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25538)

- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26136)

  Уничтожить набор результатов шрифта

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26136):**

  ```lm2
  document\css\libcss\css_select_font_faces_results_destroy(input_results)
  ```

  <a id="worked-capi_a40eaf1db7860b35"></a>
  **Пример на LMX · `css_select_font_faces_results_destroy`**

  Вызовем `css_select_font_faces_results_destroy` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\css\libcss\css_error: observed := document\css\libcss\css_select_font_faces_results_destroy(results)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [select.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1676)

  Источник: [select.c:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1670) · [select.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:26129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26129)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a40eaf1db7860b35).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:233 (libcss: css_select_font_faces_results_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:26129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26129)

### Выбор, композиция и другие свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `value`, `rect`, `content` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L25886)

  **Форма вызова [`css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L25886):**

  ```lm2
  document\css\libcss\css_computed_break_after(input_style)
  ```

  **Реализация C:** [computed.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-972)

  Источник: [computed.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_939a37f458ac393b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:385 (libcss: css_computed_break_after)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L25891)

  **Форма вызова [`css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L25891):**

  ```lm2
  document\css\libcss\css_computed_break_before(input_style)
  ```

  **Реализация C:** [computed.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-977)

  Источник: [computed.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e3a8cdddc8394cea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:388 (libcss: css_computed_break_before)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25896)

  **Форма вызова [`css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25896):**

  ```lm2
  document\css\libcss\css_computed_break_inside(input_style)
  ```

  **Реализация C:** [computed.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-982)

  Источник: [computed.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b7198fe807ac25b6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:391 (libcss: css_computed_break_inside)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L25901)

  **Форма вызова [`css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L25901):**

  ```lm2
  document\css\libcss\css_computed_caption_side(input_style)
  ```

  **Реализация C:** [computed.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-734)

  Источник: [computed.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2626f68cec4561a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:268 (libcss: css_computed_caption_side)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L24931)

  **Форма вызова [`css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L24931):**

  ```lm2
  document\css\libcss\css_computed_clip(input_style input_rect)
  ```

  **Реализация C:** [computed.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-400)

  Источник: [computed.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:24924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24924)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_45910c35c48ad55a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:147 (libcss: css_computed_clip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:24924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24924)

- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L25356)

  **Форма вызова [`css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L25356):**

  ```lm2
  document\css\libcss\css_computed_content(input_style input_content)
  ```

  **Реализация C:** [computed.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-406)

  Источник: [computed.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:25348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25348)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a11fe91bde69df2b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:151 (libcss: css_computed_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:25348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25348)

- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L25369)

  **Форма вызова [`css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L25369):**

  ```lm2
  document\css\libcss\css_computed_counter_increment(input_style input_counters)
  ```

  **Реализация C:** [computed.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-382)

  Источник: [computed.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25361)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3949bd2169abdc6a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:135 (libcss: css_computed_counter_increment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25361)

- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L25376)

  **Форма вызова [`css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L25376):**

  ```lm2
  document\css\libcss\css_computed_counter_reset(input_style input_counters)
  ```

  **Реализация C:** [computed.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-388)

  Источник: [computed.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25361)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e473c445e6b32615).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:139 (libcss: css_computed_counter_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:25361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25361)

- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L25429)

  **Форма вызова [`css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L25429):**

  ```lm2
  document\css\libcss\css_computed_cursor(input_style input_urls)
  ```

  **Реализация C:** [computed.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-394)

  Источник: [computed.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:25422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25422)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1555b9cfa5e0d0bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:143 (libcss: css_computed_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:25422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25422)

- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L25926)

  **Форма вызова [`css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L25926):**

  ```lm2
  document\css\libcss\css_computed_direction(input_style)
  ```

  **Реализация C:** [computed.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-739)

  Источник: [computed.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f0c2dc39f3745dc3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:271 (libcss: css_computed_direction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L25936)

  **Форма вызова [`css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L25936):**

  ```lm2
  document\css\libcss\css_computed_empty_cells(input_style)
  ```

  **Реализация C:** [computed.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-821)

  Источник: [computed.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b4efa8165fab9328).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:307 (libcss: css_computed_empty_cells)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L24797)

  Форматирование значения в текстовую string, управляемую стилем списка.

  **Результат:** CSS_OK об успехе и buffer и format_length обновлены.

  **Форма вызова [`css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L24797):**

  ```lm2
  document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, определенный в select.h

  </details>

  **Реализация C:** [format_list_style.c:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=ru#line-1192)

  Источник: [format_list_style.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=ru#line-1191) · [computed.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:24781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24781)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e25444f6455746ef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:104 (libcss: css_computed_format_list_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:24781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24781)

- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L25394)

  **Форма вызова [`css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L25394):**

  ```lm2
  document\css\libcss\css_computed_list_style_image(input_style input_url)
  ```

  **Реализация C:** [computed.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-460)

  Источник: [computed.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:25381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25381)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7b19aecef074f4ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:187 (libcss: css_computed_list_style_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:25381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25381)

- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L25981)

  **Форма вызова [`css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L25981):**

  ```lm2
  document\css\libcss\css_computed_list_style_type(input_style)
  ```

  **Реализация C:** [computed.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1138)

  Источник: [computed.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5acda1e1e09c6338).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:458 (libcss: css_computed_list_style_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L25321)

  **Форма вызова [`css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L25321):**

  ```lm2
  document\css\libcss\css_computed_orphans(input_style input_orphans)
  ```

  **Реализация C:** [computed.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1188)

  Источник: [computed.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:25314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25314)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d524ffb05f9a8af6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:488 (libcss: css_computed_orphans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:25314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25314)

- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L26001)

  **Форма вызова [`css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L26001):**

  ```lm2
  document\css\libcss\css_computed_page_break_after(input_style)
  ```

  **Реализация C:** [computed.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1173)

  Источник: [computed.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e373f21ebf9cd16c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:479 (libcss: css_computed_page_break_after)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L26006)

  **Форма вызова [`css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L26006):**

  ```lm2
  document\css\libcss\css_computed_page_break_before(input_style)
  ```

  **Реализация C:** [computed.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1178)

  Источник: [computed.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_daecb92acb9cc04b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:482 (libcss: css_computed_page_break_before)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L26011)

  **Форма вызова [`css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L26011):**

  ```lm2
  document\css\libcss\css_computed_page_break_inside(input_style)
  ```

  **Реализация C:** [computed.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1183)

  Источник: [computed.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_85d1ac9ba3169d73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:485 (libcss: css_computed_page_break_inside)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L25418)

  **Форма вызова [`css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L25418):**

  ```lm2
  document\css\libcss\css_computed_quotes(input_style input_quotes)
  ```

  **Реализация C:** [computed.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-466)

  Источник: [computed.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:25410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25410)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_168e069844c55cc9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:191 (libcss: css_computed_quotes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:25410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25410)

- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L25218)

  **Форма вызова [`css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L25218):**

  ```lm2
  document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
  ```

  **Реализация C:** [computed.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1004)

  Источник: [computed.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_77daa26727cc4206).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:423 (libcss: css_computed_row_gap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:24987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24987)

- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L24776)

  Составьте два вычисляемых стиля

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L24776):**

  ```lm2
  document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `parent` — полностью составленный стиль (поэтому не имеет наследственных свойств)

  </details>

  **Реализация C:** [computed.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-296)

  Источник: [computed.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-283) · [computed.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:24762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24762)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3ea89517dc21e917).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:82 (libcss: css_computed_style_compose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:24762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24762)

- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L26112)

  Уничтожить вычисленный стиль

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L26112):**

  ```lm2
  document\css\libcss\css_computed_style_destroy(input_style)
  ```

  **Реализация C:** [computed.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-107)

  Источник: [computed.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-101) · [computed.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26105)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e1188fc0ff751cdc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:80 (libcss: css_computed_style_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26105)

- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L26021)

  **Форма вызова [`css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L26021):**

  ```lm2
  document\css\libcss\css_computed_table_layout(input_style)
  ```

  **Реализация C:** [computed.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1148)

  Источник: [computed.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_441e9ecffe40cfe9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:464 (libcss: css_computed_table_layout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L26041)

  **Форма вызова [`css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L26041):**

  ```lm2
  document\css\libcss\css_computed_unicode_bidi(input_style)
  ```

  **Реализация C:** [computed.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1153)

  Источник: [computed.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cccaefa3af2bbf9c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:467 (libcss: css_computed_unicode_bidi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25826)

- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L25332)

  **Форма вызова [`css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L25332):**

  ```lm2
  document\css\libcss\css_computed_widows(input_style input_widows)
  ```

  **Реализация C:** [computed.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1194)

  Источник: [computed.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:25325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25325)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_637bcd8095608069).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: computed.h:492 (libcss: css_computed_widows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:25325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25325)

- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L25675)

  Обработка libcss_node_data при изменении/удалении DOM.

  **Результат:** CSS_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L25675):**

  ```lm2
  document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При удалении узла DOM, если он имеет libcss_node_data, вызовите действие CSS_NODE_DELETED, чтобы гарантировать отсутствие утечки libcss_node_data.
  Не вызывает обработчик->set_libcss_node_data.

  При изменении узла DOM, если узел имеет libcss_node_data, вызовите с помощью CSS_NODE_MODIFIED.  Это приведет к вызову handler->set_libcss_node_data для узла.

  При изменении предков узла DOM, если узел имеет libcss_node_data, вызовите с помощью CSS_NODE_ANCESTORS_MODIFIED.  Это приведет к вызову handler->set_libcss_node_data для узла.

  Если узел DOM с libcss_node_data клонирован, а его предки также являются клонами, вызовите CSS_NODE_CLONED.  Это приведет к вызову handler->set_libcss_node_data для узла клонирования.

  Экспортированная function задокументирована в общедоступном заголовке select.h.

  </details>

  **Реализация C:** [select.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-184)

  Источник: [select.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-183) · [select.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:25658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25658)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1a90a59527bc0641).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:198 (libcss: css_libcss_node_data_handler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:25658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25658)

- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L26193)

  Создайте context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L26193):**

  ```lm2
  document\css\libcss\css_select_ctx_create(input_result)
  ```

  <a id="worked-capi_515eca50da17d0ac"></a>
  **Пример на LMX · `css_select_ctx_create`**

  Вызовем `css_select_ctx_create` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\css\libcss\css_error: observed := document\css\libcss\css_select_ctx_create(givenResult)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [select.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-240)

  Источник: [select.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-234) · [select.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:26186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26186)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_515eca50da17d0ac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:202 (libcss: css_select_ctx_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:26186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26186)

- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L26124)

  Уничтожить context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L26124):**

  ```lm2
  document\css\libcss\css_select_ctx_destroy(input_ctx)
  ```

  **Реализация C:** [select.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-276)

  Источник: [select.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-270) · [select.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:26117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26117)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_162b0915aa5af4bf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:203 (libcss: css_select_ctx_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:26117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26117)

- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L25623)

  Получите стиль по умолчанию, например. для анонимного блока подразумеваемого элемента

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L25623):**

  ```lm2
  document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
  ```

  **Реализация C:** [select.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-507)

  Источник: [select.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-498) · [select.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:25610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25610)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_df18c02f84a02de1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:218 (libcss: css_select_default_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:25610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25610)

- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26148)

  Уничтожить набор результатов выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26148):**

  ```lm2
  document\css\libcss\css_select_results_destroy(input_results)
  ```

  **Реализация C:** [select.c:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1540)

  Источник: [select.c:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1534) · [select.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-226) · [Адаптер LMX: document.lm2:26141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26141)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8d24c22db59b6570).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:226 (libcss: css_select_results_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-226) · [Адаптер LMX: document.lm2:26141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26141)

- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L25533)

  Выберите стиль для данного узла

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  При вычислении стиля не делается никаких ссылок на стиль родительского узла. Таким образом, полученный вычисленный стиль не готов к немедленному использованию, поскольку некоторые свойства могут быть помечены как унаследованные.
  Используйте css_computed_style_compose(), чтобы получить полностью вычисленный стиль.

  Этот двухэтапный подход к вычислению стиля позволяет клиенту сохранять частично вычисленный стиль и эффективно обновлять полностью вычисленный стиль узла при изменении макета.

  **Форма вызова [`css_select_style`](../../docs/core_catalog/bindings/document.lm2#L25533):**

  ```lm2
  document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
  ```

  **Реализация C:** [select.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1255)

  Источник: [select.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1233) · [select.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:25508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25508)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0675c075dbb701ff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Исходник C: select.h:221 (libcss: css_select_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:25508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25508)

<a id="purpose-properties"></a>
## Свойства и значения

Font face описывает семейство шрифта и доступные источники. Преобразования единиц связывают CSS-значения с размером на устройстве, сохраняя нужные параметры масштаба.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `device_dpi`, `css_pixels`, `device_pixels` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | Font face и его источники: index выбирает источник, location возвращает его адрес, font_family — имя семейства. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L25457)

  Получите количество потенциальных местоположений источников для шрифта.

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L25457):**

  ```lm2
  document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
  ```

  <a id="worked-capi_fd7a9b136d1567cb"></a>
  **Пример на LMX · `css_font_face_count_srcs`**

  Вызовем `css_font_face_count_srcs` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  document\css\libcss\css_error: observed := document\css\libcss\css_font_face_count_srcs(font_face count)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [font_face.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-152)

  Источник: [font_face.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-144) · [font_face.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:25448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25448)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fd7a9b136d1567cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L26069)

  Получите стиль шрифта для шрифта-face.

  **Результат:** Стиль, как css_font_style_e

  **Форма вызова [`css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L26069):**

  ```lm2
  document\css\libcss\css_font_face_font_style(input_font_face)
  ```

  **Реализация C:** [font_face.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-128)

  Источник: [font_face.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-122) · [font_face.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:26061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26061)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_724490157bf9407c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L26077)

  Получите вес шрифта для шрифта-face.

  **Результат:** Стиль, как css_font_weight_e

  **Форма вызова [`css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L26077):**

  ```lm2
  document\css\libcss\css_font_face_font_weight(input_font_face)
  ```

  **Реализация C:** [font_face.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-139)

  Источник: [font_face.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-133) · [font_face.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:26061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26061)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_da5eb3a56742f09f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L25443)

  Получить имя семейства шрифтов шрифта

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L25443):**

  ```lm2
  document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
  ```

  **Реализация C:** [font_face.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-111)

  Источник: [font_face.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-103) · [font_face.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:25434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25434)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1371fe5a009f8cf8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L25489)

  Получить определенное местоположение источника из шрифта

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L25489):**

  ```lm2
  document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
  ```

  **Реализация C:** [font_face.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-171)

  Источник: [font_face.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-162) · [font_face.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:25478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25478)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fc871ceb124df683).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L26089)

  Получите format шрифта для источника Font-face.

  **Результат:** format, если он указан

  **Форма вызова [`css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L26089):**

  ```lm2
  document\css\libcss\css_font_face_src_format(input_src)
  ```

  **Реализация C:** [font_face.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-223)

  Источник: [font_face.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-217) · [font_face.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:26082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26082)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3972ad1227ba508b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L25473)

  Получите местоположение источника шрифта-face.

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L25473):**

  ```lm2
  document\css\libcss\css_font_face_src_get_location(input_src input_location)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. type местоположения (локальный или URL) можно получить из css_font_face_src_location_type, а format шрифта (если указан) из css_font_face_src_format.

  </details>

  **Реализация C:** [font_face.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-194)

  Источник: [font_face.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-182) · [font_face.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:25462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-25462)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a9810ee4e1dd79d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L26100)

  Получите type местоположения для источника шрифта-face.

  **Результат:** type местоположения

  **Форма вызова [`css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L26100):**

  ```lm2
  document\css\libcss\css_font_face_src_location_type(input_src)
  ```

  **Реализация C:** [font_face.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-211)

  Источник: [font_face.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-205) · [font_face.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:26093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-26093)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b31beab700c08902).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L24431)

  Преобразование пикселей CSS в физические пиксели.

  **Результат:** Длина в пикселях устройства.

  **Форма вызова [`css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L24431):**

  ```lm2
  document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
  ```

  **Реализация в заголовке:** [unit.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:24422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24422)

  Источник: [unit.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:24422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24422) · [unit.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:24422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24422)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d0b443b616874540).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L24444)

  Преобразуйте пиксели устройства в пиксели CSS.

  **Результат:** Длина в CSS-пикселях.

  **Форма вызова [`css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L24444):**

  ```lm2
  document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
  ```

  **Реализация в заголовке:** [unit.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:24435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24435)

  Источник: [unit.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:24435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24435) · [unit.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:24435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24435)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c3a1d57d79f9b47b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L24827)

  Преобразуйте длину в точки (pt).

  **Результат:** Длина в пунктах.

  **Форма вызова [`css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L24827):**

  ```lm2
  document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспортированная function, описанная в libcss/unit.h.

  </details>

  **Реализация C:** [unit.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-119)

  Источник: [unit.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-118) · [unit.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f95ceeafdd355ee3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L24837)

  Преобразуйте длину в пиксели CSS.

  **Результат:** Длина в пикселях CSS.

  **Форма вызова [`css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L24837):**

  ```lm2
  document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспортированная function, описанная в libcss/unit.h.

  </details>

  **Реализация C:** [unit.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-338)

  Источник: [unit.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-337) · [unit.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e74ac8ef874528e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L24847)

  Преобразуйте длину в пиксели устройства.

  **Результат:** Длина в пикселях устройства.

  **Форма вызова [`css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L24847):**

  ```lm2
  document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспортированная function, описанная в libcss/unit.h.

  </details>

  **Реализация C:** [unit.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-358)

  Источник: [unit.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-357) · [unit.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24814)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_56f39ee9b76e6ffc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

<a id="purpose-resources"></a>
## Контексты и ресурсы

Числа libcss представлены с фиксированной точкой. Преобразование из целого или float создаёт это представление, а арифметические операции сохраняют его масштаб.

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Операнды арифметики с фиксированной точкой или значение преобразования. Error передают функции получения текста ошибки CSS. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L24455)

  **Форма вызова [`css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L24455):**

  ```lm2
  document\css\libcss\css_add_fixed(input_x input_y)
  ```

  **Реализация в заголовке:** [fpmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

  Источник: [fpmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_315cb96c839b6e83).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L24461)

  **Форма вызова [`css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L24461):**

  ```lm2
  document\css\libcss\css_divide_fixed(input_x input_y)
  ```

  **Реализация в заголовке:** [fpmath.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

  Источник: [fpmath.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_baa366239306685c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L24565)

  Преобразование значения ошибки libcss в string

  **Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

  **Форма вызова [`css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L24565):**

  ```lm2
  document\css\libcss\css_error_to_string(input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование error code LibCSS в string

  </details>

  **Реализация C:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

  Источник: [errors.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-12) · [errors.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ferrors.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:24558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24558)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2565fef9f27072d1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24483)

  **Форма вызова [`css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24483):**

  ```lm2
  document\css\libcss\css_float_to_fixed(input_a)
  ```

  **Реализация в заголовке:** [fpmath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:24478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24478)

  Источник: [fpmath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:24478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24478)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_eb8f485296e358af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24493)

  **Форма вызова [`css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24493):**

  ```lm2
  document\css\libcss\css_int_to_fixed(input_a)
  ```

  **Реализация в заголовке:** [fpmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:24488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24488)

  Источник: [fpmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:24488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24488)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d727ee68b3b0352c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L24467)

  **Форма вызова [`css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L24467):**

  ```lm2
  document\css\libcss\css_multiply_fixed(input_x input_y)
  ```

  **Реализация в заголовке:** [fpmath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

  Источник: [fpmath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-68) · [Адаптер LMX: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e27868817aafe0c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L24587)

  Округлите значение css_fixed до ближайшего целого числа.

  **Результат:** Значение округляется до целого числа.

  **Форма вызова [`css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L24587):**

  ```lm2
  document\css\libcss\css_round_fixed(input_value)
  ```

  <a id="worked-capi_a6202453d30e45bb"></a>
  **Пример на LMX · `css_round_fixed`**

  Соберём входные данные для `css_round_fixed` в одном описании метода.

  ```lm2
  ReadCssRoundFixed:
      document\css\libcss\css_fixed: givenValue
      return: document\css\libcss\css_fixed
      run:
          return: document\css\libcss\css_round_fixed(givenValue)
  ```

  При вызове `run` получим значение типа `css_fixed`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значения в пределах 0.5 от F_MAX округляются в меньшую сторону, чтобы избежать переполнения.

  </details>

  **Реализация в заголовке:** [fpmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:24580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24580)

  Источник: [fpmath.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:24580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24580) · [fpmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:24580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24580)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a6202453d30e45bb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L24473)

  **Форма вызова [`css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L24473):**

  ```lm2
  document\css\libcss\css_subtract_fixed(input_x input_y)
  ```

  **Реализация в заголовке:** [fpmath.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

  Источник: [fpmath.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:24448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24448)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_85192469cad7a517).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

<a id="example-capi_d727ee68b3b0352c"></a>
### Пример на LMX · `css_int_to_fixed`

Для расчёта размеров в CSS запишем число 2 в формате с десятью двоичными разрядами после запятой.

```lm2
FixedCssValue:
    return: document\css\libcss\css_fixed
    run:
        const: int: whole := 2
        return: document\css\libcss\css_int_to_fixed(whole)
```

Единица в таком представлении занимает 1024 шага. Двойка кодируется целым 2048.

[`css_int_to_fixed`](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d727ee68b3b0352c) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L60)

**Практические примеры**

- [Загрузить таблицу стилей и включить её в каскад](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#scenario-more_data_css_stylesheet)
