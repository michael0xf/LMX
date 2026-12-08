# Стили CSS

Стили CSS — библиотека LibCSS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\css`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibCSS | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L24285) | Разбор CSS и подбор стилей с представлением поддерживаемых числовых значений в формате с фиксированной точкой. |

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

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L25473)

  Добавить таблицу стилей в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L25473):**

  ```lm2
  document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-309)

  Источник: [select.c:300](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L300) · [select.h:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_dc9481c01608de7d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_ctx_append_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)

- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L25525)

  Подсчитайте количество листов верхнего уровня в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L25525):**

  ```lm2
  document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-428)

  Источник: [select.c:421](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L421) · [select.h:214](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e44b4587256a2cb8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_ctx_count_sheets](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)

- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L25541)

  Получить лист из context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L25541):**

  ```lm2
  document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-446)

  Источник: [select.c:438](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L438) · [select.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_68e8cb54a596970c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_ctx_get_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)

- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L25493)

  Вставка таблицы стилей в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L25493):**

  ```lm2
  document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-330)

  Источник: [select.c:320](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L320) · [select.h:208](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_af5f0b8f85d20410).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_ctx_insert_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)

- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L25455)

  Удаление листа из context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L25455):**

  ```lm2
  document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-394)

  Источник: [select.c:387](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L387) · [select.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_273e3251e86975fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_ctx_remove_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)

- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L25606)

  Добавить исходные данные в таблицу стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L25606):**

  ```lm2
  document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-314)

  Источник: [stylesheet.c:306](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L306) · [stylesheet.h:142](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c524fac499dafeeb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_append_data](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)

- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L25391)

  Создать таблицу стилей

  **Результат:** CSS_OK при успехе, CSS_BADPARM при неверных parameter, CSS_NOMEM при нехватке memory

  **Форма вызова [`css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L25391):**

  ```lm2
  document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-128)

  Источник: [stylesheet.c:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L119) · [stylesheet.h:138](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8d68065ab8641ff8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_create](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)

- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L26060)

  Пометить, что были просмотрены последние данные таблицы стилей

  **Результат:** CSS_OK в случае успеха, CSS_IMPORTS_PENDING, если ожидается импорт, в противном случае соответствующая ошибка

  **Форма вызова [`css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L26060):**

  ```lm2
  document\css\libcss\css_stylesheet_data_done(input_sheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-334)

  Источник: [stylesheet.c:326](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L326) · [stylesheet.h:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2b5b28013e80c753).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_data_done](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)

- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L26067)

  Уничтожить таблицу стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L26067):**

  ```lm2
  document\css\libcss\css_stylesheet_destroy(input_sheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-255)

  Источник: [stylesheet.c:249](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L249) · [stylesheet.h:140](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ea5c46202801267a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)

- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L25661)

  Получить отключенный статус таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L25661):**

  ```lm2
  document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-557)

  Источник: [stylesheet.c:550](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L550) · [stylesheet.h:158](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5dd3193ae10b4656).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_get_disabled](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)

- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L25634)

  Получить уровень языка таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L25634):**

  ```lm2
  document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-470)

  Источник: [stylesheet.c:463](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L463) · [stylesheet.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_9715894bede9ee21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_get_language_level](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)

- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L25577)

  Получить заголовок, связанный с таблицей стилей

  **Результат:** CSS_Ok в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L25577):**

  ```lm2
  document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-505)

  Источник: [stylesheet.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L498) · [stylesheet.h:154](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_48c7077751189a02).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_get_title](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)

- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L25590)

  Получите URL, связанный с таблицей стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L25590):**

  ```lm2
  document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-488)

  Источник: [stylesheet.c:481](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L481) · [stylesheet.h:153](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_dcd5aaa34bbe30e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_get_url](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)

- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L25695)

  Получить следующий ожидающий импорт для родительской таблицы стилей.

  **Результат:** CSS_OK в случае успеха, CSS_INVALID, если не осталось ожидающих импорта

  Клиент должен разрешить абсолютный URL импортированной таблицы стилей, используя родительский URL в качестве основы. Затем он должен получить импортированную таблицу стилей и полностью проанализировать ее, включая выборку любых таблиц стилей, которые он может импортировать. Полученный лист затем необходимо зарегистрировать у родителя с помощью css_stylesheet_register_import().

  Затем клиент должен снова вызвать эту function, чтобы определить, есть ли дальнейшие импорты для родительской таблицы стилей, и, если да, обработать их, как описано выше.

  Если клиент не может получить импортированную таблицу стилей, он должен зарегистрировать на ее месте пустую таблицу стилей с родительским элементом.

  **Форма вызова [`css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L25695):**

  ```lm2
  document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-400)

  Источник: [stylesheet.c:378](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L378) · [stylesheet.h:146](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bfa6e43f326a21d8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_next_pending_import](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)

- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L25648)

  Определите, разрешен ли необычный синтаксический анализ в таблице стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L25648):**

  ```lm2
  document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-522)

  Источник: [stylesheet.c:515](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L515) · [stylesheet.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e9f2366b60474298).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_quirks_allowed](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)

- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L26049)

  Зарегистрируйте импортированную таблицу стилей с ее родителем

  **Результат:** CSS_OK в случае успеха, CSS_INVALID, если нет незавершенных импортов, в противном случае соответствующая ошибка.

  Право собственности на импортированную таблицу стилей сохраняется за клиентом.

  **Форма вызова [`css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L26049):**

  ```lm2
  document\css\libcss\css_stylesheet_register_import(input_parent input_child)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-437)

  Источник: [stylesheet.c:426](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L426) · [stylesheet.h:148](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2b5c74fa3e4286fb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_register_import](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)

- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L25620)

  Установить отключенное состояние таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L25620):**

  ```lm2
  document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-574)

  Источник: [stylesheet.c:567](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L567) · [stylesheet.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_9c46cefc8d04c715).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_set_disabled](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)

- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L25709)

  Определить резидентный размер таблицы стилей в memory

  **Результат:** CSS_OK об успехе.

  **Форма вызова [`css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L25709):**

  ```lm2
  document\css\libcss\css_stylesheet_size(input_sheet input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-596)

  Источник: [stylesheet.c:586](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L586) · [stylesheet.h:161](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_722bc72dad943bde).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_size](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)

- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L25674)

  Определите, использовался ли необычный синтаксический анализ в таблице стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L25674):**

  ```lm2
  document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stylesheet.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=ru#line-540)

  Источник: [stylesheet.c:533](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L533) · [stylesheet.h:156](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8643f22bc690e4db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_stylesheet_used_quirks](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)

<a id="purpose-selection"></a>
## Выбор и каскад стилей

После выбора стиля computed-методы читают вычисленные свойства: размеры, размещение, цвета и текст. Результаты наследования и композиции стилей обрабатываются отдельно от разбора CSS.

### Размещение и размеры

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `root` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx`, `available_px`, `px_out` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L25719)

  **Форма вызова [`css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L25719):**

  ```lm2
  document\css\libcss\css_computed_align_content(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1200)

  Источник: [computed.h:496](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c9b9ba8bac8023fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_align_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L25724)

  **Форма вызова [`css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L25724):**

  ```lm2
  document\css\libcss\css_computed_align_items(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1205)

  Источник: [computed.h:499](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a8fde3542ff7b2c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_align_items](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L25729)

  **Форма вызова [`css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L25729):**

  ```lm2
  document\css\libcss\css_computed_align_self(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1210)

  Источник: [computed.h:502](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c6be7d348fd6cbec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_align_self](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L25172)

  **Форма вызова [`css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L25172):**

  ```lm2
  document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-965)

  Источник: [computed.h:380](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0c042d9d479727f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_background_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L24808)

  **Форма вызова [`css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L24808):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-659)

  Источник: [computed.h:219](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b268fa4c85a36298).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_bottom_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L25744)

  **Форма вызова [`css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L25744):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1123)

  Источник: [computed.h:449](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ff7c95481ed2e994).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_bottom_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L24921)

  **Форма вызова [`css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L24921):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-436)

  Источник: [computed.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3d86e28379dbba51).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_bottom_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L25749)

  **Форма вызова [`css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L25749):**

  ```lm2
  document\css\libcss\css_computed_border_collapse(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-729)

  Источник: [computed.h:265](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f1ab169b2c491612).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_collapse](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L24814)

  **Форма вызова [`css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L24814):**

  ```lm2
  document\css\libcss\css_computed_border_left_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-665)

  Источник: [computed.h:223](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bd9814eeea6c655a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_left_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L25754)

  **Форма вызова [`css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L25754):**

  ```lm2
  document\css\libcss\css_computed_border_left_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1128)

  Источник: [computed.h:452](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7c4b48a30bf906b8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_left_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L24928)

  **Форма вызова [`css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L24928):**

  ```lm2
  document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-442)

  Источник: [computed.h:175](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7686248e1008f84b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_left_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L24820)

  **Форма вызова [`css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L24820):**

  ```lm2
  document\css\libcss\css_computed_border_right_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-653)

  Источник: [computed.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3de720b500d46295).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_right_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L25759)

  **Форма вызова [`css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L25759):**

  ```lm2
  document\css\libcss\css_computed_border_right_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1118)

  Источник: [computed.h:446](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e5a624529e0d35da).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_right_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L24935)

  **Форма вызова [`css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L24935):**

  ```lm2
  document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-430)

  Источник: [computed.h:167](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_87179eb7351cd6b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_right_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L25181)

  **Форма вызова [`css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L25181):**

  ```lm2
  document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-364)

  Источник: [computed.h:126](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8614575738748f5b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L24826)

  **Форма вызова [`css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L24826):**

  ```lm2
  document\css\libcss\css_computed_border_top_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-647)

  Источник: [computed.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_907c27bafcd5e22a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_top_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L25764)

  **Форма вызова [`css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L25764):**

  ```lm2
  document\css\libcss\css_computed_border_top_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1113)

  Источник: [computed.h:443](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fb978c63ada390a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_top_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L24942)

  **Форма вызова [`css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L24942):**

  ```lm2
  document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-424)

  Источник: [computed.h:163](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d9c0a2fd9a8f56e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_border_top_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L24949)

  **Форма вызова [`css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L24949):**

  ```lm2
  document\css\libcss\css_computed_bottom(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-560)

  Источник: [computed.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4b8122c60dbd7531).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L25769)

  **Форма вызова [`css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L25769):**

  ```lm2
  document\css\libcss\css_computed_box_sizing(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-671)

  Источник: [computed.h:227](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3ba6ba5a12f344b9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_box_sizing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L25794)

  **Форма вызова [`css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L25794):**

  ```lm2
  document\css\libcss\css_computed_clear(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-887)

  Источник: [computed.h:330](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bcdcad5b71b006f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_clear](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L25193)

  **Форма вызова [`css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L25193):**

  ```lm2
  document\css\libcss\css_computed_column_count(input_style input_column_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-987)

  Источник: [computed.h:394](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_555951df40efa7cf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_column_count](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L25799)

  **Форма вызова [`css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L25799):**

  ```lm2
  document\css\libcss\css_computed_column_fill(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-993)

  Источник: [computed.h:398](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7925b92ceb40ab97).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_column_fill](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L24956)

  **Форма вызова [`css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L24956):**

  ```lm2
  document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-998)

  Источник: [computed.h:401](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_39044cf8c064c97d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_column_gap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L24838)

  **Форма вызова [`css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L24838):**

  ```lm2
  document\css\libcss\css_computed_column_rule_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1010)

  Источник: [computed.h:405](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_37b6a1339cb0672d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_column_rule_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L25804)

  **Форма вызова [`css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L25804):**

  ```lm2
  document\css\libcss\css_computed_column_rule_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1022)

  Источник: [computed.h:409](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cf069582bf9726bf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_column_rule_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L24963)

  **Форма вызова [`css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L24963):**

  ```lm2
  document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1027)

  Источник: [computed.h:412](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_51bbe120cad17832).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_column_rule_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L25809)

  **Форма вызова [`css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L25809):**

  ```lm2
  document\css\libcss\css_computed_column_span(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1041)

  Источник: [computed.h:416](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_929e9fa2233bf63e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_column_span](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L24970)

  **Форма вызова [`css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L24970):**

  ```lm2
  document\css\libcss\css_computed_column_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1046)

  Источник: [computed.h:419](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bd4f832aa4197d4c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_column_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L24734)

  **Форма вызова [`css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L24734):**

  ```lm2
  document\css\libcss\css_computed_display(input_style input_root)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1052)

  Источник: [computed.h:427](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f2e12e301a92e3fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_display](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L25819)

  **Форма вызова [`css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L25819):**

  ```lm2
  document\css\libcss\css_computed_display_static(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1092)

  Источник: [computed.h:430](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2d28df76be62e36d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_display_static](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L24977)

  **Форма вызова [`css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L24977):**

  ```lm2
  document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1215)

  Источник: [computed.h:505](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0a51c432d9732be4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_flex_basis](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L25829)

  **Форма вызова [`css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L25829):**

  ```lm2
  document\css\libcss\css_computed_flex_direction(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1221)

  Источник: [computed.h:510](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ec9c11a060b2f9f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_flex_direction](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L24879)

  **Форма вызова [`css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L24879):**

  ```lm2
  document\css\libcss\css_computed_flex_grow(input_style input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1226)

  Источник: [computed.h:513](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_6b451636e7a028d7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_flex_grow](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L24885)

  **Форма вызова [`css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L24885):**

  ```lm2
  document\css\libcss\css_computed_flex_shrink(input_style input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1232)

  Источник: [computed.h:517](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d88d157253acfde2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_flex_shrink](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L25834)

  **Форма вызова [`css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L25834):**

  ```lm2
  document\css\libcss\css_computed_flex_wrap(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1238)

  Источник: [computed.h:521](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_180e044cf9db5661).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_flex_wrap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L25839)

  **Форма вызова [`css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L25839):**

  ```lm2
  document\css\libcss\css_computed_float(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-826)

  Источник: [computed.h:310](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2f2045241c1ad7c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_float](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L24991)

  **Форма вызова [`css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L24991):**

  ```lm2
  document\css\libcss\css_computed_height(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-676)

  Источник: [computed.h:230](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2d601333ca5cdb21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L25859)

  **Форма вызова [`css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L25859):**

  ```lm2
  document\css\libcss\css_computed_justify_content(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1243)

  Источник: [computed.h:524](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b34dc0eb3875bba6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_justify_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L24998)

  **Форма вызова [`css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L24998):**

  ```lm2
  document\css\libcss\css_computed_left(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-598)

  Источник: [computed.h:207](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0e15381201183947).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L25014)

  **Форма вызова [`css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L25014):**

  ```lm2
  document\css\libcss\css_computed_line_height(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-682)

  Источник: [computed.h:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d4c1d50bbda43084).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_line_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L25864)

  **Форма вызова [`css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L25864):**

  ```lm2
  document\css\libcss\css_computed_list_style_position(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1163)

  Источник: [computed.h:473](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3feeb693ea11d685).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_list_style_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L25021)

  **Форма вызова [`css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L25021):**

  ```lm2
  document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-712)

  Источник: [computed.h:254](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d850f76876251c6f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_margin_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L25028)

  **Форма вызова [`css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L25028):**

  ```lm2
  document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-718)

  Источник: [computed.h:258](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_11bf1fa480f71350).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_margin_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L25035)

  **Форма вызова [`css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L25035):**

  ```lm2
  document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-706)

  Источник: [computed.h:250](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_427ee470c36d7a2b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_margin_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L25042)

  **Форма вызова [`css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L25042):**

  ```lm2
  document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-700)

  Источник: [computed.h:246](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d80a55932e4195f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_margin_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L25049)

  **Форма вызова [`css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L25049):**

  ```lm2
  document\css\libcss\css_computed_max_height(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-744)

  Источник: [computed.h:274](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_251e5b2d31c3aa2d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_max_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L25056)

  **Форма вызова [`css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L25056):**

  ```lm2
  document\css\libcss\css_computed_max_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-750)

  Источник: [computed.h:278](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_21467ef9da445572).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_max_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L25063)

  **Форма вызова [`css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L25063):**

  ```lm2
  document\css\libcss\css_computed_min_height(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-844)

  Источник: [computed.h:319](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_86b67ba2c7176de2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_min_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L25070)

  **Форма вызова [`css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L25070):**

  ```lm2
  document\css\libcss\css_computed_min_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-863)

  Источник: [computed.h:323](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_56d680a3572bfb45).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_min_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L25204)

  **Форма вызова [`css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L25204):**

  ```lm2
  document\css\libcss\css_computed_order(input_style input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1248)

  Источник: [computed.h:527](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2149a281cbf7803f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_order](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L25077)

  **Форма вызова [`css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L25077):**

  ```lm2
  document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-351)

  Источник: [computed.h:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_51fa364151477df3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_outline_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L25879)

  **Форма вызова [`css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L25879):**

  ```lm2
  document\css\libcss\css_computed_overflow_x(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-916)

  Источник: [computed.h:349](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_14a1395eb7095fc1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_overflow_x](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L25884)

  **Форма вызова [`css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L25884):**

  ```lm2
  document\css\libcss\css_computed_overflow_y(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-921)

  Источник: [computed.h:352](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4d00ac3da1001fdf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_overflow_y](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L25084)

  **Форма вызова [`css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L25084):**

  ```lm2
  document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-904)

  Источник: [computed.h:341](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ea28883186608fb6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_padding_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L25091)

  **Форма вызова [`css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L25091):**

  ```lm2
  document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-910)

  Источник: [computed.h:345](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_157eff0bf3c8a666).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_padding_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L25098)

  **Форма вызова [`css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L25098):**

  ```lm2
  document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-898)

  Источник: [computed.h:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a47d359787ba5b78).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_padding_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L25105)

  **Форма вызова [`css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L25105):**

  ```lm2
  document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-892)

  Источник: [computed.h:333](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5b0c98a5cfe15718).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_padding_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L25904)

  **Форма вызова [`css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L25904):**

  ```lm2
  document\css\libcss\css_computed_position(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-926)

  Источник: [computed.h:355](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3608aea2c7af298e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L25112)

  **Форма вызова [`css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L25112):**

  ```lm2
  document\css\libcss\css_computed_right(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-511)

  Источник: [computed.h:199](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0d0092a1c6adbca3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L25914)

  **Форма вызова [`css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L25914):**

  ```lm2
  document\css\libcss\css_computed_text_align(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1168)

  Источник: [computed.h:476](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_89fa87ae5ebce5b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_text_align](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L25133)

  **Форма вызова [`css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L25133):**

  ```lm2
  document\css\libcss\css_computed_top(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-472)

  Источник: [computed.h:195](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_853c7b6b9ea19a1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L25140)

  **Форма вызова [`css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L25140):**

  ```lm2
  document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-412)

  Источник: [computed.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cc009cefda557394).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_vertical_align](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L25147)

  **Форма вызова [`css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L25147):**

  ```lm2
  document\css\libcss\css_computed_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-807)

  Источник: [computed.h:304](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_596a5dc5062839e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L24790)

  Получите значение свойства ширины в пикселях устройства.

  **Результат:** CSS_WIDTH_SET или CSS_WIDTH_AUTO.

  **Форма вызова [`css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L24790):**

  ```lm2
  document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-756)

  Источник: [computed.h:282](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L282) · [computed.h:298](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e0caeb8b00940f70).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_width_px](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)

### Фон, границы и видимость

| Аргументы | Назначение и использование |
| --- | --- |
| `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `color`, `opacity`, `z_index` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L25734)

  **Форма вызова [`css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L25734):**

  ```lm2
  document\css\libcss\css_computed_background_attachment(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-724)

  Источник: [computed.h:262](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ff8701bf1d5f9499).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_background_attachment](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L24802)

  **Форма вызова [`css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L24802):**

  ```lm2
  document\css\libcss\css_computed_background_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-688)

  Источник: [computed.h:238](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5f8197c9547d4fe0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_background_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L25279)

  **Форма вызова [`css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L25279):**

  ```lm2
  document\css\libcss\css_computed_background_image(input_style input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-448)

  Источник: [computed.h:179](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1d46a1f8f2615577).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_background_image](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L25739)

  **Форма вызова [`css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L25739):**

  ```lm2
  document\css\libcss\css_computed_background_repeat(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-882)

  Источник: [computed.h:327](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_6f14260b77dd80e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_background_repeat](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L24832)

  **Форма вызова [`css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L24832):**

  ```lm2
  document\css\libcss\css_computed_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-454)

  Источник: [computed.h:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_077db7f2875e6d82).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L24868)

  **Форма вызова [`css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L24868):**

  ```lm2
  document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-937)

  Источник: [computed.h:362](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_706627dc2811a6e4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_fill_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L24896)

  **Форма вызова [`css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L24896):**

  ```lm2
  document\css\libcss\css_computed_opacity(input_style input_opacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-931)

  Источник: [computed.h:358](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_73b45efb3af53c48).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L24844)

  **Форма вызова [`css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L24844):**

  ```lm2
  document\css\libcss\css_computed_outline_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-345)

  Источник: [computed.h:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_03bd466568cbad08).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_outline_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L25874)

  **Форма вызова [`css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L25874):**

  ```lm2
  document\css\libcss\css_computed_outline_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1143)

  Источник: [computed.h:461](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f4337afff33c482a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_outline_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L24907)

  **Форма вызова [`css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L24907):**

  ```lm2
  document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-943)

  Источник: [computed.h:366](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_132ec53bd8cd6762).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_stroke_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L25934)

  **Форма вызова [`css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L25934):**

  ```lm2
  document\css\libcss\css_computed_visibility(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1158)

  Источник: [computed.h:470](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_98aec801991de0e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_visibility](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L25237)

  **Форма вызова [`css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L25237):**

  ```lm2
  document\css\libcss\css_computed_z_index(input_style input_z_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-694)

  Источник: [computed.h:242](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_baf343d3301bd45c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_z_index](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

### Шрифт и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `names` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `result`, `results`, `media` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L25297)

  **Форма вызова [`css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L25297):**

  ```lm2
  document\css\libcss\css_computed_font_family(input_style input_names)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1107)

  Источник: [computed.h:439](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8fbe70a866e2a503).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_font_family](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L24984)

  **Форма вызова [`css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L24984):**

  ```lm2
  document\css\libcss\css_computed_font_size(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-418)

  Источник: [computed.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e0ecc82770deb999).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_font_size](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L25844)

  **Форма вызова [`css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L25844):**

  ```lm2
  document\css\libcss\css_computed_font_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-839)

  Источник: [computed.h:316](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d5f03bac5f2ed943).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_font_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L25849)

  **Форма вызова [`css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L25849):**

  ```lm2
  document\css\libcss\css_computed_font_variant(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1097)

  Источник: [computed.h:433](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ed42d0741c6d2334).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_font_variant](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25854)

  **Форма вызова [`css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25854):**

  ```lm2
  document\css\libcss\css_computed_font_weight(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1133)

  Источник: [computed.h:455](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cfd99f8008d17782).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_font_weight](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L25007)

  **************************************************************************** Средства доступа к свойствам * *************************************************************************

  **Форма вызова [`css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L25007):**

  ```lm2
  document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-339)

  Источник: [computed.c:334](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L334) · [computed.h:111](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_978188605ba42988).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_letter_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L115)

- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L25919)

  **Форма вызова [`css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L25919):**

  ```lm2
  document\css\libcss\css_computed_text_decoration(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1102)

  Источник: [computed.h:436](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8b6397b6cfb44710).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_text_decoration](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L25126)

  **Форма вызова [`css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L25126):**

  ```lm2
  document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-954)

  Источник: [computed.h:373](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_16ed1c995a3faf6f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_text_indent](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L25924)

  **Форма вызова [`css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L25924):**

  ```lm2
  document\css\libcss\css_computed_text_transform(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-949)

  Источник: [computed.h:370](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5b10913bf6b5f5a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_text_transform](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L25939)

  **Форма вызова [`css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L25939):**

  ```lm2
  document\css\libcss\css_computed_white_space(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-960)

  Источник: [computed.h:377](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bc15e74a25dbe04c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_white_space](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L25154)

  **Форма вызова [`css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L25154):**

  ```lm2
  document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-371)

  Источник: [computed.h:131](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_45aac5a3de0e3522).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_word_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L25944)

  **Форма вызова [`css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L25944):**

  ```lm2
  document\css\libcss\css_computed_writing_mode(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-377)

  Источник: [computed.h:313](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2075d58ced58983f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_writing_mode](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L25441)

  Поиск context выбора для определенных гарнитур шрифтов

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L25441):**

  ```lm2
  document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1567)

  Источник: [select.c:1557](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1557) · [select.h:228](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4d55caf1b0213847).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_font_faces](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)

- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26022)

  Уничтожить набор результатов шрифта

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26022):**

  ```lm2
  document\css\libcss\css_select_font_faces_results_destroy(input_results)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1676)

  Источник: [select.c:1670](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1670) · [select.h:233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a40eaf1db7860b35).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_font_faces_results_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)

### Выбор, композиция и другие свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `value`, `rect`, `content` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L25774)

  **Форма вызова [`css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L25774):**

  ```lm2
  document\css\libcss\css_computed_break_after(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-972)

  Источник: [computed.h:385](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_939a37f458ac393b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_break_after](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L25779)

  **Форма вызова [`css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L25779):**

  ```lm2
  document\css\libcss\css_computed_break_before(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-977)

  Источник: [computed.h:388](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e3a8cdddc8394cea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_break_before](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25784)

  **Форма вызова [`css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25784):**

  ```lm2
  document\css\libcss\css_computed_break_inside(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-982)

  Источник: [computed.h:391](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b7198fe807ac25b6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_break_inside](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L25789)

  **Форма вызова [`css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L25789):**

  ```lm2
  document\css\libcss\css_computed_caption_side(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-734)

  Источник: [computed.h:268](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2626f68cec4561a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_caption_side](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L24856)

  **Форма вызова [`css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L24856):**

  ```lm2
  document\css\libcss\css_computed_clip(input_style input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-400)

  Источник: [computed.h:147](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_45910c35c48ad55a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_clip](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L25249)

  **Форма вызова [`css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L25249):**

  ```lm2
  document\css\libcss\css_computed_content(input_style input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-406)

  Источник: [computed.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a11fe91bde69df2b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L25261)

  **Форма вызова [`css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L25261):**

  ```lm2
  document\css\libcss\css_computed_counter_increment(input_style input_counters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-382)

  Источник: [computed.h:135](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3949bd2169abdc6a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_counter_increment](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L25267)

  **Форма вызова [`css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L25267):**

  ```lm2
  document\css\libcss\css_computed_counter_reset(input_style input_counters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-388)

  Источник: [computed.h:139](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e473c445e6b32615).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_counter_reset](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L25319)

  **Форма вызова [`css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L25319):**

  ```lm2
  document\css\libcss\css_computed_cursor(input_style input_urls)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-394)

  Источник: [computed.h:143](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1555b9cfa5e0d0bc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_cursor](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L25814)

  **Форма вызова [`css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L25814):**

  ```lm2
  document\css\libcss\css_computed_direction(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-739)

  Источник: [computed.h:271](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f0c2dc39f3745dc3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_direction](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L25824)

  **Форма вызова [`css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L25824):**

  ```lm2
  document\css\libcss\css_computed_empty_cells(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-821)

  Источник: [computed.h:307](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b4efa8165fab9328).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_empty_cells](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L24722)

  Форматирование значения в текстовую string, управляемую стилем списка.

  **Результат:** CSS_OK об успехе и buffer и format_length обновлены.

  **Форма вызова [`css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L24722):**

  ```lm2
  document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [format_list_style.c:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=ru#line-1192)

  Источник: [format_list_style.c:1191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/format_list_style.c#L1191) · [computed.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e25444f6455746ef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_format_list_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L104)

- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L25285)

  **Форма вызова [`css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L25285):**

  ```lm2
  document\css\libcss\css_computed_list_style_image(input_style input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-460)

  Источник: [computed.h:187](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7b19aecef074f4ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_list_style_image](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L25869)

  **Форма вызова [`css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L25869):**

  ```lm2
  document\css\libcss\css_computed_list_style_type(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1138)

  Источник: [computed.h:458](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5acda1e1e09c6338).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_list_style_type](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L25215)

  **Форма вызова [`css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L25215):**

  ```lm2
  document\css\libcss\css_computed_orphans(input_style input_orphans)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1188)

  Источник: [computed.h:488](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d524ffb05f9a8af6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_orphans](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L25889)

  **Форма вызова [`css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L25889):**

  ```lm2
  document\css\libcss\css_computed_page_break_after(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1173)

  Источник: [computed.h:479](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e373f21ebf9cd16c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_page_break_after](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L25894)

  **Форма вызова [`css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L25894):**

  ```lm2
  document\css\libcss\css_computed_page_break_before(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1178)

  Источник: [computed.h:482](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_daecb92acb9cc04b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_page_break_before](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25899)

  **Форма вызова [`css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L25899):**

  ```lm2
  document\css\libcss\css_computed_page_break_inside(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1183)

  Источник: [computed.h:485](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_85d1ac9ba3169d73).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_page_break_inside](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L25308)

  **Форма вызова [`css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L25308):**

  ```lm2
  document\css\libcss\css_computed_quotes(input_style input_quotes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-466)

  Источник: [computed.h:191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_168e069844c55cc9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_quotes](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L25119)

  **Форма вызова [`css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L25119):**

  ```lm2
  document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1004)

  Источник: [computed.h:423](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_77daa26727cc4206).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_row_gap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L24701)

  Составьте два вычисляемых стиля

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L24701):**

  ```lm2
  document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-296)

  Источник: [computed.c:283](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L283) · [computed.h:82](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3ea89517dc21e917).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_style_compose](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)

- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L25998)

  Уничтожить вычисленный стиль

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L25998):**

  ```lm2
  document\css\libcss\css_computed_style_destroy(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-107)

  Источник: [computed.c:101](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L101) · [computed.h:80](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e1188fc0ff751cdc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_style_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)

- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L25909)

  **Форма вызова [`css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L25909):**

  ```lm2
  document\css\libcss\css_computed_table_layout(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1148)

  Источник: [computed.h:464](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_441e9ecffe40cfe9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_table_layout](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L25929)

  **Форма вызова [`css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L25929):**

  ```lm2
  document\css\libcss\css_computed_unicode_bidi(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1153)

  Источник: [computed.h:467](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cccaefa3af2bbf9c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_unicode_bidi](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L25226)

  **Форма вызова [`css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L25226):**

  ```lm2
  document\css\libcss\css_computed_widows(input_style input_widows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [computed.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=ru#line-1194)

  Источник: [computed.h:492](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_637bcd8095608069).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_computed_widows](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L25563)

  Обработка libcss_node_data при изменении/удалении DOM.

  **Результат:** CSS_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L25563):**

  ```lm2
  document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-184)

  Источник: [select.c:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L183) · [select.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1a90a59527bc0641).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_libcss_node_data_handler](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L198)

- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L26079)

  Создайте context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L26079):**

  ```lm2
  document\css\libcss\css_select_ctx_create(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-240)

  Источник: [select.c:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L234) · [select.h:202](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_515eca50da17d0ac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_ctx_create](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)

- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L26010)

  Уничтожить context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L26010):**

  ```lm2
  document\css\libcss\css_select_ctx_destroy(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-276)

  Источник: [select.c:270](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L270) · [select.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_162b0915aa5af4bf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_ctx_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)

- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L25511)

  Получите стиль по умолчанию, например. для анонимного блока подразумеваемого элемента

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L25511):**

  ```lm2
  document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-507)

  Источник: [select.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L498) · [select.h:218](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_df18c02f84a02de1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_default_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)

- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26034)

  Уничтожить набор результатов выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L26034):**

  ```lm2
  document\css\libcss\css_select_results_destroy(input_results)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1540)

  Источник: [select.c:1534](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1534) · [select.h:226](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8d24c22db59b6570).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_results_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)

- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L25421)

  Выберите стиль для данного узла

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  При вычислении стиля не делается никаких ссылок на стиль родительского узла. Таким образом, полученный вычисленный стиль не готов к немедленному использованию, поскольку некоторые свойства могут быть помечены как унаследованные.
  Используйте css_computed_style_compose(), чтобы получить полностью вычисленный стиль.

  Этот двухэтапный подход к вычислению стиля позволяет клиенту сохранять частично вычисленный стиль и эффективно обновлять полностью вычисленный стиль узла при изменении макета.

  **Форма вызова [`css_select_style`](../../docs/core_catalog/bindings/document.lm2#L25421):**

  ```lm2
  document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [select.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=ru#line-1255)

  Источник: [select.c:1233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1233) · [select.h:221](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0675c075dbb701ff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss: css_select_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)

<a id="purpose-properties"></a>
## Свойства и значения

Font face описывает семейство шрифта и доступные источники. Преобразования единиц связывают CSS-значения с размером на устройстве, сохраняя нужные параметры масштаба.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `device_dpi`, `css_pixels`, `device_pixels` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | Font face и его источники: index выбирает источник, location возвращает его адрес, font_family — имя семейства. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L25347)

  Получите количество потенциальных местоположений источников для шрифта.

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L25347):**

  ```lm2
  document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [font_face.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-152)

  Источник: [font_face.c:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L144) · [font_face.h:60](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fd7a9b136d1567cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L25956)

  Получите стиль шрифта для шрифта-face.

  **Результат:** Стиль, как css_font_style_e

  **Форма вызова [`css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L25956):**

  ```lm2
  document\css\libcss\css_font_face_font_style(input_font_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [font_face.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-128)

  Источник: [font_face.c:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L122) · [font_face.h:72](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_724490157bf9407c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25963)

  Получите вес шрифта для шрифта-face.

  **Результат:** Стиль, как css_font_weight_e

  **Форма вызова [`css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L25963):**

  ```lm2
  document\css\libcss\css_font_face_font_weight(input_font_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [font_face.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-139)

  Источник: [font_face.c:133](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L133) · [font_face.h:73](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_da5eb3a56742f09f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L25333)

  Получить имя семейства шрифтов шрифта

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L25333):**

  ```lm2
  document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [font_face.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-111)

  Источник: [font_face.c:103](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L103) · [font_face.h:56](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1371fe5a009f8cf8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L25377)

  Получить определенное местоположение источника из шрифта

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L25377):**

  ```lm2
  document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [font_face.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-171)

  Источник: [font_face.c:162](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L162) · [font_face.h:62](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fc871ceb124df683).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L25975)

  Получите format шрифта для источника Font-face.

  **Результат:** format, если он указан

  **Форма вызова [`css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L25975):**

  ```lm2
  document\css\libcss\css_font_face_src_format(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [font_face.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-223)

  Источник: [font_face.c:217](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L217) · [font_face.h:70](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3972ad1227ba508b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L25361)

  Получите местоположение источника шрифта-face.

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L25361):**

  ```lm2
  document\css\libcss\css_font_face_src_get_location(input_src input_location)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [font_face.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-194)

  Источник: [font_face.c:182](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L182) · [font_face.h:65](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a9810ee4e1dd79d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L25986)

  Получите type местоположения для источника шрифта-face.

  **Результат:** type местоположения

  **Форма вызова [`css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L25986):**

  ```lm2
  document\css\libcss\css_font_face_src_location_type(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [font_face.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=ru#line-211)

  Источник: [font_face.c:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L205) · [font_face.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b31beab700c08902).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L24347)

  Преобразование пикселей CSS в физические пиксели.

  **Результат:** Длина в пикселях устройства.

  **Форма вызова [`css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L24347):**

  ```lm2
  document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [unit.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-85)

  Источник: [unit.h:78](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L78) · [unit.h:85](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d0b443b616874540).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L24360)

  Преобразуйте пиксели устройства в пиксели CSS.

  **Результат:** Длина в CSS-пикселях.

  **Форма вызова [`css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L24360):**

  ```lm2
  document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [unit.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=ru#line-99)

  Источник: [unit.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L92) · [unit.h:99](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c3a1d57d79f9b47b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L24752)

  Преобразуйте длину в точки (pt).

  **Результат:** Длина в пунктах.

  **Форма вызова [`css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L24752):**

  ```lm2
  document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [unit.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-119)

  Источник: [unit.c:118](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L118) · [unit.h:106](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f95ceeafdd355ee3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L24762)

  Преобразуйте длину в пиксели CSS.

  **Результат:** Длина в пикселях CSS.

  **Форма вызова [`css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L24762):**

  ```lm2
  document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [unit.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-338)

  Источник: [unit.c:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L337) · [unit.h:121](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e74ac8ef874528e5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L24772)

  Преобразуйте длину в пиксели устройства.

  **Результат:** Длина в пикселях устройства.

  **Форма вызова [`css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L24772):**

  ```lm2
  document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [unit.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=ru#line-358)

  Источник: [unit.c:357](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L357) · [unit.h:136](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_56f39ee9b76e6ffc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

<a id="purpose-resources"></a>
## Контексты и ресурсы

Числа libcss представлены с фиксированной точкой. Преобразование из целого или float создаёт это представление, а арифметические операции сохраняют его масштаб.

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Операнды арифметики с фиксированной точкой или значение преобразования. Error передают функции получения текста ошибки CSS. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L24371)

  **Форма вызова [`css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L24371):**

  ```lm2
  document\css\libcss\css_add_fixed(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fpmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-29)

  Источник: [fpmath.h:29](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_315cb96c839b6e83).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L24377)

  **Форма вызова [`css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L24377):**

  ```lm2
  document\css\libcss\css_divide_fixed(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fpmath.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-55)

  Источник: [fpmath.h:55](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_baa366239306685c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L24541)

  Преобразование значения ошибки libcss в string

  **Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

  **Форма вызова [`css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L24541):**

  ```lm2
  document\css\libcss\css_error_to_string(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

  Источник: [errors.c:12](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/utils/errors.c#L12) · [errors.h:32](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2565fef9f27072d1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24469)

  **Форма вызова [`css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24469):**

  ```lm2
  document\css\libcss\css_float_to_fixed(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fpmath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-94)

  Источник: [fpmath.h:94](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_eb8f485296e358af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24479)

  **Форма вызова [`css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L24479):**

  ```lm2
  document\css\libcss\css_int_to_fixed(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fpmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-81)

  Источник: [fpmath.h:81](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d727ee68b3b0352c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L24383)

  **Форма вызова [`css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L24383):**

  ```lm2
  document\css\libcss\css_multiply_fixed(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fpmath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-68)

  Источник: [fpmath.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e27868817aafe0c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L24563)

  Округлите значение css_fixed до ближайшего целого числа.

  **Результат:** Значение округляется до целого числа.

  **Форма вызова [`css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L24563):**

  ```lm2
  document\css\libcss\css_round_fixed(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fpmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-165)

  Источник: [fpmath.h:157](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L157) · [fpmath.h:165](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a6202453d30e45bb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L24389)

  **Форма вызова [`css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L24389):**

  ```lm2
  document\css\libcss\css_subtract_fixed(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fpmath.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=ru#line-42)

  Источник: [fpmath.h:42](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_85192469cad7a517).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: CSS](https://ru.wikipedia.org/wiki/CSS) · [Репозиторий: libcss](https://github.com/netsurf-browser/libcss)

<a id="example-capi_d727ee68b3b0352c"></a>
### Шаблон вызова: `document\css\css_int_to_fixed`

Целое 2 преобразуется в значение 2048 с десятью дробными битами.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_int: a
        return: document\css\libcss\css_fixed
        run:
            return: document\css\css_int_to_fixed(a)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | `2` — Integer source value. |

Проверка ожидает нативный результат: `2048`.

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.
