# Строковые последовательности

Строковые последовательности — библиотеки Apache APR, klib, netCDF, SDL 3 и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_klib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2488) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5724) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L12) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5003) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4817) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-strings"></a>
## Строковые последовательности

Строковое представление задаёт диапазон без копирования, а изменяемая строка владеет своим буфером. Операции поиска и разбиения сохраняют эту разницу; cregex отдельно компилирует и применяет шаблон.

### Представления строк без копирования

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | Строковые views, строка/подстрока поиска и разделитель. View ссылается на исходные байты; их сохраняют на время использования представления. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Позиция/длина среза. U8pos/u8len измеряют кодовые точки UTF-8, обычные позиции views — байтовые участки; p1/p2 задают границы. |

- [`seq\csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6407)

  csview — это строковое представление, не заканчивающееся нулем.

  **Форма вызова [`csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6407):**

  ```lm2
  seq\stc\csview_advance(input_it input_u8pos)
  ```

  **Реализация в заголовке:** [csview.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-183) · [Адаптер LMX: seq.lm2:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6399)

  Источник: [csview.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-23) · [Адаптер LMX: seq.lm2:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6399) · [csview.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6399)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d73ba06d5a316230).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:36 (stc: csview_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6399)

- [`seq\csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7031)

  iterator utf8

  **Форма вызова [`csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7031):**

  ```lm2
  seq\stc\csview_begin(input_self)
  ```

  **Реализация в заголовке:** [csview.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-109) · [Адаптер LMX: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

  Источник: [csview.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025) · [csview.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-109) · [Адаптер LMX: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3d136fae3eabdd3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:109 (stc: csview_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-109) · [Адаптер LMX: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

- [`seq\csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7191)

  **Форма вызова [`csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7191):**

  ```lm2
  seq\stc\csview_clear(input_self)
  ```

  **Реализация в заголовке:** [csview.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-48) · [Адаптер LMX: seq.lm2:7187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7187)

  Источник: [csview.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-48) · [Адаптер LMX: seq.lm2:7187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_01bb36a15bdac590).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:48 (stc: csview_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-48) · [Адаптер LMX: seq.lm2:7187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7187)

- [`seq\csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7057)

  ---- Вспомогательные function контейнера ----

  **Форма вызова [`csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7057):**

  ```lm2
  seq\stc\csview_cmp(input_x input_y)
  ```

  **Реализация в заголовке:** [csview.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

  Источник: [csview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-141) · [Адаптер LMX: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049) · [csview.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4b3d9d7666f1931d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:143 (stc: csview_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

- [`seq\csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6257)

  **Форма вызова [`csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6257):**

  ```lm2
  seq\stc\csview_contains(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  Источник: [csview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d3f2372a5a2fcf13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:69 (stc: csview_contains)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

- [`seq\csview_end`](../../docs/core_catalog/bindings/seq.lm2#L7036)

  **Форма вызова [`csview_end`](../../docs/core_catalog/bindings/seq.lm2#L7036):**

  ```lm2
  seq\stc\csview_end(input_self)
  ```

  **Реализация в заголовке:** [csview.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

  Источник: [csview.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5d64417bf3d54354).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:114 (stc: csview_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

- [`seq\csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6263)

  **Форма вызова [`csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6263):**

  ```lm2
  seq\stc\csview_ends_with(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  Источник: [csview.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ff9bba2b0e0578f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:77 (stc: csview_ends_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

- [`seq\csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7074)

  **Форма вызова [`csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7074):**

  ```lm2
  seq\stc\csview_eq(input_x input_y)
  ```

  **Реализация в заголовке:** [csview.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

  Источник: [csview.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_15ed5985ac226be1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:149 (stc: csview_eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

- [`seq\csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6269)

  **Форма вызова [`csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6269):**

  ```lm2
  seq\stc\csview_equals(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-55) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  Источник: [csview.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-55) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_04ddced93b6bd8e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:55 (stc: csview_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-55) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

- [`seq\csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5964)

  **Форма вызова [`csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5964):**

  ```lm2
  seq\stc\csview_equals_sv(input_sv1 input_sv2)
  ```

  **Реализация в заголовке:** [csview.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-52) · [Адаптер LMX: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

  Источник: [csview.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-52) · [Адаптер LMX: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_24e075150bf3ea2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:52 (stc: csview_equals_sv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-52) · [Адаптер LMX: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

- [`seq\csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6246)

  **Форма вызова [`csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6246):**

  ```lm2
  seq\stc\csview_find(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6239)

  Источник: [csview.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_20db4cab7d6d259c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:66 (stc: csview_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6239)

- [`seq\csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L5982)

  **Форма вызова [`csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L5982):**

  ```lm2
  seq\stc\csview_find_sv(input_sv input_search)
  ```

  **Реализация в заголовке:** [csview.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:5975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5975)

  Источник: [csview.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:5975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1e7e1084a18d279c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:61 (stc: csview_find_sv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:5975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5975)

- [`seq\csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5794)

  **Форма вызова [`csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5794):**

  ```lm2
  seq\stc\csview_from(input_str)
  ```

  **Реализация в заголовке:** [csview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:5789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5789)

  Источник: [csview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:5789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5d176f98dd5ad980).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:43 (stc: csview_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:5789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5789)

- [`seq\csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7063)

  **Форма вызова [`csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7063):**

  ```lm2
  seq\stc\csview_icmp(input_x input_y)
  ```

  **Реализация в заголовке:** [csview.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

  Источник: [csview.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_fa601d4c0760af48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:163 (stc: csview_icmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

- [`seq\csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6275)

  **Форма вызова [`csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6275):**

  ```lm2
  seq\stc\csview_iends_with(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-171) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  Источник: [csview.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-171) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cc02524c840fca3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:171 (stc: csview_iends_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-171) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

- [`seq\csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7080)

  **Форма вызова [`csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7080):**

  ```lm2
  seq\stc\csview_ieq(input_x input_y)
  ```

  **Реализация в заголовке:** [csview.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-160) · [Адаптер LMX: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

  Источник: [csview.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-160) · [Адаптер LMX: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d9b68960329e4183).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:160 (stc: csview_ieq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-160) · [Адаптер LMX: seq.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

- [`seq\csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6281)

  **Форма вызова [`csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6281):**

  ```lm2
  seq\stc\csview_iequals(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  Источник: [csview.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0c8577a3577edfec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:157 (stc: csview_iequals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

- [`seq\csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5971)

  ---- регистронезависимо ----

  **Форма вызова [`csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5971):**

  ```lm2
  seq\stc\csview_iequals_sv(input_sv1 input_sv2)
  ```

  **Реализация в заголовке:** [csview.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

  Источник: [csview.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-152) · [Адаптер LMX: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957) · [csview.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3f771b71a4b7c883).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:154 (stc: csview_iequals_sv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:5957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

- [`seq\csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L6005)

  **Форма вызова [`csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L6005):**

  ```lm2
  seq\stc\csview_is_empty(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-50) · [Адаптер LMX: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

  Источник: [csview.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-50) · [Адаптер LMX: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b4c9b43d9ca46063).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:50 (stc: csview_is_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-50) · [Адаптер LMX: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

- [`seq\csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6287)

  **Форма вызова [`csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6287):**

  ```lm2
  seq\stc\csview_istarts_with(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-166) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  Источник: [csview.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-166) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_657acf5241be31c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:166 (stc: csview_istarts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-166) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

- [`seq\csview_next`](../../docs/core_catalog/bindings/seq.lm2#L7200)

  **Форма вызова [`csview_next`](../../docs/core_catalog/bindings/seq.lm2#L7200):**

  ```lm2
  seq\stc\csview_next(input_it)
  ```

  **Реализация в заголовке:** [csview.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:7196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7196)

  Источник: [csview.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:7196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b872d8deb60c3d3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:117 (stc: csview_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:7196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7196)

- [`seq\csview_size`](../../docs/core_catalog/bindings/seq.lm2#L5991)

  **Форма вызова [`csview_size`](../../docs/core_catalog/bindings/seq.lm2#L5991):**

  ```lm2
  seq\stc\csview_size(input_sv)
  ```

  <a id="worked-capi_b94c8d68fe07fb64"></a>
  **Пример на LMX · `csview_size`**

  Соберём входные данные для `csview_size` в одном описании метода.

  ```lm2
  ReadCsviewSize:
      seq\stc\csview: sv
      return: seq\stc\isize
      run:
          return: seq\stc\csview_size(sv)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [csview.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-49) · [Адаптер LMX: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

  Источник: [csview.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-49) · [Адаптер LMX: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b94c8d68fe07fb64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:49 (stc: csview_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-49) · [Адаптер LMX: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

- [`seq\csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6355)

  **Форма вызова [`csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6355):**

  ```lm2
  seq\stc\csview_slice(input_sv input_p1 input_p2)
  ```

  **Реализация в заголовке:** [csview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

  Источник: [csview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_387e1b17e88b626b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:89 (stc: csview_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

- [`seq\csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6293)

  **Форма вызова [`csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6293):**

  ```lm2
  seq\stc\csview_starts_with(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  Источник: [csview.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_275877dc7eb8208f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:72 (stc: csview_starts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

- [`seq\csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6368)

  **Форма вызова [`csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6368):**

  ```lm2
  seq\stc\csview_subview(input_sv input_pos input_len)
  ```

  **Реализация в заголовке:** [csview.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6359)

  Источник: [csview.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6359)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_752c9c7fd337df97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:82 (stc: csview_subview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6359)

- [`seq\csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6381)

  **Форма вызова [`csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6381):**

  ```lm2
  seq\stc\csview_subview_pro(input_sv input_pos input_n)
  ```

  **Реализация в заголовке:** [csview.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-193) · [Адаптер LMX: seq.lm2:6372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6372)

  Источник: [csview.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-37) · [Адаптер LMX: seq.lm2:6372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_583fb1001eb866f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:37 (stc: csview_subview_pro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-37) · [Адаптер LMX: seq.lm2:6372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6372)

- [`seq\csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6319)

  **Форма вызова [`csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6319):**

  ```lm2
  seq\stc\csview_tail(input_sv input_len)
  ```

  **Реализация в заголовке:** [csview.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6312)

  Источник: [csview.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6312)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aa7872e77a77c67f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:105 (stc: csview_tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6312)

- [`seq\csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6307)

  **Форма вызова [`csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6307):**

  ```lm2
  seq\stc\csview_token(input_sv input_sep input_pos)
  ```

  **Реализация в заголовке:** [csview.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-204) · [Адаптер LMX: seq.lm2:6298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6298)

  Источник: [csview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:6298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5fce2c51790b68de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:38 (stc: csview_token)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:6298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6298)

- [`seq\csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L5943)

  **Форма вызова [`csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L5943):**

  ```lm2
  seq\stc\csview_trim(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

  Источник: [csview.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aec28bc82f1ddabd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:102 (stc: csview_trim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

  <a id="scenario-more_data_stc_string_view"></a>
  **Выделить значение из представления строки**

  Представление csview хранит адрес и длину текста без копирования. Уберём пробелы по краям и выделим значение после знака равенства.

  ```lm3
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"

  StcStringView:
      return: int
      run:
          []char: input := "  color=blue  \0"
          seq\stc\csview: text := seq\csview_trim(seq\csview_from(@input[0]))
          seq\stc\isize: split := seq\csview_find(text, "=")
          Standard\assert(split = 5)
          seq\stc\csview: value := seq\csview_subview(text, split + 1, text\size - split - 1)
          Standard\assert(value\size = 4 && seq\csview_equals(value, "blue"))
          Standard\assert(Standard\strcmp(@input[0], "  color=blue  ") = 0)
          Standard\puts("color: blue")
          return: 0
  ```

  Исходная строка остаётся прежней, а представление значения равно blue и занимает четыре байта. Все представления действительны, пока жив исходный текст.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.lm3&lang=ru&ref=main#line-1)

- [`seq\csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L5948)

  **Форма вызова [`csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L5948):**

  ```lm2
  seq\stc\csview_trim_end(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

  Источник: [csview.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_213874c493ba56e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:99 (stc: csview_trim_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

- [`seq\csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L5953)

  **Форма вызова [`csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L5953):**

  ```lm2
  seq\stc\csview_trim_start(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

  Источник: [csview.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c326b2858b44109e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:96 (stc: csview_trim_start)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

- [`seq\csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6341)

  **Форма вызова [`csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6341):**

  ```lm2
  seq\stc\csview_u8_at(input_sv input_u8pos)
  ```

  **Реализация в заголовке:** [csview.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-231) · [Адаптер LMX: seq.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6334)

  Источник: [csview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0e643c6b67ea4204).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:41 (stc: csview_u8_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6334)

- [`seq\csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L6191)

  utf8

  **Форма вызова [`csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L6191):**

  ```lm2
  seq\stc\csview_u8_from(input_str input_u8pos input_u8len)
  ```

  **Реализация в заголовке:** [csview.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181)

  Источник: [csview.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-123) · [Адаптер LMX: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181) · [csview.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_745660c36cb4cebd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:124 (stc: csview_u8_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181)

- [`seq\csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5996)

  **Форма вызова [`csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5996):**

  ```lm2
  seq\stc\csview_u8_size(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

  Источник: [csview.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4a7b1db97cc467fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:127 (stc: csview_u8_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

- [`seq\csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6394)

  **Форма вызова [`csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6394):**

  ```lm2
  seq\stc\csview_u8_subview(input_sv input_u8pos input_u8len)
  ```

  **Реализация в заголовке:** [csview.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-213) · [Адаптер LMX: seq.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6385)

  Источник: [csview.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-39) · [Адаптер LMX: seq.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6385)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_653e4eea2dc7f258).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:39 (stc: csview_u8_subview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-39) · [Адаптер LMX: seq.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6385)

- [`seq\csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6330)

  **Форма вызова [`csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6330):**

  ```lm2
  seq\stc\csview_u8_tail(input_sv input_u8len)
  ```

  **Реализация в заголовке:** [csview.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-223) · [Адаптер LMX: seq.lm2:6323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6323)

  Источник: [csview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:6323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6323)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0b3dbbcd329b9350).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:40 (stc: csview_u8_tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:6323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6323)

- [`seq\csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L6010)

  **Форма вызова [`csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L6010):**

  ```lm2
  seq\stc\csview_u8_valid(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-130) · [Адаптер LMX: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

  Источник: [csview.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-130) · [Адаптер LMX: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1cafc644f0651393).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:130 (stc: csview_u8_valid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-130) · [Адаптер LMX: seq.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

- [`seq\csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L6160)

  **Форма вызова [`csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L6160):**

  ```lm2
  seq\stc\csview_with_n(input_str input_n)
  ```

  **Реализация в заголовке:** [csview.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-45) · [Адаптер LMX: seq.lm2:6153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6153)

  Источник: [csview.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-45) · [Адаптер LMX: seq.lm2:6153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3e2d0ff770cd8847).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:45 (stc: csview_with_n)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-45) · [Адаптер LMX: seq.lm2:6153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6153)

- [`seq\zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6905)

  **Форма вызова [`zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6905):**

  ```lm2
  seq\stc\zsview_advance(input_it input_u8pos)
  ```

  **Реализация в заголовке:** [zsview.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6898)

  Источник: [zsview.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aa707f0518b2dce5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:132 (stc: zsview_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6898)

- [`seq\zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7101)

  iterator utf8

  **Форма вызова [`zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7101):**

  ```lm2
  seq\stc\zsview_begin(input_self)
  ```

  **Реализация в заголовке:** [zsview.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

  Источник: [zsview.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-116) · [Адаптер LMX: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095) · [zsview.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4bc26f6ed19700b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:118 (stc: zsview_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

- [`seq\zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7229)

  **Форма вызова [`zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7229):**

  ```lm2
  seq\stc\zsview_clear(input_self)
  ```

  **Реализация в заголовке:** [zsview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:7225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7225)

  Источник: [zsview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:7225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ae80b219be7f75b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:40 (stc: zsview_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:7225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7225)

- [`seq\zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7117)

  **Форма вызова [`zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7117):**

  ```lm2
  seq\stc\zsview_cmp(input_x input_y)
  ```

  **Реализация в заголовке:** [zsview.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-144) · [Адаптер LMX: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

  Источник: [zsview.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-144) · [Адаптер LMX: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_313a8960ccc33efe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:144 (stc: zsview_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-144) · [Адаптер LMX: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

- [`seq\zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6772)

  **Форма вызова [`zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6772):**

  ```lm2
  seq\stc\zsview_contains(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  Источник: [zsview.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ddef91d1870be468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:56 (stc: zsview_contains)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

- [`seq\zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L7106)

  **Форма вызова [`zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L7106):**

  ```lm2
  seq\stc\zsview_end(input_self)
  ```

  **Реализация в заголовке:** [zsview.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-122) · [Адаптер LMX: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

  Источник: [zsview.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-122) · [Адаптер LMX: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_189a69e58ea3202f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:122 (stc: zsview_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-122) · [Адаптер LMX: seq.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

- [`seq\zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6778)

  **Форма вызова [`zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6778):**

  ```lm2
  seq\stc\zsview_ends_with(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  Источник: [zsview.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a31a14c088f2437a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:64 (stc: zsview_ends_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

- [`seq\zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7134)

  **Форма вызова [`zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7134):**

  ```lm2
  seq\stc\zsview_eq(input_x input_y)
  ```

  **Реализация в заголовке:** [zsview.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

  Источник: [zsview.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_de69d05c1d0a0a8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:147 (stc: zsview_eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

- [`seq\zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6784)

  **Форма вызова [`zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6784):**

  ```lm2
  seq\stc\zsview_equals(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  Источник: [zsview.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1e8b8d2dc389e58d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:46 (stc: zsview_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

- [`seq\zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6761)

  **Форма вызова [`zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6761):**

  ```lm2
  seq\stc\zsview_find(input_zs input_search)
  ```

  **Реализация в заголовке:** [zsview.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6754)

  Источник: [zsview.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4c22d142ffd86b50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:51 (stc: zsview_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6754)

- [`seq\zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5813)

  zsview — это строковое представление с нулевым завершением.

  **Форма вызова [`zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5813):**

  ```lm2
  seq\stc\zsview_from(input_str)
  ```

  **Реализация в заголовке:** [zsview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5807)

  Источник: [zsview.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-24) · [Адаптер LMX: seq.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5807) · [zsview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5807)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3cc4a3f619bb1c22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:38 (stc: zsview_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:5807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5807)

- [`seq\zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6832)

  **Форма вызова [`zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6832):**

  ```lm2
  seq\stc\zsview_from_pos(input_zs input_pos)
  ```

  **Реализация в заголовке:** [zsview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6825)

  Источник: [zsview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0997938dae921cc8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:69 (stc: zsview_from_pos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6825)

- [`seq\zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7123)

  **Форма вызова [`zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7123):**

  ```lm2
  seq\stc\zsview_icmp(input_x input_y)
  ```

  **Реализация в заголовке:** [zsview.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-150) · [Адаптер LMX: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

  Источник: [zsview.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-150) · [Адаптер LMX: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_7dd94195be578dd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:150 (stc: zsview_icmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-150) · [Адаптер LMX: seq.lm2:7110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

- [`seq\zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6790)

  **Форма вызова [`zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6790):**

  ```lm2
  seq\stc\zsview_iends_with(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-164) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  Источник: [zsview.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-164) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a18c1cc8219d39cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:164 (stc: zsview_iends_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-164) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

- [`seq\zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7140)

  **Форма вызова [`zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7140):**

  ```lm2
  seq\stc\zsview_ieq(input_x input_y)
  ```

  **Реализация в заголовке:** [zsview.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-153) · [Адаптер LMX: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

  Источник: [zsview.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-153) · [Адаптер LMX: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_42b2fbbd775bb905).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:153 (stc: zsview_ieq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-153) · [Адаптер LMX: seq.lm2:7127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

- [`seq\zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6797)

  ---- регистронезависимо ----

  **Форма вызова [`zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6797):**

  ```lm2
  seq\stc\zsview_iequals(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  Источник: [zsview.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765) · [zsview.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a1cafb48086e35fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:158 (stc: zsview_iequals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

- [`seq\zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7358)

  **Форма вызова [`zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7358):**

  ```lm2
  seq\stc\zsview_is_empty(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

  Источник: [zsview.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_185bf56015495ce5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:44 (stc: zsview_is_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

- [`seq\zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6803)

  **Форма вызова [`zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6803):**

  ```lm2
  seq\stc\zsview_istarts_with(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  Источник: [zsview.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5e0d76d4cd08a870).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:161 (stc: zsview_istarts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

- [`seq\zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7238)

  **Форма вызова [`zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7238):**

  ```lm2
  seq\stc\zsview_next(input_it)
  ```

  **Реализация в заголовке:** [zsview.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:7234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7234)

  Источник: [zsview.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:7234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_655c188e57b823e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:126 (stc: zsview_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:7234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7234)

- [`seq\zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7344)

  **Форма вызова [`zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7344):**

  ```lm2
  seq\stc\zsview_size(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

  Источник: [zsview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8db705bcad6c6b45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:43 (stc: zsview_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

- [`seq\zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6809)

  **Форма вызова [`zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6809):**

  ```lm2
  seq\stc\zsview_starts_with(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  Источник: [zsview.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_abef0db42d236df5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:59 (stc: zsview_starts_with)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

- [`seq\zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6880)

  **Форма вызова [`zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6880):**

  ```lm2
  seq\stc\zsview_subview(input_zs input_pos input_len)
  ```

  **Реализация в заголовке:** [zsview.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:6871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6871)

  Источник: [zsview.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:6871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6871)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a5fa3b3065e55844).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:74 (stc: zsview_subview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:6871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6871)

- [`seq\zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7335)

  **Форма вызова [`zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7335):**

  ```lm2
  seq\stc\zsview_sv(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7330)

  Источник: [zsview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f49e0e27f4ddd469).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:41 (stc: zsview_sv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7330)

- [`seq\zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6821)

  **Форма вызова [`zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6821):**

  ```lm2
  seq\stc\zsview_tail(input_zs input_len)
  ```

  **Реализация в заголовке:** [zsview.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-80) · [Адаптер LMX: seq.lm2:6814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6814)

  Источник: [zsview.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-80) · [Адаптер LMX: seq.lm2:6814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6814)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0b8daca597e9fd9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:80 (stc: zsview_tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-80) · [Адаптер LMX: seq.lm2:6814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6814)

- [`seq\zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6866)

  **Форма вызова [`zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6866):**

  ```lm2
  seq\stc\zsview_u8_at(input_zs input_u8pos)
  ```

  **Реализация в заголовке:** [zsview.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

  Источник: [zsview.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d8b997bdefb1b10c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:103 (stc: zsview_u8_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

- [`seq\zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6855)

  utf8

  **Форма вызова [`zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6855):**

  ```lm2
  seq\stc\zsview_u8_from_pos(input_zs input_u8pos)
  ```

  **Реализация в заголовке:** [zsview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6847)

  Источник: [zsview.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-87) · [Адаптер LMX: seq.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6847) · [zsview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6847)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9a099be311f3148f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:89 (stc: zsview_u8_from_pos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6847)

- [`seq\zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7349)

  **Форма вызова [`zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7349):**

  ```lm2
  seq\stc\zsview_u8_size(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

  Источник: [zsview.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_bc5903e309f36dba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:110 (stc: zsview_u8_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:7339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

- [`seq\zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6893)

  **Форма вызова [`zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6893):**

  ```lm2
  seq\stc\zsview_u8_subview(input_zs input_u8pos input_u8len)
  ```

  **Реализация в заголовке:** [zsview.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-100) · [Адаптер LMX: seq.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6884)

  Источник: [zsview.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-100) · [Адаптер LMX: seq.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6884)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c0b7cdca53591efd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:100 (stc: zsview_u8_subview)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-100) · [Адаптер LMX: seq.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6884)

- [`seq\zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6843)

  **Форма вызова [`zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6843):**

  ```lm2
  seq\stc\zsview_u8_tail(input_zs input_u8len)
  ```

  **Реализация в заголовке:** [zsview.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6836)

  Источник: [zsview.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8d2553e3a876bd47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:92 (stc: zsview_u8_tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6836)

- [`seq\zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7363)

  **Форма вызова [`zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7363):**

  ```lm2
  seq\stc\zsview_u8_valid(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

  Источник: [zsview.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_73054bf93fa29d78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:113 (stc: zsview_u8_valid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

### Регулярные выражения

| Аргументы | Назначение и использование |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | Скомпилированный regex, шаблон/вход, массив совпадений и замена. Cflags/mflags/rflags разделяют настройки компиляции, поиска и замены; transform обрабатывает заменяемый фрагмент. |

- [`seq\cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L7020)

  количество групп захвата в шаблоне регулярного выражения, исключая захват полного совпадения (0)

  **Форма вызова [`cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L7020):**

  ```lm2
  seq\stc\cregex_captures(input_re)
  ```

  **Реализация C:** [cregex_prv.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1283)

  Источник: [cregex.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:7014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7014) · [cregex.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-109) · [Адаптер LMX: seq.lm2:7014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_db858b3d4647e394).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6734)

  **Форма вызова [`cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6734):**

  ```lm2
  seq\stc\cregex_compile(input_re input_pattern)
  ```

  **Реализация в заголовке:** [cregex.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6727)

  Источник: [cregex.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3ec8f060c162d032).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6749)

  скомпилировать регулярное выражение по шаблону. в случае сбоя верните CREG_OK или отрицательный error code.

  **Форма вызова [`cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6749):**

  ```lm2
  seq\stc\cregex_compile_pro(input_re input_pattern input_cflags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------- API function

  </details>

  **Реализация C:** [cregex_prv.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1276)

  Источник: [cregex_prv.c:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1271) · [cregex.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:6739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d90cde3232737fe3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L7182)

  уничтожить регулярное выражение

  **Форма вызова [`cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L7182):**

  ```lm2
  seq\stc\cregex_drop(input_re)
  ```

  **Реализация C:** [cregex_prv.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1340)

  Источник: [cregex.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-162) · [Адаптер LMX: seq.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7177) · [cregex.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_2b33d15869e33f3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5785)

  **Форма вызова [`cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5785):**

  ```lm2
  seq\stc\cregex_from(input_pattern)
  ```

  **Реализация в заголовке:** [cregex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-104) · [Адаптер LMX: seq.lm2:5780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5780)

  Источник: [cregex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-104) · [Адаптер LMX: seq.lm2:5780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_fe2b003e6a69ce59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L6490)

  **Форма вызова [`cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L6490):**

  ```lm2
  seq\stc\cregex_is_match(input_re input_input)
  ```

  <a id="worked-capi_a445887439b85bbc"></a>
  **Пример на LMX · `cregex_is_match`**

  Сохраним ответ `cregex_is_match` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := seq\stc\cregex_is_match(re input)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [cregex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-123) · [Адаптер LMX: seq.lm2:6483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6483)

  Источник: [cregex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-123) · [Адаптер LMX: seq.lm2:6483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a445887439b85bbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L6148)

  построить и вернуть регулярное выражение из шаблона. в случае сбоя верните CREG_OK или отрицательный error code.

  **Форма вызова [`cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L6148):**

  ```lm2
  seq\stc\cregex_make(input_pattern input_cflags)
  ```

  **Реализация в заголовке:** [cregex.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:6140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6140)

  Источник: [cregex.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-98) · [Адаптер LMX: seq.lm2:6140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6140) · [cregex.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:6140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3b5387cc6267165d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6519)

  **Форма вызова [`cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6519):**

  ```lm2
  seq\stc\cregex_match(input_re input_input input_match)
  ```

  **Реализация в заголовке:** [cregex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-120) · [Адаптер LMX: seq.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6510)

  Источник: [cregex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-120) · [Адаптер LMX: seq.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_dd4c6120768043c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L6113)

  сопоставить + скомпилировать шаблон RE

  **Форма вызова [`cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L6113):**

  ```lm2
  seq\stc\cregex_match_aio(input_pattern input_input input_match)
  ```

  **Реализация C:** [cregex_prv.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1298)

  Источник: [cregex.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-138) · [Адаптер LMX: seq.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6103) · [cregex.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9a4e35cc19ed9451).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6527)

  **Форма вызова [`cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6527):**

  ```lm2
  seq\stc\cregex_match_next(input_re input_input input_match)
  ```

  **Реализация в заголовке:** [cregex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-134) · [Адаптер LMX: seq.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6510)

  Источник: [cregex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-134) · [Адаптер LMX: seq.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e29bd49cbf965bf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6581)

  **Форма вызова [`cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6581):**

  ```lm2
  seq\stc\cregex_match_next_sv(input_re input_input input_match)
  ```

  **Реализация в заголовке:** [cregex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

  Источник: [cregex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c712bd4a776fdb20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6544)

  верните CREG_OK, CREG_NOMATCH  или CREG_MATCHERROR.

  **Форма вызова [`cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6544):**

  ```lm2
  seq\stc\cregex_match_pro(input_re input_input input_match input_mflags)
  ```

  **Реализация C:** [cregex_prv.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1288)

  Источник: [cregex.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-112) · [Адаптер LMX: seq.lm2:6532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6532) · [cregex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:6532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_30b65a9b776c12cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6588)

  **Форма вызова [`cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6588):**

  ```lm2
  seq\stc\cregex_match_sv(input_re input_input input_match)
  ```

  **Реализация в заголовке:** [cregex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

  Источник: [cregex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_6f699756a2a890e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L6505)

  замените ввод const char* на замену, используя шаблон регулярного выражения

  **Форма вызова [`cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L6505):**

  ```lm2
  seq\stc\cregex_replace(input_re input_input input_replace)
  ```

  **Реализация в заголовке:** [cregex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6495)

  Источник: [cregex.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-146) · [Адаптер LMX: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6495) · [cregex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6495)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cfab0a381cc59115).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5776)

  **Форма вызова [`cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5776):**

  ```lm2
  seq\stc\cregex_replace_aio(input_pattern input_input input_replace)
  ```

  **Реализация в заголовке:** [cregex.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:5767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5767)

  Источник: [cregex.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:5767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5767)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_47e226c366e5bcec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L6135)

  заменить + скомпилировать шаблон RE и дополнительные argument

  **Форма вызова [`cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L6135):**

  ```lm2
  seq\stc\cregex_replace_aio_pro(input_pattern input_input input_replace input_count input_transform input_crflags)
  ```

  **Реализация C:** [cregex_prv.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1329)

  Источник: [cregex.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-153) · [Адаптер LMX: seq.lm2:6118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6118) · [cregex.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:6118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8713da8435ae9b33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6566)

  заменить ввод csview на замену, используя шаблон регулярного выражения

  **Форма вызова [`cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6566):**

  ```lm2
  seq\stc\cregex_replace_pro(input_re input_input input_replace input_count input_transform input_rflags)
  ```

  **Реализация C:** [cregex_prv.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1307)

  Источник: [cregex.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-142) · [Адаптер LMX: seq.lm2:6549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6549) · [cregex.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:6549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6549)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9bc40a34a2ded929).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

<a id="example-capi_db858b3d4647e394"></a>
#### Пример на LMX · `cregex_captures`

Скомпилируем регулярное выражение `(a)(b)`. Каждая пара скобок сохраняет часть совпадения. Добавим место и для совпадения целиком.

```lm2
MatchSlots:
    const: @seq\stc\cregex: expression
    return: int
    run:
        int: captures := seq\stc\cregex_captures(expression)
        return: captures + 1
```

Две группы и одно полное совпадение занимают три позиции.

[`cregex_captures`](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_db858b3d4647e394) · [Исходные данные](../../docs/core_catalog/bindings/base_stc.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/base_stc.help.lm2#L60)

**Практические примеры**

- [Выделить значение из представления строки](../../docs/core_catalog/bindings/help/base_stc.ru.md#scenario-more_data_stc_string_view)

### Изменяемые строки и объединение

| Аргументы | Назначение и использование |
| --- | --- |
| `arr`, `plist`, `props` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `s`, `c`, `str`, `p`, `n`, `sep`, `delimiter`, `fmt` | Изменяемая строка/её источник с длиной, разделитель объединения или формат. Для чтения передают поток и функцию чтения; offsets хранит найденные позиции. |

- [`seq\GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5209)

  Получите строковое свойство из группы свойств.

  **Результат:** значение свойства или `default_value`, если оно не установлено или не является строковым свойством.

  **Форма вызова [`SDL_GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5209):**

  ```lm2
  seq\sdl\GetStringProperty(input_props input_name input_default_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: эту function можно безопасно вызывать из любого thread, хотя возвращаемые данные не защищены и потенциально могут быть освобождены, если вы вызовете SDL_SetStringProperty() или SDL_ClearProperty() для этих свойств из другого thread.
  Если вам нужно избежать этого, используйте SDL_LockProperties() и SDL_UnlockProperties().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPropertyType
  са: SDL_HasProperty
  са: SDL_SetStringProperty

  </details>

  **Реализация C:** [SDL_properties.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_properties.c&lang=ru#line-542)

  Источник: [SDL_properties.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-407) · [Адаптер LMX: seq.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5198) · [SDL_properties.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-429) · [Адаптер LMX: seq.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5198)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3af3301dad4cf8e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetStringProperty](https://wiki.libsdl.org/SDL3/SDL_GetStringProperty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`seq\array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L306)

  Создайте новую string из apr_pool_t, содержащую объединенную последовательность подстрок, на которые ссылаются как на элементы внутри array. string будет пустой, если все подстроки пусты или имеют значение NULL или если в array нет элементов. Если sep не NUL, он будет вставлен между элементами в качестве разделителя.

  **Результат:** string, содержащая все данные array.

  **Форма вызова [`apr_array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L306):**

  ```lm2
  seq\apr\array_pstrcat(input_p input_arr input_sep)
  ```

  **Реализация C:** [apr_tables.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-229)

  Источник: [apr_tables.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-210) · [Адаптер LMX: seq.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-293) · [apr_tables.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-221) · [Адаптер LMX: seq.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-293)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f5b61bc87ddf3f13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`seq\kgetline`](../../docs/core_catalog/bindings/seq.lm2#L4024)

  **Форма вызова [`kgetline`](../../docs/core_catalog/bindings/seq.lm2#L4024):**

  ```lm2
  seq\klib\kgetline(input_s input_fgets input_fp)
  ```

  **Реализация C:** [kstring.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-109)

  Источник: [kstring.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-90) · [Адаптер LMX: seq.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dbe88944f6deb6a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:90 (klib: kgetline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-90) · [Адаптер LMX: seq.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4015)

- [`seq\kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L3174)

  **Форма вызова [`kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L3174):**

  ```lm2
  seq\klib\kmemmem(input__str input_n input__pat input_m input__prep)
  ```

  **Реализация C:** [kstring.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-176)

  Источник: [kstring.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0e467b574fbbaef6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:77 (klib: kmemmem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3161)

- [`seq\kputc`](../../docs/core_catalog/bindings/seq.lm2#L3360)

  **Форма вызова [`kputc`](../../docs/core_catalog/bindings/seq.lm2#L3360):**

  ```lm2
  seq\klib\kputc(input_c input_s)
  ```

  **Реализация C:** [knhx.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-110)

  **Реализация в заголовке:** [kstring.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

  Источник: [kstring.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6de02f8cf9193cdb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:154 (klib: kputc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

- [`seq\kputc_`](../../docs/core_catalog/bindings/seq.lm2#L3366)

  **Форма вызова [`kputc_`](../../docs/core_catalog/bindings/seq.lm2#L3366):**

  ```lm2
  seq\klib\kputc_(input_c input_s)
  ```

  **Реализация в заголовке:** [kstring.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-170) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

  Источник: [kstring.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-170) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_07c4cc335c91daa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:170 (klib: kputc_)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-170) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

- [`seq\kputl`](../../docs/core_catalog/bindings/seq.lm2#L3427)

  **Форма вызова [`kputl`](../../docs/core_catalog/bindings/seq.lm2#L3427):**

  ```lm2
  seq\klib\kputl(input_c input_s)
  ```

  **Реализация в заголовке:** [kstring.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-244) · [Адаптер LMX: seq.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3420)

  Источник: [kstring.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-244) · [Адаптер LMX: seq.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f932c72937b07ab7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:244 (klib: kputl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-244) · [Адаптер LMX: seq.lm2:3420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3420)

- [`seq\kputs`](../../docs/core_catalog/bindings/seq.lm2#L3112)

  **Форма вызова [`kputs`](../../docs/core_catalog/bindings/seq.lm2#L3112):**

  ```lm2
  seq\klib\kputs(input_p input_s)
  ```

  **Реализация в заголовке:** [kstring.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:3105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3105)

  Источник: [kstring.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:3105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1c72c7eb93234261).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:149 (klib: kputs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:3105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3105)

  <a id="scenario-more_data_klib_string"></a>
  **Собрать строку с числом и передать буфер**

  Динамическая строка kstring увеличивает буфер по мере добавления текста. Соберём имя датчика и его номер, затем отделим готовый буфер от структуры.

  ```lm3
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"

  KlibString:
      return: int
      run:
          seq\klib\kstring_t: text
          text\l := 0
          text\m := 0
          text\s := 0
          Standard\assert(seq\kputs("sensor-", @text) >= 0)
          Standard\assert(seq\kputw(42, @text) >= 0)
          Standard\assert(seq\ks_len(@text) = 9 && Standard\strcmp(seq\ks_str(@text), "sensor-42") = 0)
          @char: owned := seq\ks_release(@text)
          Standard\assert(owned != 0 && text\s = 0 && text\l = 0)
          Standard\puts(owned)
          Standard\free(owned)
          return: 0
  ```

  Проверим строку sensor-42 и длину 9. После ks_release структура пуста, а полученный буфер освобождает вызывающая сторона.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.lm3&lang=ru&ref=main#line-1)

- [`seq\kputsn`](../../docs/core_catalog/bindings/seq.lm2#L3062)

  **Форма вызова [`kputsn`](../../docs/core_catalog/bindings/seq.lm2#L3062):**

  ```lm2
  seq\klib\kputsn(input_p input_l input_s)
  ```

  **Реализация C — варианты исходников:** [knhx.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-98) · [kurl.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-469)

  **Реализация в заголовке:** [kstring.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:3053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3053)

  Источник: [kstring.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:3053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e625cb1e50973be8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:132 (klib: kputsn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:3053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3053)

- [`seq\kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L3188)

  **Форма вызова [`kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L3188):**

  ```lm2
  seq\klib\kputsn_(input_p input_l input_s)
  ```

  **Реализация в заголовке:** [kstring.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3179)

  Источник: [kstring.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_974312389bc596d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:185 (klib: kputsn_)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3179)

- [`seq\kputuw`](../../docs/core_catalog/bindings/seq.lm2#L4128)

  **Форма вызова [`kputuw`](../../docs/core_catalog/bindings/seq.lm2#L4128):**

  ```lm2
  seq\klib\kputuw(input_c input_s)
  ```

  **Реализация в заголовке:** [kstring.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-223) · [Адаптер LMX: seq.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4121)

  Источник: [kstring.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-223) · [Адаптер LMX: seq.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_efc48c116154e556).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:223 (klib: kputuw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-223) · [Адаптер LMX: seq.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4121)

- [`seq\kputw`](../../docs/core_catalog/bindings/seq.lm2#L3372)

  **Форма вызова [`kputw`](../../docs/core_catalog/bindings/seq.lm2#L3372):**

  ```lm2
  seq\klib\kputw(input_c input_s)
  ```

  **Реализация в заголовке:** [kstring.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-201) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

  Источник: [kstring.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-201) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_75c86f02252f7967).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:201 (klib: kputw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-201) · [Адаптер LMX: seq.lm2:3353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3353)

- [`seq\ks_len`](../../docs/core_catalog/bindings/seq.lm2#L4488)

  **Форма вызова [`ks_len`](../../docs/core_catalog/bindings/seq.lm2#L4488):**

  ```lm2
  seq\klib\ks_len(input_s)
  ```

  **Реализация в заголовке:** [kstring.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4483)

  Источник: [kstring.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dc2863b7a3402dba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:115 (klib: ks_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4483)

- [`seq\ks_release`](../../docs/core_catalog/bindings/seq.lm2#L4474)

  Передайте право владения базовым buffer чему-то другому (сделав это чем-то другим ответственным за его освобождение), оставив kstring_t пустым и готовым к использованию снова или готовым выйти за пределы области действия без необходимости использования free(str.s) для предотвращения утечки memory.

  **Форма вызова [`ks_release`](../../docs/core_catalog/bindings/seq.lm2#L4474):**

  ```lm2
  seq\klib\ks_release(input_s)
  ```

  **Реализация в заголовке:** [kstring.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4466)

  Источник: [kstring.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-120) · [Адаптер LMX: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4466) · [kstring.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_36e1c3ab5cc97d26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:124 (klib: ks_release)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4466)

- [`seq\ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L4036)

  **Форма вызова [`ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L4036):**

  ```lm2
  seq\klib\ks_resize(input_s input_size)
  ```

  <a id="worked-capi_98f45ffff194b0e9"></a>
  **Пример на LMX · `ks_resize`**

  Сверим ответ `ks_resize` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := seq\klib\ks_resize(s size)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [kstring.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:4029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4029)

  Источник: [kstring.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:4029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4029)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_98f45ffff194b0e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:96 (klib: ks_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:4029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4029)

- [`seq\ks_str`](../../docs/core_catalog/bindings/seq.lm2#L4479)

  **Форма вызова [`ks_str`](../../docs/core_catalog/bindings/seq.lm2#L4479):**

  ```lm2
  seq\klib\ks_str(input_s)
  ```

  **Реализация в заголовке:** [kstring.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4466)

  Источник: [kstring.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_285eea2cfa0cb52b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:110 (klib: ks_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:4466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4466)

- [`seq\ksplit`](../../docs/core_catalog/bindings/seq.lm2#L4010)

  Возвращает 's', разделенный разделителем, где *n — количество компонентов; NULL при сбое.

  **Форма вызова [`ksplit`](../../docs/core_catalog/bindings/seq.lm2#L4010):**

  ```lm2
  seq\klib\ksplit(input_s input_delimiter input_n)
  ```

  **Реализация в заголовке:** [kstring.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-270) · [Адаптер LMX: seq.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4000)

  Источник: [kstring.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-266) · [Адаптер LMX: seq.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4000) · [kstring.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-270) · [Адаптер LMX: seq.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e23b2bd51ed296f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:270 (klib: ksplit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-270) · [Адаптер LMX: seq.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4000)

- [`seq\ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3629)

  s должна быть string BE, завершающейся нулем; л = strlen(s)

  **Форма вызова [`ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3629):**

  ```lm2
  seq\klib\ksplit_core(input_s input_delimiter input__max input__offsets)
  ```

  **Реализация C:** [kstring.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-65)

  Источник: [kstring.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-64) · [kstring.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4777eee2fcedbe54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:74 (klib: ksplit_core)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3617)

- [`seq\ksprintf`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e)

  **Форма вызова `ksprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kstring.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-27)

  Источник: [kstring.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-73) · [Описание LMX: base_klib.lmx:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_592a35fedc146d3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:73 (klib: ksprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-73) · [Описание LMX: base_klib.lmx:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=ru#line-487)

- [`seq\kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L3018)

  **Форма вызова [`kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L3018):**

  ```lm2
  seq\klib\kstrnstr(input_str input_pat input_n input__prep)
  ```

  **Реализация C:** [kstring.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-202)

  Источник: [kstring.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-76) · [Адаптер LMX: seq.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bbdca4b3de7d1f52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:76 (klib: kstrnstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-76) · [Адаптер LMX: seq.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3007)

- [`seq\kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L3048)

  **Форма вызова [`kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L3048):**

  ```lm2
  seq\klib\kstrstr(input_str input_pat input__prep)
  ```

  **Реализация C:** [kstring.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-197)

  Источник: [kstring.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-75) · [Адаптер LMX: seq.lm2:3039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3039)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7bf61c60820554bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:75 (klib: kstrstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-75) · [Адаптер LMX: seq.lm2:3039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3039)

- [`seq\kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L3034)

  kstrtok() аналогичен strtok_r(), за исключением того, что строка не изменяется, а строка и sep могут быть NULL. В целях эффективности рекомендуется установить для обоих значение NULL в последующих вызовах, если sep не изменен.

  **Форма вызова [`kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L3034):**

  ```lm2
  seq\klib\kstrtok(input_str input_sep input_aux)
  ```

  **Реализация C:** [kstring.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-37)

  Источник: [kstring.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-79) · [Адаптер LMX: seq.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3023) · [kstring.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-83) · [Адаптер LMX: seq.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_9b363cdd80130acb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:83 (klib: kstrtok)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-83) · [Адаптер LMX: seq.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3023)

- [`seq\kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3995)

  **Форма вызова [`kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3995):**

  ```lm2
  seq\klib\kvsprintf(input_s input_fmt input_ap)
  ```

  **Реализация C:** [kstring.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-8)

  Источник: [kstring.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:3986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d7ffd06d948c0176).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: kstring.h:72 (klib: kvsprintf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:3986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3986)

- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2562)

  Адаптер LMX, MIT. Частная замена ISO C99  для вызовов strdup POSIX. Исходный код восходящего потока включается оболочкой только после стандартных заголовков.

  **Форма вызова [`lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2562):**

  ```lm2
  seq\klib\lmx_klib_strdup(input_s)
  ```

  **Реализация в заголовке:** [c99_strdup.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=ru#line-7) · [Адаптер LMX: seq.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2555)

  Источник: [c99_strdup.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=ru#line-1) · [Адаптер LMX: seq.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2555) · [c99_strdup.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=ru#line-7) · [Адаптер LMX: seq.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2555)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a3a5a0cc000bbc49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4851)

  использовать, когда значение представляет собой простую string (char*)

  **Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4851):**

  ```lm2
  seq\netcdf\ncproplistaddstring(input_plist input_key input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте string, завершающуюся нулем, в список свойств.
  Обертывает ncproplistaddbytes.
  Проплист берет на себя управление значением => не освобождать.

  </details>

  **Реализация C:** [ncproplist.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-203)

  Источник: [ncproplist.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-192) · [ncproplist.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:4840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4840)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_efb2ed75be6c2790).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
