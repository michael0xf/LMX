# Стили CSS

Стили CSS — библиотека LibCSS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\css`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibCSS | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L22563) | Разбор CSS и подбор стилей с представлением поддерживаемых числовых значений в формате с фиксированной точкой. |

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

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L23684)

  Добавить таблицу стилей в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L23684):**

  ```lm2
  document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:300](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L300) · [select.h:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_dc9481c01608de7d).

- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L23796)

  Подсчитайте количество листов верхнего уровня в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L23796):**

  ```lm2
  document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:421](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L421) · [select.h:214](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e44b4587256a2cb8).

- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L23734)

  Получить лист из context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L23734):**

  ```lm2
  document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:438](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L438) · [select.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_68e8cb54a596970c).

- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L23704)

  Вставка таблицы стилей в context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L23704):**

  ```lm2
  document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:320](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L320) · [select.h:208](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_af5f0b8f85d20410).

- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L23718)

  Удаление листа из context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L23718):**

  ```lm2
  document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:387](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L387) · [select.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_273e3251e86975fa).

- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L23875)

  Добавить исходные данные в таблицу стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L23875):**

  ```lm2
  document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:306](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L306) · [stylesheet.h:142](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c524fac499dafeeb).

- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L23646)

  Создать таблицу стилей

  **Результат:** CSS_OK при успехе, CSS_BADPARM при неверных parameter, CSS_NOMEM при нехватке memory

  **Форма вызова [`css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L23646):**

  ```lm2
  document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L119) · [stylesheet.h:138](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8d68065ab8641ff8).

- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L24038)

  Пометить, что были просмотрены последние данные таблицы стилей

  **Результат:** CSS_OK в случае успеха, CSS_IMPORTS_PENDING, если ожидается импорт, в противном случае соответствующая ошибка

  **Форма вызова [`css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L24038):**

  ```lm2
  document\css\libcss\css_stylesheet_data_done(input_sheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:326](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L326) · [stylesheet.h:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2b5b28013e80c753).

- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L24045)

  Уничтожить таблицу стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L24045):**

  ```lm2
  document\css\libcss\css_stylesheet_destroy(input_sheet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:249](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L249) · [stylesheet.h:140](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ea5c46202801267a).

- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L23902)

  Получить отключенный статус таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L23902):**

  ```lm2
  document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:550](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L550) · [stylesheet.h:158](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5dd3193ae10b4656).

- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L23929)

  Получить уровень языка таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L23929):**

  ```lm2
  document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:463](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L463) · [stylesheet.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_9715894bede9ee21).

- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L23846)

  Получить заголовок, связанный с таблицей стилей

  **Результат:** CSS_Ok в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L23846):**

  ```lm2
  document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L498) · [stylesheet.h:154](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_48c7077751189a02).

- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L23859)

  Получите URL, связанный с таблицей стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L23859):**

  ```lm2
  document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:481](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L481) · [stylesheet.h:153](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_dcd5aaa34bbe30e6).

- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L23950)

  Получить следующий ожидающий импорт для родительской таблицы стилей.

  **Результат:** CSS_OK в случае успеха, CSS_INVALID, если не осталось ожидающих импорта

  Клиент должен разрешить абсолютный URL импортированной таблицы стилей, используя родительский URL в качестве основы. Затем он должен получить импортированную таблицу стилей и полностью проанализировать ее, включая выборку любых таблиц стилей, которые он может импортировать. Полученный лист затем необходимо зарегистрировать у родителя с помощью css_stylesheet_register_import().

  Затем клиент должен снова вызвать эту function, чтобы определить, есть ли дальнейшие импорты для родительской таблицы стилей, и, если да, обработать их, как описано выше.

  Если клиент не может получить импортированную таблицу стилей, он должен зарегистрировать на ее месте пустую таблицу стилей с родительским элементом.

  **Форма вызова [`css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L23950):**

  ```lm2
  document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:378](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L378) · [stylesheet.h:146](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bfa6e43f326a21d8).

- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L23889)

  Определите, разрешен ли необычный синтаксический анализ в таблице стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L23889):**

  ```lm2
  document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:515](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L515) · [stylesheet.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e9f2366b60474298).

- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L24027)

  Зарегистрируйте импортированную таблицу стилей с ее родителем

  **Результат:** CSS_OK в случае успеха, CSS_INVALID, если нет незавершенных импортов, в противном случае соответствующая ошибка.

  Право собственности на импортированную таблицу стилей сохраняется за клиентом.

  **Форма вызова [`css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L24027):**

  ```lm2
  document\css\libcss\css_stylesheet_register_import(input_parent input_child)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:426](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L426) · [stylesheet.h:148](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2b5c74fa3e4286fb).

- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L23832)

  Установить отключенное состояние таблицы стилей

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L23832):**

  ```lm2
  document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:567](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L567) · [stylesheet.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_9c46cefc8d04c715).

- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L23964)

  Определить резидентный размер таблицы стилей в memory

  **Результат:** CSS_OK об успехе.

  **Форма вызова [`css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L23964):**

  ```lm2
  document\css\libcss\css_stylesheet_size(input_sheet input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:586](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L586) · [stylesheet.h:161](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_722bc72dad943bde).

- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L23915)

  Определите, использовался ли необычный синтаксический анализ в таблице стилей.

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L23915):**

  ```lm2
  document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stylesheet.c:533](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L533) · [stylesheet.h:156](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8643f22bc690e4db).

<a id="purpose-selection"></a>
## Выбор и каскад стилей

После выбора стиля computed-методы читают вычисленные свойства: размеры, размещение, цвета и текст. Результаты наследования и композиции стилей обрабатываются отдельно от разбора CSS.

### Размещение и размеры

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `root` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx`, `available_px`, `px_out` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L22595)

  **Форма вызова [`css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L22595):**

  ```lm2
  document\css\libcss\css_computed_align_content(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:496](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c9b9ba8bac8023fa).

- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L22600)

  **Форма вызова [`css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L22600):**

  ```lm2
  document\css\libcss\css_computed_align_items(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:499](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a8fde3542ff7b2c5).

- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L22605)

  **Форма вызова [`css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L22605):**

  ```lm2
  document\css\libcss\css_computed_align_self(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:502](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c6be7d348fd6cbec).

- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L23284)

  **Форма вызова [`css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L23284):**

  ```lm2
  document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:380](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0c042d9d479727f9).

- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L23413)

  **Форма вызова [`css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L23413):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:219](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b268fa4c85a36298).

- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L22620)

  **Форма вызова [`css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L22620):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:449](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ff7c95481ed2e994).

- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L23003)

  **Форма вызова [`css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L23003):**

  ```lm2
  document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3d86e28379dbba51).

- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L22625)

  **Форма вызова [`css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L22625):**

  ```lm2
  document\css\libcss\css_computed_border_collapse(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:265](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f1ab169b2c491612).

- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L23419)

  **Форма вызова [`css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L23419):**

  ```lm2
  document\css\libcss\css_computed_border_left_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:223](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bd9814eeea6c655a).

- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L22630)

  **Форма вызова [`css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L22630):**

  ```lm2
  document\css\libcss\css_computed_border_left_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:452](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7c4b48a30bf906b8).

- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L23010)

  **Форма вызова [`css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L23010):**

  ```lm2
  document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:175](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7686248e1008f84b).

- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L23425)

  **Форма вызова [`css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L23425):**

  ```lm2
  document\css\libcss\css_computed_border_right_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3de720b500d46295).

- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L22635)

  **Форма вызова [`css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L22635):**

  ```lm2
  document\css\libcss\css_computed_border_right_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:446](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e5a624529e0d35da).

- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L23017)

  **Форма вызова [`css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L23017):**

  ```lm2
  document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:167](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_87179eb7351cd6b1).

- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L23293)

  **Форма вызова [`css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L23293):**

  ```lm2
  document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:126](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8614575738748f5b).

- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L23431)

  **Форма вызова [`css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L23431):**

  ```lm2
  document\css\libcss\css_computed_border_top_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_907c27bafcd5e22a).

- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L22640)

  **Форма вызова [`css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L22640):**

  ```lm2
  document\css\libcss\css_computed_border_top_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:443](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fb978c63ada390a3).

- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L23024)

  **Форма вызова [`css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L23024):**

  ```lm2
  document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:163](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d9c0a2fd9a8f56e2).

- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L23031)

  **Форма вызова [`css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L23031):**

  ```lm2
  document\css\libcss\css_computed_bottom(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4b8122c60dbd7531).

- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L22645)

  **Форма вызова [`css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L22645):**

  ```lm2
  document\css\libcss\css_computed_box_sizing(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:227](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3ba6ba5a12f344b9).

- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L22670)

  **Форма вызова [`css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L22670):**

  ```lm2
  document\css\libcss\css_computed_clear(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:330](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bcdcad5b71b006f5).

- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L23512)

  **Форма вызова [`css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L23512):**

  ```lm2
  document\css\libcss\css_computed_column_count(input_style input_column_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:394](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_555951df40efa7cf).

- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L22675)

  **Форма вызова [`css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L22675):**

  ```lm2
  document\css\libcss\css_computed_column_fill(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:398](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7925b92ceb40ab97).

- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L23038)

  **Форма вызова [`css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L23038):**

  ```lm2
  document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:401](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_39044cf8c064c97d).

- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L23443)

  **Форма вызова [`css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L23443):**

  ```lm2
  document\css\libcss\css_computed_column_rule_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:405](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_37b6a1339cb0672d).

- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L22680)

  **Форма вызова [`css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L22680):**

  ```lm2
  document\css\libcss\css_computed_column_rule_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:409](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cf069582bf9726bf).

- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L23045)

  **Форма вызова [`css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L23045):**

  ```lm2
  document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:412](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_51bbe120cad17832).

- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L22685)

  **Форма вызова [`css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L22685):**

  ```lm2
  document\css\libcss\css_computed_column_span(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:416](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_929e9fa2233bf63e).

- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L23052)

  **Форма вызова [`css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L23052):**

  ```lm2
  document\css\libcss\css_computed_column_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:419](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bd4f832aa4197d4c).

- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L23395)

  **Форма вызова [`css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L23395):**

  ```lm2
  document\css\libcss\css_computed_display(input_style input_root)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:427](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f2e12e301a92e3fd).

- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L22695)

  **Форма вызова [`css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L22695):**

  ```lm2
  document\css\libcss\css_computed_display_static(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:430](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2d28df76be62e36d).

- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L23059)

  **Форма вызова [`css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L23059):**

  ```lm2
  document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:505](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0a51c432d9732be4).

- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L22705)

  **Форма вызова [`css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L22705):**

  ```lm2
  document\css\libcss\css_computed_flex_direction(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:510](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ec9c11a060b2f9f7).

- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L23472)

  **Форма вызова [`css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L23472):**

  ```lm2
  document\css\libcss\css_computed_flex_grow(input_style input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:513](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_6b451636e7a028d7).

- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L23478)

  **Форма вызова [`css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L23478):**

  ```lm2
  document\css\libcss\css_computed_flex_shrink(input_style input_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:517](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d88d157253acfde2).

- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L22710)

  **Форма вызова [`css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L22710):**

  ```lm2
  document\css\libcss\css_computed_flex_wrap(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:521](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_180e044cf9db5661).

- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L22715)

  **Форма вызова [`css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L22715):**

  ```lm2
  document\css\libcss\css_computed_float(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:310](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2f2045241c1ad7c0).

- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L23073)

  **Форма вызова [`css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L23073):**

  ```lm2
  document\css\libcss\css_computed_height(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:230](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2d601333ca5cdb21).

- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L22735)

  **Форма вызова [`css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L22735):**

  ```lm2
  document\css\libcss\css_computed_justify_content(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:524](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b34dc0eb3875bba6).

- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L23080)

  **Форма вызова [`css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L23080):**

  ```lm2
  document\css\libcss\css_computed_left(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:207](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0e15381201183947).

- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L23096)

  **Форма вызова [`css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L23096):**

  ```lm2
  document\css\libcss\css_computed_line_height(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d4c1d50bbda43084).

- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L22740)

  **Форма вызова [`css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L22740):**

  ```lm2
  document\css\libcss\css_computed_list_style_position(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:473](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3feeb693ea11d685).

- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L23103)

  **Форма вызова [`css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L23103):**

  ```lm2
  document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:254](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d850f76876251c6f).

- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L23110)

  **Форма вызова [`css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L23110):**

  ```lm2
  document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:258](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_11bf1fa480f71350).

- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L23117)

  **Форма вызова [`css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L23117):**

  ```lm2
  document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:250](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_427ee470c36d7a2b).

- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L23124)

  **Форма вызова [`css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L23124):**

  ```lm2
  document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:246](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d80a55932e4195f6).

- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L23131)

  **Форма вызова [`css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L23131):**

  ```lm2
  document\css\libcss\css_computed_max_height(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:274](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_251e5b2d31c3aa2d).

- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L23138)

  **Форма вызова [`css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L23138):**

  ```lm2
  document\css\libcss\css_computed_max_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:278](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_21467ef9da445572).

- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L23145)

  **Форма вызова [`css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L23145):**

  ```lm2
  document\css\libcss\css_computed_min_height(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:319](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_86b67ba2c7176de2).

- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L23152)

  **Форма вызова [`css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L23152):**

  ```lm2
  document\css\libcss\css_computed_min_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:323](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_56d680a3572bfb45).

- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L23523)

  **Форма вызова [`css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L23523):**

  ```lm2
  document\css\libcss\css_computed_order(input_style input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:527](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2149a281cbf7803f).

- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L23159)

  **Форма вызова [`css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L23159):**

  ```lm2
  document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_51fa364151477df3).

- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L22755)

  **Форма вызова [`css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L22755):**

  ```lm2
  document\css\libcss\css_computed_overflow_x(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:349](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_14a1395eb7095fc1).

- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L22760)

  **Форма вызова [`css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L22760):**

  ```lm2
  document\css\libcss\css_computed_overflow_y(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:352](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4d00ac3da1001fdf).

- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L23166)

  **Форма вызова [`css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L23166):**

  ```lm2
  document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:341](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ea28883186608fb6).

- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L23173)

  **Форма вызова [`css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L23173):**

  ```lm2
  document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:345](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_157eff0bf3c8a666).

- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L23180)

  **Форма вызова [`css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L23180):**

  ```lm2
  document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a47d359787ba5b78).

- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L23187)

  **Форма вызова [`css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L23187):**

  ```lm2
  document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:333](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5b0c98a5cfe15718).

- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L22780)

  **Форма вызова [`css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L22780):**

  ```lm2
  document\css\libcss\css_computed_position(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:355](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3608aea2c7af298e).

- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L23194)

  **Форма вызова [`css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L23194):**

  ```lm2
  document\css\libcss\css_computed_right(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:199](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0d0092a1c6adbca3).

- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L22790)

  **Форма вызова [`css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L22790):**

  ```lm2
  document\css\libcss\css_computed_text_align(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:476](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_89fa87ae5ebce5b1).

- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L23215)

  **Форма вызова [`css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L23215):**

  ```lm2
  document\css\libcss\css_computed_top(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:195](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_853c7b6b9ea19a1f).

- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L23222)

  **Форма вызова [`css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L23222):**

  ```lm2
  document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cc009cefda557394).

- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L23229)

  **Форма вызова [`css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L23229):**

  ```lm2
  document\css\libcss\css_computed_width(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:304](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_596a5dc5062839e0).

- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L22968)

  Получите значение свойства ширины в пикселях устройства.

  **Результат:** CSS_WIDTH_SET или CSS_WIDTH_AUTO.

  **Форма вызова [`css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L22968):**

  ```lm2
  document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:282](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L282) · [computed.h:298](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e0caeb8b00940f70).

### Фон, границы и видимость

| Аргументы | Назначение и использование |
| --- | --- |
| `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `color`, `opacity`, `z_index` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L22610)

  **Форма вызова [`css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L22610):**

  ```lm2
  document\css\libcss\css_computed_background_attachment(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:262](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ff8701bf1d5f9499).

- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L23407)

  **Форма вызова [`css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L23407):**

  ```lm2
  document\css\libcss\css_computed_background_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:238](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5f8197c9547d4fe0).

- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L23248)

  **Форма вызова [`css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L23248):**

  ```lm2
  document\css\libcss\css_computed_background_image(input_style input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:179](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1d46a1f8f2615577).

- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L22615)

  **Форма вызова [`css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L22615):**

  ```lm2
  document\css\libcss\css_computed_background_repeat(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:327](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_6f14260b77dd80e3).

- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L23437)

  **Форма вызова [`css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L23437):**

  ```lm2
  document\css\libcss\css_computed_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_077db7f2875e6d82).

- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L23461)

  **Форма вызова [`css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L23461):**

  ```lm2
  document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:362](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_706627dc2811a6e4).

- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L23489)

  **Форма вызова [`css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L23489):**

  ```lm2
  document\css\libcss\css_computed_opacity(input_style input_opacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:358](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_73b45efb3af53c48).

- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L23449)

  **Форма вызова [`css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L23449):**

  ```lm2
  document\css\libcss\css_computed_outline_color(input_style input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_03bd466568cbad08).

- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L22750)

  **Форма вызова [`css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L22750):**

  ```lm2
  document\css\libcss\css_computed_outline_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:461](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f4337afff33c482a).

- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L23500)

  **Форма вызова [`css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L23500):**

  ```lm2
  document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:366](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_132ec53bd8cd6762).

- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L22810)

  **Форма вызова [`css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L22810):**

  ```lm2
  document\css\libcss\css_computed_visibility(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:470](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_98aec801991de0e3).

- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L23556)

  **Форма вызова [`css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L23556):**

  ```lm2
  document\css\libcss\css_computed_z_index(input_style input_z_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:242](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_baf343d3301bd45c).

### Шрифт и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `names` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `result`, `results`, `media` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L23323)

  **Форма вызова [`css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L23323):**

  ```lm2
  document\css\libcss\css_computed_font_family(input_style input_names)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:439](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8fbe70a866e2a503).

- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L23066)

  **Форма вызова [`css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L23066):**

  ```lm2
  document\css\libcss\css_computed_font_size(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e0ecc82770deb999).

- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L22720)

  **Форма вызова [`css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L22720):**

  ```lm2
  document\css\libcss\css_computed_font_style(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:316](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d5f03bac5f2ed943).

- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L22725)

  **Форма вызова [`css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L22725):**

  ```lm2
  document\css\libcss\css_computed_font_variant(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:433](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_ed42d0741c6d2334).

- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L22730)

  **Форма вызова [`css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L22730):**

  ```lm2
  document\css\libcss\css_computed_font_weight(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:455](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cfd99f8008d17782).

- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L23089)

  **************************************************************************** Средства доступа к свойствам * *************************************************************************

  **Форма вызова [`css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L23089):**

  ```lm2
  document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.c:334](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L334) · [computed.h:111](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_978188605ba42988).

- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L22795)

  **Форма вызова [`css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L22795):**

  ```lm2
  document\css\libcss\css_computed_text_decoration(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:436](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8b6397b6cfb44710).

- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L23208)

  **Форма вызова [`css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L23208):**

  ```lm2
  document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:373](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_16ed1c995a3faf6f).

- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L22800)

  **Форма вызова [`css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L22800):**

  ```lm2
  document\css\libcss\css_computed_text_transform(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:370](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5b10913bf6b5f5a0).

- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L22815)

  **Форма вызова [`css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L22815):**

  ```lm2
  document\css\libcss\css_computed_white_space(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:377](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_bc15e74a25dbe04c).

- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L23236)

  **Форма вызова [`css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L23236):**

  ```lm2
  document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:131](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_45aac5a3de0e3522).

- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L22820)

  **Форма вызова [`css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L22820):**

  ```lm2
  document\css\libcss\css_computed_writing_mode(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:313](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2075d58ced58983f).

- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L23666)

  Поиск context выбора для определенных гарнитур шрифтов

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L23666):**

  ```lm2
  document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:1557](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1557) · [select.h:228](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_4d55caf1b0213847).

- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L24000)

  Уничтожить набор результатов шрифта

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L24000):**

  ```lm2
  document\css\libcss\css_select_font_faces_results_destroy(input_results)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:1670](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1670) · [select.h:233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a40eaf1db7860b35).

### Выбор, композиция и другие свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `value`, `rect`, `content` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L22650)

  **Форма вызова [`css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L22650):**

  ```lm2
  document\css\libcss\css_computed_break_after(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:385](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_939a37f458ac393b).

- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L22655)

  **Форма вызова [`css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L22655):**

  ```lm2
  document\css\libcss\css_computed_break_before(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:388](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e3a8cdddc8394cea).

- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L22660)

  **Форма вызова [`css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L22660):**

  ```lm2
  document\css\libcss\css_computed_break_inside(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:391](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b7198fe807ac25b6).

- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L22665)

  **Форма вызова [`css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L22665):**

  ```lm2
  document\css\libcss\css_computed_caption_side(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:268](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2626f68cec4561a0).

- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L22950)

  **Форма вызова [`css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L22950):**

  ```lm2
  document\css\libcss\css_computed_clip(input_style input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:147](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_45910c35c48ad55a).

- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L23266)

  **Форма вызова [`css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L23266):**

  ```lm2
  document\css\libcss\css_computed_content(input_style input_content)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a11fe91bde69df2b).

- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L23305)

  **Форма вызова [`css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L23305):**

  ```lm2
  document\css\libcss\css_computed_counter_increment(input_style input_counters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:135](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3949bd2169abdc6a).

- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L23311)

  **Форма вызова [`css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L23311):**

  ```lm2
  document\css\libcss\css_computed_counter_reset(input_style input_counters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:139](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e473c445e6b32615).

- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L23345)

  **Форма вызова [`css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L23345):**

  ```lm2
  document\css\libcss\css_computed_cursor(input_style input_urls)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:143](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1555b9cfa5e0d0bc).

- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L22690)

  **Форма вызова [`css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L22690):**

  ```lm2
  document\css\libcss\css_computed_direction(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:271](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f0c2dc39f3745dc3).

- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L22700)

  **Форма вызова [`css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L22700):**

  ```lm2
  document\css\libcss\css_computed_empty_cells(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:307](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b4efa8165fab9328).

- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L22989)

  Форматирование значения в текстовую string, управляемую стилем списка.

  **Результат:** CSS_OK об успехе и buffer и format_length обновлены.

  **Форма вызова [`css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L22989):**

  ```lm2
  document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [format_list_style.c:1191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/format_list_style.c#L1191) · [computed.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e25444f6455746ef).

- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L23254)

  **Форма вызова [`css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L23254):**

  ```lm2
  document\css\libcss\css_computed_list_style_image(input_style input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:187](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_7b19aecef074f4ec).

- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L22745)

  **Форма вызова [`css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L22745):**

  ```lm2
  document\css\libcss\css_computed_list_style_type(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:458](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_5acda1e1e09c6338).

- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L23534)

  **Форма вызова [`css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L23534):**

  ```lm2
  document\css\libcss\css_computed_orphans(input_style input_orphans)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:488](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d524ffb05f9a8af6).

- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L22765)

  **Форма вызова [`css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L22765):**

  ```lm2
  document\css\libcss\css_computed_page_break_after(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:479](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e373f21ebf9cd16c).

- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L22770)

  **Форма вызова [`css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L22770):**

  ```lm2
  document\css\libcss\css_computed_page_break_before(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:482](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_daecb92acb9cc04b).

- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L22775)

  **Форма вызова [`css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L22775):**

  ```lm2
  document\css\libcss\css_computed_page_break_inside(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:485](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_85d1ac9ba3169d73).

- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L23334)

  **Форма вызова [`css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L23334):**

  ```lm2
  document\css\libcss\css_computed_quotes(input_style input_quotes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_168e069844c55cc9).

- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L23201)

  **Форма вызова [`css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L23201):**

  ```lm2
  document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:423](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_77daa26727cc4206).

- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L23574)

  Составьте два вычисляемых стиля

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L23574):**

  ```lm2
  document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.c:283](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L283) · [computed.h:82](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3ea89517dc21e917).

- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L23976)

  Уничтожить вычисленный стиль

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L23976):**

  ```lm2
  document\css\libcss\css_computed_style_destroy(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.c:101](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L101) · [computed.h:80](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e1188fc0ff751cdc).

- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L22785)

  **Форма вызова [`css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L22785):**

  ```lm2
  document\css\libcss\css_computed_table_layout(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:464](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_441e9ecffe40cfe9).

- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L22805)

  **Форма вызова [`css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L22805):**

  ```lm2
  document\css\libcss\css_computed_unicode_bidi(input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:467](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_cccaefa3af2bbf9c).

- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L23545)

  **Форма вызова [`css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L23545):**

  ```lm2
  document\css\libcss\css_computed_widows(input_style input_widows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [computed.h:492](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_637bcd8095608069).

- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L23818)

  Обработка libcss_node_data при изменении/удалении DOM.

  **Результат:** CSS_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L23818):**

  ```lm2
  document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L183) · [select.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1a90a59527bc0641).

- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L24057)

  Создайте context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L24057):**

  ```lm2
  document\css\libcss\css_select_ctx_create(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L234) · [select.h:202](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_515eca50da17d0ac).

- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L23988)

  Уничтожить context выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L23988):**

  ```lm2
  document\css\libcss\css_select_ctx_destroy(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:270](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L270) · [select.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_162b0915aa5af4bf).

- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L23782)

  Получите стиль по умолчанию, например. для анонимного блока подразумеваемого элемента

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L23782):**

  ```lm2
  document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L498) · [select.h:218](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_df18c02f84a02de1).

- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L24012)

  Уничтожить набор результатов выбора

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L24012):**

  ```lm2
  document\css\libcss\css_select_results_destroy(input_results)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:1534](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1534) · [select.h:226](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_8d24c22db59b6570).

- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L23764)

  Выберите стиль для данного узла

  **Результат:** CSS_OK в случае успеха, в противном случае соответствующая ошибка.

  При вычислении стиля не делается никаких ссылок на стиль родительского узла. Таким образом, полученный вычисленный стиль не готов к немедленному использованию, поскольку некоторые свойства могут быть помечены как унаследованные.
  Используйте css_computed_style_compose(), чтобы получить полностью вычисленный стиль.

  Этот двухэтапный подход к вычислению стиля позволяет клиенту сохранять частично вычисленный стиль и эффективно обновлять полностью вычисленный стиль узла при изменении макета.

  **Форма вызова [`css_select_style`](../../docs/core_catalog/bindings/document.lm2#L23764):**

  ```lm2
  document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [select.c:1233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1233) · [select.h:221](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_0675c075dbb701ff).

<a id="purpose-properties"></a>
## Свойства и значения

Font face описывает семейство шрифта и доступные источники. Преобразования единиц связывают CSS-значения с размером на устройстве, сохраняя нужные параметры масштаба.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `device_dpi`, `css_pixels`, `device_pixels` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | Font face и его источники: index выбирает источник, location возвращает его адрес, font_family — имя семейства. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L23604)

  Получите количество потенциальных местоположений источников для шрифта.

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L23604):**

  ```lm2
  document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [font_face.c:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L144) · [font_face.h:60](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fd7a9b136d1567cb).

- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L22888)

  Получите стиль шрифта для шрифта-face.

  **Результат:** Стиль, как css_font_style_e

  **Форма вызова [`css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L22888):**

  ```lm2
  document\css\libcss\css_font_face_font_style(input_font_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [font_face.c:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L122) · [font_face.h:72](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_724490157bf9407c).

- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L22895)

  Получите вес шрифта для шрифта-face.

  **Результат:** Стиль, как css_font_weight_e

  **Форма вызова [`css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L22895):**

  ```lm2
  document\css\libcss\css_font_face_font_weight(input_font_face)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [font_face.c:133](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L133) · [font_face.h:73](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_da5eb3a56742f09f).

- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L23618)

  Получить имя семейства шрифтов шрифта

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L23618):**

  ```lm2
  document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [font_face.c:103](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L103) · [font_face.h:56](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_1371fe5a009f8cf8).

- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L23590)

  Получить определенное местоположение источника из шрифта

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L23590):**

  ```lm2
  document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [font_face.c:162](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L162) · [font_face.h:62](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_fc871ceb124df683).

- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L22907)

  Получите format шрифта для источника Font-face.

  **Результат:** format, если он указан

  **Форма вызова [`css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L22907):**

  ```lm2
  document\css\libcss\css_font_face_src_format(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [font_face.c:217](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L217) · [font_face.h:70](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_3972ad1227ba508b).

- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L23632)

  Получите местоположение источника шрифта-face.

  **Результат:** CSS_OK при успехе, CSS_BADPARM при плохих parameter.

  **Форма вызова [`css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L23632):**

  ```lm2
  document\css\libcss\css_font_face_src_get_location(input_src input_location)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [font_face.c:182](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L182) · [font_face.h:65](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a9810ee4e1dd79d5).

- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L22918)

  Получите type местоположения для источника шрифта-face.

  **Результат:** type местоположения

  **Форма вызова [`css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L22918):**

  ```lm2
  document\css\libcss\css_font_face_src_location_type(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [font_face.c:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L205) · [font_face.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_b31beab700c08902).

- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L22834)

  Преобразование пикселей CSS в физические пиксели.

  **Результат:** Длина в пикселях устройства.

  **Форма вызова [`css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L22834):**

  ```lm2
  document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unit.h:78](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L78) · [unit.h:85](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d0b443b616874540).

- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L22847)

  Преобразуйте пиксели устройства в пиксели CSS.

  **Результат:** Длина в CSS-пикселях.

  **Форма вызова [`css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L22847):**

  ```lm2
  document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unit.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L92) · [unit.h:99](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_c3a1d57d79f9b47b).

- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L23363)

  Преобразуйте длину в точки (pt).

  **Результат:** Длина в пунктах.

  **Форма вызова [`css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L23363):**

  ```lm2
  document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unit.c:118](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L118) · [unit.h:106](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_f95ceeafdd355ee3).

- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L23373)

  Преобразуйте длину в пиксели CSS.

  **Результат:** Длина в пикселях CSS.

  **Форма вызова [`css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L23373):**

  ```lm2
  document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unit.c:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L337) · [unit.h:121](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e74ac8ef874528e5).

- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L23383)

  Преобразуйте длину в пиксели устройства.

  **Результат:** Длина в пикселях устройства.

  **Форма вызова [`css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L23383):**

  ```lm2
  document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [unit.c:357](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L357) · [unit.h:136](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_56f39ee9b76e6ffc).

<a id="purpose-resources"></a>
## Контексты и ресурсы

Числа libcss представлены с фиксированной точкой. Преобразование из целого или float создаёт это представление, а арифметические операции сохраняют его масштаб.

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Операнды арифметики с фиксированной точкой или значение преобразования. Error передают функции получения текста ошибки CSS. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L22858)

  **Форма вызова [`css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L22858):**

  ```lm2
  document\css\libcss\css_add_fixed(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fpmath.h:29](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_315cb96c839b6e83).

- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L22864)

  **Форма вызова [`css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L22864):**

  ```lm2
  document\css\libcss\css_divide_fixed(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fpmath.h:55](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_baa366239306685c).

- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L22573)

  Преобразование значения ошибки libcss в string

  **Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

  **Форма вызова [`css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L22573):**

  ```lm2
  document\css\libcss\css_error_to_string(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [errors.c:12](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/utils/errors.c#L12) · [errors.h:32](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_2565fef9f27072d1).

- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L22928)

  **Форма вызова [`css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L22928):**

  ```lm2
  document\css\libcss\css_float_to_fixed(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fpmath.h:94](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_eb8f485296e358af).

- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L22938)

  **Форма вызова [`css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L22938):**

  ```lm2
  document\css\libcss\css_int_to_fixed(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fpmath.h:81](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_d727ee68b3b0352c).

- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L22870)

  **Форма вызова [`css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L22870):**

  ```lm2
  document\css\libcss\css_multiply_fixed(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fpmath.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_e27868817aafe0c4).

- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L22585)

  Округлите значение css_fixed до ближайшего целого числа.

  **Результат:** Значение округляется до целого числа.

  **Форма вызова [`css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L22585):**

  ```lm2
  document\css\libcss\css_round_fixed(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fpmath.h:157](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L157) · [fpmath.h:165](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_a6202453d30e45bb).

- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L22876)

  **Форма вызова [`css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L22876):**

  ```lm2
  document\css\libcss\css_subtract_fixed(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fpmath.h:42](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#method-capi_85192469cad7a517).

<a id="example-capi_d727ee68b3b0352c"></a>
### Шаблон вызова: `document\css\css_int_to_fixed`

Целое 2 преобразуется в значение 2048 с десятью дробными битами.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_netsurf_extra_libcss_readonly_int_8569929f9f: a
        return: c.css_fixed
        run:
            return: document\css\css_int_to_fixed(a)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | `2` — Integer source value. |

Проверка ожидает нативный результат: `2048`.

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.
