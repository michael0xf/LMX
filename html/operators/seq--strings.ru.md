# Строковые последовательности

Строковые последовательности — библиотеки Apache APR, klib, netCDF, SDL 3 и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_klib.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2470) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stc.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5665) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L11) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4955) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4771) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-strings"></a>
## Строковые последовательности

Строковое представление задаёт диапазон без копирования, а изменяемая строка владеет своим буфером. Операции поиска и разбиения сохраняют эту разницу; cregex отдельно компилирует и применяет шаблон.

### Представления строк без копирования

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | Строковые views, строка/подстрока поиска и разделитель. View ссылается на исходные байты; их сохраняют на время использования представления. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Позиция/длина среза. U8pos/u8len измеряют кодовые точки UTF-8, обычные позиции views — байтовые участки; p1/p2 задают границы. |

- [`seq.csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6176)

  csview — это строковое представление, не заканчивающееся нулем.

  **Форма вызова [`csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6176):**

  ```lm2
  seq.stc\csview_advance(input_it input_u8pos)
  ```

  **Реализация в заголовке:** [csview.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-183) · [LMX adapter: seq.lm2:6168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6168)

  Источник: [csview.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-23) · [LMX adapter: seq.lm2:6168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6168) · [csview.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-36) · [LMX adapter: seq.lm2:6168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d73ba06d5a316230).

  <a id="reading-method-capi_d73ba06d5a316230"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L6797)

  iterator utf8

  **Форма вызова [`csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L6797):**

  ```lm2
  seq.stc\csview_begin(input_self)
  ```

  **Реализация в заголовке:** [csview.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-109) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6791)

  Источник: [csview.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-108) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6791) · [csview.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-109) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6791)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3d136fae3eabdd3e).

  <a id="reading-method-capi_3d136fae3eabdd3e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6953)

  **Форма вызова [`csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6953):**

  ```lm2
  seq.stc\csview_clear(input_self)
  ```

  **Реализация в заголовке:** [csview.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-48) · [LMX adapter: seq.lm2:6949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6949)

  Источник: [csview.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-48) · [LMX adapter: seq.lm2:6949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6949)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_01bb36a15bdac590).

  <a id="reading-method-capi_01bb36a15bdac590"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L6822)

  ---- Вспомогательные function контейнера ----

  **Форма вызова [`csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L6822):**

  ```lm2
  seq.stc\csview_cmp(input_x input_y)
  ```

  **Реализация в заголовке:** [csview.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-143) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6815)

  Источник: [csview.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-141) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6815) · [csview.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-143) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6815)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4b3d9d7666f1931d).

  <a id="reading-method-capi_4b3d9d7666f1931d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6030)

  **Форма вызова [`csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6030):**

  ```lm2
  seq.stc\csview_contains(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-69) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  Источник: [csview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-69) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d3f2372a5a2fcf13).

  <a id="reading-method-capi_d3f2372a5a2fcf13"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_end`](../../docs/core_catalog/bindings/seq.lm2#L6802)

  **Форма вызова [`csview_end`](../../docs/core_catalog/bindings/seq.lm2#L6802):**

  ```lm2
  seq.stc\csview_end(input_self)
  ```

  **Реализация в заголовке:** [csview.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-114) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6791)

  Источник: [csview.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-114) · [LMX adapter: seq.lm2:6791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6791)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5d64417bf3d54354).

  <a id="reading-method-capi_5d64417bf3d54354"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6036)

  **Форма вызова [`csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6036):**

  ```lm2
  seq.stc\csview_ends_with(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-77) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  Источник: [csview.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-77) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ff9bba2b0e0578f8).

  <a id="reading-method-capi_ff9bba2b0e0578f8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L6838)

  **Форма вызова [`csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L6838):**

  ```lm2
  seq.stc\csview_eq(input_x input_y)
  ```

  **Реализация в заголовке:** [csview.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-149) · [LMX adapter: seq.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6832)

  Источник: [csview.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-149) · [LMX adapter: seq.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6832)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_15ed5985ac226be1).

  <a id="reading-method-capi_15ed5985ac226be1"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6042)

  **Форма вызова [`csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6042):**

  ```lm2
  seq.stc\csview_equals(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-55) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  Источник: [csview.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-55) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_04ddced93b6bd8e3).

  <a id="reading-method-capi_04ddced93b6bd8e3"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5763)

  **Форма вызова [`csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5763):**

  ```lm2
  seq.stc\csview_equals_sv(input_sv1 input_sv2)
  ```

  **Реализация в заголовке:** [csview.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-52) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5757)

  Источник: [csview.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-52) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_24e075150bf3ea2e).

  <a id="reading-method-capi_24e075150bf3ea2e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6019)

  **Форма вызова [`csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6019):**

  ```lm2
  seq.stc\csview_find(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-66) · [LMX adapter: seq.lm2:6012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6012)

  Источник: [csview.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-66) · [LMX adapter: seq.lm2:6012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6012)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_20db4cab7d6d259c).

  <a id="reading-method-capi_20db4cab7d6d259c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L5780)

  **Форма вызова [`csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L5780):**

  ```lm2
  seq.stc\csview_find_sv(input_sv input_search)
  ```

  **Реализация в заголовке:** [csview.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-61) · [LMX adapter: seq.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5774)

  Источник: [csview.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-61) · [LMX adapter: seq.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1e7e1084a18d279c).

  <a id="reading-method-capi_1e7e1084a18d279c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5714)

  **Форма вызова [`csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5714):**

  ```lm2
  seq.stc\csview_from(input_str)
  ```

  **Реализация в заголовке:** [csview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-43) · [LMX adapter: seq.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5709)

  Источник: [csview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-43) · [LMX adapter: seq.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5d176f98dd5ad980).

  <a id="reading-method-capi_5d176f98dd5ad980"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L6828)

  **Форма вызова [`csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L6828):**

  ```lm2
  seq.stc\csview_icmp(input_x input_y)
  ```

  **Реализация в заголовке:** [csview.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-163) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6815)

  Источник: [csview.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-163) · [LMX adapter: seq.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6815)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_fa601d4c0760af48).

  <a id="reading-method-capi_fa601d4c0760af48"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6048)

  **Форма вызова [`csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6048):**

  ```lm2
  seq.stc\csview_iends_with(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-171) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  Источник: [csview.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-171) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cc02524c840fca3a).

  <a id="reading-method-capi_cc02524c840fca3a"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L6844)

  **Форма вызова [`csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L6844):**

  ```lm2
  seq.stc\csview_ieq(input_x input_y)
  ```

  **Реализация в заголовке:** [csview.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-160) · [LMX adapter: seq.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6832)

  Источник: [csview.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-160) · [LMX adapter: seq.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6832)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d9b68960329e4183).

  <a id="reading-method-capi_d9b68960329e4183"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6054)

  **Форма вызова [`csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6054):**

  ```lm2
  seq.stc\csview_iequals(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-157) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  Источник: [csview.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-157) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0c8577a3577edfec).

  <a id="reading-method-capi_0c8577a3577edfec"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5770)

  ---- регистронезависимо ----

  **Форма вызова [`csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L5770):**

  ```lm2
  seq.stc\csview_iequals_sv(input_sv1 input_sv2)
  ```

  **Реализация в заголовке:** [csview.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-154) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5757)

  Источник: [csview.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-152) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5757) · [csview.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-154) · [LMX adapter: seq.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3f771b71a4b7c883).

  <a id="reading-method-capi_3f771b71a4b7c883"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L5803)

  **Форма вызова [`csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L5803):**

  ```lm2
  seq.stc\csview_is_empty(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-50) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5798)

  Источник: [csview.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-50) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5798)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b4c9b43d9ca46063).

  <a id="reading-method-capi_b4c9b43d9ca46063"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6060)

  **Форма вызова [`csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6060):**

  ```lm2
  seq.stc\csview_istarts_with(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-166) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  Источник: [csview.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-166) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_657acf5241be31c7).

  <a id="reading-method-capi_657acf5241be31c7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_next`](../../docs/core_catalog/bindings/seq.lm2#L6962)

  **Форма вызова [`csview_next`](../../docs/core_catalog/bindings/seq.lm2#L6962):**

  ```lm2
  seq.stc\csview_next(input_it)
  ```

  **Реализация в заголовке:** [csview.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-117) · [LMX adapter: seq.lm2:6958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6958)

  Источник: [csview.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-117) · [LMX adapter: seq.lm2:6958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6958)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b872d8deb60c3d3c).

  <a id="reading-method-capi_b872d8deb60c3d3c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_size`](../../docs/core_catalog/bindings/seq.lm2#L5789)

  **Форма вызова [`csview_size`](../../docs/core_catalog/bindings/seq.lm2#L5789):**

  ```lm2
  seq.stc\csview_size(input_sv)
  ```

  <a id="worked-capi_b94c8d68fe07fb64"></a>
  **Пример на LMX · `csview_size`**

  Соберём входные данные для `csview_size` в одном описании метода.

  ```lm2
  ReadCsviewSize:
      sv :seq.stc\csview
      return: seq.stc\isize
      run:
          return: seq.stc\csview_size(sv)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [csview.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-49) · [LMX adapter: seq.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5784)

  Источник: [csview.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-49) · [LMX adapter: seq.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b94c8d68fe07fb64).

  <a id="reading-method-capi_b94c8d68fe07fb64"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6127)

  **Форма вызова [`csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6127):**

  ```lm2
  seq.stc\csview_slice(input_sv input_p1 input_p2)
  ```

  **Реализация в заголовке:** [csview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-89) · [LMX adapter: seq.lm2:6119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6119)

  Источник: [csview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-89) · [LMX adapter: seq.lm2:6119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_387e1b17e88b626b).

  <a id="reading-method-capi_387e1b17e88b626b"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6066)

  **Форма вызова [`csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6066):**

  ```lm2
  seq.stc\csview_starts_with(input_sv input_str)
  ```

  **Реализация в заголовке:** [csview.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-72) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  Источник: [csview.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-72) · [LMX adapter: seq.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6023)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_275877dc7eb8208f).

  <a id="reading-method-capi_275877dc7eb8208f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6139)

  **Форма вызова [`csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6139):**

  ```lm2
  seq.stc\csview_subview(input_sv input_pos input_len)
  ```

  **Реализация в заголовке:** [csview.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-82) · [LMX adapter: seq.lm2:6131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6131)

  Источник: [csview.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-82) · [LMX adapter: seq.lm2:6131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_752c9c7fd337df97).

  <a id="reading-method-capi_752c9c7fd337df97"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6151)

  **Форма вызова [`csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6151):**

  ```lm2
  seq.stc\csview_subview_pro(input_sv input_pos input_n)
  ```

  **Реализация в заголовке:** [csview.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-193) · [LMX adapter: seq.lm2:6143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6143)

  Источник: [csview.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-37) · [LMX adapter: seq.lm2:6143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_583fb1001eb866f5).

  <a id="reading-method-capi_583fb1001eb866f5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6092)

  **Форма вызова [`csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6092):**

  ```lm2
  seq.stc\csview_tail(input_sv input_len)
  ```

  **Реализация в заголовке:** [csview.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-105) · [LMX adapter: seq.lm2:6085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6085)

  Источник: [csview.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-105) · [LMX adapter: seq.lm2:6085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6085)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aa7872e77a77c67f).

  <a id="reading-method-capi_aa7872e77a77c67f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6080)

  **Форма вызова [`csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6080):**

  ```lm2
  seq.stc\csview_token(input_sv input_sep input_pos)
  ```

  **Реализация в заголовке:** [csview.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-204) · [LMX adapter: seq.lm2:6071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6071)

  Источник: [csview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-38) · [LMX adapter: seq.lm2:6071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6071)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5fce2c51790b68de).

  <a id="reading-method-capi_5fce2c51790b68de"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L5743)

  **Форма вызова [`csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L5743):**

  ```lm2
  seq.stc\csview_trim(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-102) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5738)

  Источник: [csview.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-102) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aec28bc82f1ddabd).

  <a id="reading-method-capi_aec28bc82f1ddabd"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

  <a id="scenario-more_data_stc_string_view"></a>
  **Выделить значение из представления строки**

  Представление csview хранит адрес и длину текста без копирования. Уберём пробелы по краям и выделим значение после знака равенства.

  ```lm3
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"

  StcStringView:
      return: int
      run:
          input :[]char "  color=blue  \0"
          text :seq.stc\csview seq.csview_trim(seq.csview_from(@input[0]))
          split :seq.stc\isize seq.csview_find(text, "=")
          standard.assert(split = 5)
          value :seq.stc\csview seq.csview_subview(text, split + 1, text\size - split - 1)
          standard.assert(value\size = 4 && seq.csview_equals(value, "blue"))
          standard.assert(standard.strcmp(@input[0], "  color=blue  ") = 0)
          standard.puts("color: blue")
          return: 0
  ```

  Исходная строка остаётся прежней, а представление значения равно blue и занимает четыре байта. Все представления действительны, пока жив исходный текст.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.lm3&lang=ru&ref=main#line-1)

- [`seq.csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L5748)

  **Форма вызова [`csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L5748):**

  ```lm2
  seq.stc\csview_trim_end(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-99) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5738)

  Источник: [csview.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-99) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_213874c493ba56e7).

  <a id="reading-method-capi_213874c493ba56e7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L5753)

  **Форма вызова [`csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L5753):**

  ```lm2
  seq.stc\csview_trim_start(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-96) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5738)

  Источник: [csview.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-96) · [LMX adapter: seq.lm2:5738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c326b2858b44109e).

  <a id="reading-method-capi_c326b2858b44109e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6114)

  **Форма вызова [`csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6114):**

  ```lm2
  seq.stc\csview_u8_at(input_sv input_u8pos)
  ```

  **Реализация в заголовке:** [csview.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-231) · [LMX adapter: seq.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6107)

  Источник: [csview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-41) · [LMX adapter: seq.lm2:6107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0e643c6b67ea4204).

  <a id="reading-method-capi_0e643c6b67ea4204"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L5964)

  utf8

  **Форма вызова [`csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L5964):**

  ```lm2
  seq.stc\csview_u8_from(input_str input_u8pos input_u8len)
  ```

  **Реализация в заголовке:** [csview.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-124) · [LMX adapter: seq.lm2:5955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5955)

  Источник: [csview.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-123) · [LMX adapter: seq.lm2:5955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5955) · [csview.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-124) · [LMX adapter: seq.lm2:5955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5955)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_745660c36cb4cebd).

  <a id="reading-method-capi_745660c36cb4cebd"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5794)

  **Форма вызова [`csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5794):**

  ```lm2
  seq.stc\csview_u8_size(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-127) · [LMX adapter: seq.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5784)

  Источник: [csview.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-127) · [LMX adapter: seq.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4a7b1db97cc467fa).

  <a id="reading-method-capi_4a7b1db97cc467fa"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6163)

  **Форма вызова [`csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6163):**

  ```lm2
  seq.stc\csview_u8_subview(input_sv input_u8pos input_u8len)
  ```

  **Реализация в заголовке:** [csview.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-213) · [LMX adapter: seq.lm2:6155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6155)

  Источник: [csview.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-39) · [LMX adapter: seq.lm2:6155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6155)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_653e4eea2dc7f258).

  <a id="reading-method-capi_653e4eea2dc7f258"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6103)

  **Форма вызова [`csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6103):**

  ```lm2
  seq.stc\csview_u8_tail(input_sv input_u8len)
  ```

  **Реализация в заголовке:** [csview.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-223) · [LMX adapter: seq.lm2:6096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6096)

  Источник: [csview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-40) · [LMX adapter: seq.lm2:6096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6096)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0b3dbbcd329b9350).

  <a id="reading-method-capi_0b3dbbcd329b9350"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L5808)

  **Форма вызова [`csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L5808):**

  ```lm2
  seq.stc\csview_u8_valid(input_sv)
  ```

  **Реализация в заголовке:** [csview.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-130) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5798)

  Источник: [csview.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-130) · [LMX adapter: seq.lm2:5798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5798)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1cafc644f0651393).

  <a id="reading-method-capi_1cafc644f0651393"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L5934)

  **Форма вызова [`csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L5934):**

  ```lm2
  seq.stc\csview_with_n(input_str input_n)
  ```

  **Реализация в заголовке:** [csview.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-45) · [LMX adapter: seq.lm2:5927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5927)

  Источник: [csview.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-45) · [LMX adapter: seq.lm2:5927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3e2d0ff770cd8847).

  <a id="reading-method-capi_3e2d0ff770cd8847"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6671)

  **Форма вызова [`zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6671):**

  ```lm2
  seq.stc\zsview_advance(input_it input_u8pos)
  ```

  **Реализация в заголовке:** [zsview.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-132) · [LMX adapter: seq.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6664)

  Источник: [zsview.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-132) · [LMX adapter: seq.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6664)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aa707f0518b2dce5).

  <a id="reading-method-capi_aa707f0518b2dce5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L6865)

  iterator utf8

  **Форма вызова [`zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L6865):**

  ```lm2
  seq.stc\zsview_begin(input_self)
  ```

  **Реализация в заголовке:** [zsview.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-118) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

  Источник: [zsview.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-116) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859) · [zsview.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-118) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4bc26f6ed19700b1).

  <a id="reading-method-capi_4bc26f6ed19700b1"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6991)

  **Форма вызова [`zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6991):**

  ```lm2
  seq.stc\zsview_clear(input_self)
  ```

  **Реализация в заголовке:** [zsview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-40) · [LMX adapter: seq.lm2:6987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6987)

  Источник: [zsview.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-40) · [LMX adapter: seq.lm2:6987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ae80b219be7f75b2).

  <a id="reading-method-capi_ae80b219be7f75b2"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L6880)

  **Форма вызова [`zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L6880):**

  ```lm2
  seq.stc\zsview_cmp(input_x input_y)
  ```

  **Реализация в заголовке:** [zsview.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-144) · [LMX adapter: seq.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6874)

  Источник: [zsview.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-144) · [LMX adapter: seq.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6874)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_313a8960ccc33efe).

  <a id="reading-method-capi_313a8960ccc33efe"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6540)

  **Форма вызова [`zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6540):**

  ```lm2
  seq.stc\zsview_contains(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-56) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  Источник: [zsview.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-56) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ddef91d1870be468).

  <a id="reading-method-capi_ddef91d1870be468"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L6870)

  **Форма вызова [`zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L6870):**

  ```lm2
  seq.stc\zsview_end(input_self)
  ```

  **Реализация в заголовке:** [zsview.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-122) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

  Источник: [zsview.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-122) · [LMX adapter: seq.lm2:6859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_189a69e58ea3202f).

  <a id="reading-method-capi_189a69e58ea3202f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6546)

  **Форма вызова [`zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6546):**

  ```lm2
  seq.stc\zsview_ends_with(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-64) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  Источник: [zsview.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-64) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a31a14c088f2437a).

  <a id="reading-method-capi_a31a14c088f2437a"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L6896)

  **Форма вызова [`zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L6896):**

  ```lm2
  seq.stc\zsview_eq(input_x input_y)
  ```

  **Реализация в заголовке:** [zsview.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-147) · [LMX adapter: seq.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6890)

  Источник: [zsview.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-147) · [LMX adapter: seq.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_de69d05c1d0a0a8b).

  <a id="reading-method-capi_de69d05c1d0a0a8b"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6552)

  **Форма вызова [`zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6552):**

  ```lm2
  seq.stc\zsview_equals(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-46) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  Источник: [zsview.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-46) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1e8b8d2dc389e58d).

  <a id="reading-method-capi_1e8b8d2dc389e58d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6529)

  **Форма вызова [`zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6529):**

  ```lm2
  seq.stc\zsview_find(input_zs input_search)
  ```

  **Реализация в заголовке:** [zsview.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-51) · [LMX adapter: seq.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6522)

  Источник: [zsview.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-51) · [LMX adapter: seq.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4c22d142ffd86b50).

  <a id="reading-method-capi_4c22d142ffd86b50"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5733)

  zsview — это строковое представление с нулевым завершением.

  **Форма вызова [`zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5733):**

  ```lm2
  seq.stc\zsview_from(input_str)
  ```

  **Реализация в заголовке:** [zsview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-38) · [LMX adapter: seq.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5727)

  Источник: [zsview.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-24) · [LMX adapter: seq.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5727) · [zsview.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-38) · [LMX adapter: seq.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3cc4a3f619bb1c22).

  <a id="reading-method-capi_3cc4a3f619bb1c22"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6600)

  **Форма вызова [`zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6600):**

  ```lm2
  seq.stc\zsview_from_pos(input_zs input_pos)
  ```

  **Реализация в заголовке:** [zsview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-69) · [LMX adapter: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6593)

  Источник: [zsview.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-69) · [LMX adapter: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0997938dae921cc8).

  <a id="reading-method-capi_0997938dae921cc8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L6886)

  **Форма вызова [`zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L6886):**

  ```lm2
  seq.stc\zsview_icmp(input_x input_y)
  ```

  **Реализация в заголовке:** [zsview.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-150) · [LMX adapter: seq.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6874)

  Источник: [zsview.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-150) · [LMX adapter: seq.lm2:6874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6874)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_7dd94195be578dd7).

  <a id="reading-method-capi_7dd94195be578dd7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6558)

  **Форма вызова [`zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6558):**

  ```lm2
  seq.stc\zsview_iends_with(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-164) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  Источник: [zsview.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-164) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a18c1cc8219d39cc).

  <a id="reading-method-capi_a18c1cc8219d39cc"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L6902)

  **Форма вызова [`zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L6902):**

  ```lm2
  seq.stc\zsview_ieq(input_x input_y)
  ```

  **Реализация в заголовке:** [zsview.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-153) · [LMX adapter: seq.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6890)

  Источник: [zsview.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-153) · [LMX adapter: seq.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_42b2fbbd775bb905).

  <a id="reading-method-capi_42b2fbbd775bb905"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6565)

  ---- регистронезависимо ----

  **Форма вызова [`zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6565):**

  ```lm2
  seq.stc\zsview_iequals(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-158) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  Источник: [zsview.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-156) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533) · [zsview.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-158) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a1cafb48086e35fb).

  <a id="reading-method-capi_a1cafb48086e35fb"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7090)

  **Форма вызова [`zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7090):**

  ```lm2
  seq.stc\zsview_is_empty(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-44) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7085)

  Источник: [zsview.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-44) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_185bf56015495ce5).

  <a id="reading-method-capi_185bf56015495ce5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6571)

  **Форма вызова [`zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6571):**

  ```lm2
  seq.stc\zsview_istarts_with(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-161) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  Источник: [zsview.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-161) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5e0d76d4cd08a870).

  <a id="reading-method-capi_5e0d76d4cd08a870"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7000)

  **Форма вызова [`zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7000):**

  ```lm2
  seq.stc\zsview_next(input_it)
  ```

  **Реализация в заголовке:** [zsview.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-126) · [LMX adapter: seq.lm2:6996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6996)

  Источник: [zsview.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-126) · [LMX adapter: seq.lm2:6996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6996)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_655c188e57b823e5).

  <a id="reading-method-capi_655c188e57b823e5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7076)

  **Форма вызова [`zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7076):**

  ```lm2
  seq.stc\zsview_size(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-43) · [LMX adapter: seq.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7071)

  Источник: [zsview.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-43) · [LMX adapter: seq.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7071)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8db705bcad6c6b45).

  <a id="reading-method-capi_8db705bcad6c6b45"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6577)

  **Форма вызова [`zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6577):**

  ```lm2
  seq.stc\zsview_starts_with(input_zs input_str)
  ```

  **Реализация в заголовке:** [zsview.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-59) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  Источник: [zsview.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-59) · [LMX adapter: seq.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6533)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_abef0db42d236df5).

  <a id="reading-method-capi_abef0db42d236df5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6647)

  **Форма вызова [`zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6647):**

  ```lm2
  seq.stc\zsview_subview(input_zs input_pos input_len)
  ```

  **Реализация в заголовке:** [zsview.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-74) · [LMX adapter: seq.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6639)

  Источник: [zsview.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-74) · [LMX adapter: seq.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6639)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a5fa3b3065e55844).

  <a id="reading-method-capi_a5fa3b3065e55844"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7067)

  **Форма вызова [`zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7067):**

  ```lm2
  seq.stc\zsview_sv(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-41) · [LMX adapter: seq.lm2:7062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7062)

  Источник: [zsview.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-41) · [LMX adapter: seq.lm2:7062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7062)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f49e0e27f4ddd469).

  <a id="reading-method-capi_f49e0e27f4ddd469"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6589)

  **Форма вызова [`zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6589):**

  ```lm2
  seq.stc\zsview_tail(input_zs input_len)
  ```

  **Реализация в заголовке:** [zsview.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-80) · [LMX adapter: seq.lm2:6582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6582)

  Источник: [zsview.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-80) · [LMX adapter: seq.lm2:6582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0b8daca597e9fd9e).

  <a id="reading-method-capi_0b8daca597e9fd9e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6634)

  **Форма вызова [`zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6634):**

  ```lm2
  seq.stc\zsview_u8_at(input_zs input_u8pos)
  ```

  **Реализация в заголовке:** [zsview.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-103) · [LMX adapter: seq.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6627)

  Источник: [zsview.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-103) · [LMX adapter: seq.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6627)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d8b997bdefb1b10c).

  <a id="reading-method-capi_d8b997bdefb1b10c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6623)

  utf8

  **Форма вызова [`zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6623):**

  ```lm2
  seq.stc\zsview_u8_from_pos(input_zs input_u8pos)
  ```

  **Реализация в заголовке:** [zsview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-89) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6615)

  Источник: [zsview.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-87) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6615) · [zsview.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-89) · [LMX adapter: seq.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9a099be311f3148f).

  <a id="reading-method-capi_9a099be311f3148f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7081)

  **Форма вызова [`zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7081):**

  ```lm2
  seq.stc\zsview_u8_size(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-110) · [LMX adapter: seq.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7071)

  Источник: [zsview.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-110) · [LMX adapter: seq.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7071)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_bc5903e309f36dba).

  <a id="reading-method-capi_bc5903e309f36dba"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6659)

  **Форма вызова [`zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6659):**

  ```lm2
  seq.stc\zsview_u8_subview(input_zs input_u8pos input_u8len)
  ```

  **Реализация в заголовке:** [zsview.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-100) · [LMX adapter: seq.lm2:6651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6651)

  Источник: [zsview.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-100) · [LMX adapter: seq.lm2:6651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c0b7cdca53591efd).

  <a id="reading-method-capi_c0b7cdca53591efd"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6611)

  **Форма вызова [`zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6611):**

  ```lm2
  seq.stc\zsview_u8_tail(input_zs input_u8len)
  ```

  **Реализация в заголовке:** [zsview.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-92) · [LMX adapter: seq.lm2:6604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6604)

  Источник: [zsview.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-92) · [LMX adapter: seq.lm2:6604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8d2553e3a876bd47).

  <a id="reading-method-capi_8d2553e3a876bd47"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7095)

  **Форма вызова [`zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7095):**

  ```lm2
  seq.stc\zsview_u8_valid(input_zs)
  ```

  **Реализация в заголовке:** [zsview.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-113) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7085)

  Источник: [zsview.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-113) · [LMX adapter: seq.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_73054bf93fa29d78).

  <a id="reading-method-capi_73054bf93fa29d78"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

### Регулярные выражения

| Аргументы | Назначение и использование |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | Скомпилированный regex, шаблон/вход, массив совпадений и замена. Cflags/mflags/rflags разделяют настройки компиляции, поиска и замены; transform обрабатывает заменяемый фрагмент. |

- [`seq.cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L6786)

  количество групп захвата в шаблоне регулярного выражения, исключая захват полного совпадения (0)

  **Форма вызова [`cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L6786):**

  ```lm2
  seq.stc\cregex_captures(input_re)
  ```

  **Реализация C:** [cregex_prv.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1283)

  Источник: [cregex.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-108) · [LMX adapter: seq.lm2:6780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6780) · [cregex.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-109) · [LMX adapter: seq.lm2:6780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_db858b3d4647e394).

  <a id="reading-method-capi_db858b3d4647e394"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6502)

  **Форма вызова [`cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6502):**

  ```lm2
  seq.stc\cregex_compile(input_re input_pattern)
  ```

  **Реализация в заголовке:** [cregex.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-95) · [LMX adapter: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6495)

  Источник: [cregex.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-95) · [LMX adapter: seq.lm2:6495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6495)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3ec8f060c162d032).

  <a id="reading-method-capi_3ec8f060c162d032"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6517)

  скомпилировать регулярное выражение по шаблону. в случае сбоя верните CREG_OK или отрицательный error code.

  **Форма вызова [`cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6517):**

  ```lm2
  seq.stc\cregex_compile_pro(input_re input_pattern input_cflags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------- API function

  </details>

  **Реализация C:** [cregex_prv.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1276)

  Источник: [cregex_prv.c:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1271) · [cregex.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-92) · [LMX adapter: seq.lm2:6507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6507)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d90cde3232737fe3).

  <a id="reading-method-capi_d90cde3232737fe3"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L6944)

  уничтожить регулярное выражение

  **Форма вызова [`cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L6944):**

  ```lm2
  seq.stc\cregex_drop(input_re)
  ```

  **Реализация C:** [cregex_prv.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1340)

  Источник: [cregex.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-162) · [LMX adapter: seq.lm2:6939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6939) · [cregex.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-163) · [LMX adapter: seq.lm2:6939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6939)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_2b33d15869e33f3d).

  <a id="reading-method-capi_2b33d15869e33f3d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5705)

  **Форма вызова [`cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5705):**

  ```lm2
  seq.stc\cregex_from(input_pattern)
  ```

  **Реализация в заголовке:** [cregex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-104) · [LMX adapter: seq.lm2:5700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5700)

  Источник: [cregex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-104) · [LMX adapter: seq.lm2:5700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5700)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_fe2b003e6a69ce59).

  <a id="reading-method-capi_fe2b003e6a69ce59"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L6259)

  **Форма вызова [`cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L6259):**

  ```lm2
  seq.stc\cregex_is_match(input_re input_input)
  ```

  <a id="worked-capi_a445887439b85bbc"></a>
  **Пример на LMX · `cregex_is_match`**

  Сохраним ответ `cregex_is_match` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool seq.stc\cregex_is_match(re input)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [cregex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-123) · [LMX adapter: seq.lm2:6252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6252)

  Источник: [cregex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-123) · [LMX adapter: seq.lm2:6252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a445887439b85bbc).

  <a id="reading-method-capi_a445887439b85bbc"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L5922)

  построить и вернуть регулярное выражение из шаблона. в случае сбоя верните CREG_OK или отрицательный error code.

  **Форма вызова [`cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L5922):**

  ```lm2
  seq.stc\cregex_make(input_pattern input_cflags)
  ```

  **Реализация в заголовке:** [cregex.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-99) · [LMX adapter: seq.lm2:5914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5914)

  Источник: [cregex.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-98) · [LMX adapter: seq.lm2:5914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5914) · [cregex.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-99) · [LMX adapter: seq.lm2:5914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3b5387cc6267165d).

  <a id="reading-method-capi_3b5387cc6267165d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6287)

  **Форма вызова [`cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6287):**

  ```lm2
  seq.stc\cregex_match(input_re input_input input_match)
  ```

  **Реализация в заголовке:** [cregex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-120) · [LMX adapter: seq.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6278)

  Источник: [cregex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-120) · [LMX adapter: seq.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_dd4c6120768043c4).

  <a id="reading-method-capi_dd4c6120768043c4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L5887)

  сопоставить + скомпилировать шаблон RE

  **Форма вызова [`cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L5887):**

  ```lm2
  seq.stc\cregex_match_aio(input_pattern input_input input_match)
  ```

  **Реализация C:** [cregex_prv.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1298)

  Источник: [cregex.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-138) · [LMX adapter: seq.lm2:5878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5878) · [cregex.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-139) · [LMX adapter: seq.lm2:5878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9a4e35cc19ed9451).

  <a id="reading-method-capi_9a4e35cc19ed9451"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6295)

  **Форма вызова [`cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6295):**

  ```lm2
  seq.stc\cregex_match_next(input_re input_input input_match)
  ```

  **Реализация в заголовке:** [cregex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-134) · [LMX adapter: seq.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6278)

  Источник: [cregex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-134) · [LMX adapter: seq.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e29bd49cbf965bf6).

  <a id="reading-method-capi_e29bd49cbf965bf6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6349)

  **Форма вызова [`cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6349):**

  ```lm2
  seq.stc\cregex_match_next_sv(input_re input_input input_match)
  ```

  **Реализация в заголовке:** [cregex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-126) · [LMX adapter: seq.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6339)

  Источник: [cregex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-126) · [LMX adapter: seq.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c712bd4a776fdb20).

  <a id="reading-method-capi_c712bd4a776fdb20"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6312)

  верните CREG_OK, CREG_NOMATCH  или CREG_MATCHERROR.

  **Форма вызова [`cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6312):**

  ```lm2
  seq.stc\cregex_match_pro(input_re input_input input_match input_mflags)
  ```

  **Реализация C:** [cregex_prv.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1288)

  Источник: [cregex.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-112) · [LMX adapter: seq.lm2:6300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6300) · [cregex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-113) · [LMX adapter: seq.lm2:6300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_30b65a9b776c12cd).

  <a id="reading-method-capi_30b65a9b776c12cd"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6356)

  **Форма вызова [`cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6356):**

  ```lm2
  seq.stc\cregex_match_sv(input_re input_input input_match)
  ```

  **Реализация в заголовке:** [cregex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-115) · [LMX adapter: seq.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6339)

  Источник: [cregex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-115) · [LMX adapter: seq.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_6f699756a2a890e5).

  <a id="reading-method-capi_6f699756a2a890e5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L6273)

  замените ввод const char* на замену, используя шаблон регулярного выражения

  **Форма вызова [`cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L6273):**

  ```lm2
  seq.stc\cregex_replace(input_re input_input input_replace)
  ```

  **Реализация в заголовке:** [cregex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-147) · [LMX adapter: seq.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6264)

  Источник: [cregex.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-146) · [LMX adapter: seq.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6264) · [cregex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-147) · [LMX adapter: seq.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cfab0a381cc59115).

  <a id="reading-method-capi_cfab0a381cc59115"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5696)

  **Форма вызова [`cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5696):**

  ```lm2
  seq.stc\cregex_replace_aio(input_pattern input_input input_replace)
  ```

  **Реализация в заголовке:** [cregex.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-157) · [LMX adapter: seq.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5689)

  Источник: [cregex.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-157) · [LMX adapter: seq.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5689)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_47e226c366e5bcec).

  <a id="reading-method-capi_47e226c366e5bcec"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L5909)

  заменить + скомпилировать шаблон RE и дополнительные argument

  **Форма вызова [`cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L5909):**

  ```lm2
  seq.stc\cregex_replace_aio_pro(input_pattern input_input input_replace input_count input_transform input_crflags)
  ```

  **Реализация C:** [cregex_prv.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1329)

  Источник: [cregex.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-153) · [LMX adapter: seq.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5892) · [cregex.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-154) · [LMX adapter: seq.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8713da8435ae9b33).

  <a id="reading-method-capi_8713da8435ae9b33"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6334)

  заменить ввод csview на замену, используя шаблон регулярного выражения

  **Форма вызова [`cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6334):**

  ```lm2
  seq.stc\cregex_replace_pro(input_re input_input input_replace input_count input_transform input_rflags)
  ```

  **Реализация C:** [cregex_prv.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1307)

  Источник: [cregex.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-142) · [LMX adapter: seq.lm2:6317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6317) · [cregex.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-143) · [LMX adapter: seq.lm2:6317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9bc40a34a2ded929).

  <a id="reading-method-capi_9bc40a34a2ded929"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

<a id="example-capi_db858b3d4647e394"></a>
#### Пример на LMX · `cregex_captures`

Скомпилируем регулярное выражение `(a)(b)`. Каждая пара скобок сохраняет часть совпадения. Добавим место и для совпадения целиком.

```lm2
MatchSlots:
    const: expression :@seq.stc\cregex
    return: int
    run:
        captures :int seq.stc\cregex_captures(expression)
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

- [`seq.GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5160)

  Получите строковое свойство из группы свойств.

  **Результат:** значение свойства или `default_value`, если оно не установлено или не является строковым свойством.

  **Форма вызова [`SDL_GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5160):**

  ```lm2
  seq.sdl\GetStringProperty(input_props input_name input_default_value)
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

  Источник: [SDL_properties.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-407) · [LMX adapter: seq.lm2:5150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5150) · [SDL_properties.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_properties.h&lang=ru#line-429) · [LMX adapter: seq.lm2:5150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5150)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3af3301dad4cf8e6).

  <a id="reading-method-capi_3af3301dad4cf8e6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`seq.array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L305)

  Создайте новую string из apr_pool_t, содержащую объединенную последовательность подстрок, на которые ссылаются как на элементы внутри array. string будет пустой, если все подстроки пусты или имеют значение NULL или если в array нет элементов. Если sep не NUL, он будет вставлен между элементами в качестве разделителя.

  **Результат:** string, содержащая все данные array.

  **Форма вызова [`apr_array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L305):**

  ```lm2
  seq.apr\array_pstrcat(input_p input_arr input_sep)
  ```

  **Реализация C:** [apr_tables.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_tables.c&lang=ru#line-229)

  Источник: [apr_tables.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-210) · [LMX adapter: seq.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-292) · [apr_tables.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_tables.h&lang=ru#line-221) · [LMX adapter: seq.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f5b61bc87ddf3f13).

  <a id="reading-method-capi_f5b61bc87ddf3f13"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`seq.kgetline`](../../docs/core_catalog/bindings/seq.lm2#L3701)

  **Форма вызова [`kgetline`](../../docs/core_catalog/bindings/seq.lm2#L3701):**

  ```lm2
  seq.klib\kgetline(input_s input_fgets input_fp)
  ```

  **Реализация C:** [kstring.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-109)

  Источник: [kstring.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-90) · [LMX adapter: seq.lm2:3692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dbe88944f6deb6a0).

  <a id="reading-method-capi_dbe88944f6deb6a0"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L2863)

  **Форма вызова [`kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L2863):**

  ```lm2
  seq.klib\kmemmem(input__str input_n input__pat input_m input__prep)
  ```

  **Реализация C:** [kstring.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-176)

  Источник: [kstring.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-77) · [LMX adapter: seq.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0e467b574fbbaef6).

  <a id="reading-method-capi_0e467b574fbbaef6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kputc`](../../docs/core_catalog/bindings/seq.lm2#L3044)

  **Форма вызова [`kputc`](../../docs/core_catalog/bindings/seq.lm2#L3044):**

  ```lm2
  seq.klib\kputc(input_c input_s)
  ```

  **Реализация C:** [knhx.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-110)

  **Реализация в заголовке:** [kstring.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-154) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3037)

  Источник: [kstring.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-154) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6de02f8cf9193cdb).

  <a id="reading-method-capi_6de02f8cf9193cdb"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kputc_`](../../docs/core_catalog/bindings/seq.lm2#L3050)

  **Форма вызова [`kputc_`](../../docs/core_catalog/bindings/seq.lm2#L3050):**

  ```lm2
  seq.klib\kputc_(input_c input_s)
  ```

  **Реализация в заголовке:** [kstring.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-170) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3037)

  Источник: [kstring.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-170) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_07c4cc335c91daa5).

  <a id="reading-method-capi_07c4cc335c91daa5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kputl`](../../docs/core_catalog/bindings/seq.lm2#L3109)

  **Форма вызова [`kputl`](../../docs/core_catalog/bindings/seq.lm2#L3109):**

  ```lm2
  seq.klib\kputl(input_c input_s)
  ```

  **Реализация в заголовке:** [kstring.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-244) · [LMX adapter: seq.lm2:3102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3102)

  Источник: [kstring.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-244) · [LMX adapter: seq.lm2:3102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f932c72937b07ab7).

  <a id="reading-method-capi_f932c72937b07ab7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kputs`](../../docs/core_catalog/bindings/seq.lm2#L2802)

  **Форма вызова [`kputs`](../../docs/core_catalog/bindings/seq.lm2#L2802):**

  ```lm2
  seq.klib\kputs(input_p input_s)
  ```

  **Реализация в заголовке:** [kstring.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-149) · [LMX adapter: seq.lm2:2795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2795)

  Источник: [kstring.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-149) · [LMX adapter: seq.lm2:2795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2795)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1c72c7eb93234261).

  <a id="reading-method-capi_1c72c7eb93234261"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

  <a id="scenario-more_data_klib_string"></a>
  **Собрать строку с числом и передать буфер**

  Динамическая строка kstring увеличивает буфер по мере добавления текста. Соберём имя датчика и его номер, затем отделим готовый буфер от структуры.

  ```lm3
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"

  KlibString:
      return: int
      run:
          text :seq.klib\kstring_t
          text\l := 0
          text\m := 0
          text\s := 0
          standard.assert(seq.kputs("sensor-", @text) >= 0)
          standard.assert(seq.kputw(42, @text) >= 0)
          standard.assert(seq.ks_len(@text) = 9 && standard.strcmp(seq.ks_str(@text), "sensor-42") = 0)
          owned :@char seq.ks_release(@text)
          standard.assert(owned != 0 && text\s = 0 && text\l = 0)
          standard.puts(owned)
          standard.free(owned)
          return: 0
  ```

  Проверим строку sensor-42 и длину 9. После ks_release структура пуста, а полученный буфер освобождает вызывающая сторона.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.lm3&lang=ru&ref=main#line-1)

- [`seq.kputsn`](../../docs/core_catalog/bindings/seq.lm2#L2753)

  **Форма вызова [`kputsn`](../../docs/core_catalog/bindings/seq.lm2#L2753):**

  ```lm2
  seq.klib\kputsn(input_p input_l input_s)
  ```

  **Реализация C — варианты исходников:** [knhx.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-98) · [kurl.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-469)

  **Реализация в заголовке:** [kstring.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-132) · [LMX adapter: seq.lm2:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2744)

  Источник: [kstring.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-132) · [LMX adapter: seq.lm2:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2744)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e625cb1e50973be8).

  <a id="reading-method-capi_e625cb1e50973be8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L2877)

  **Форма вызова [`kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L2877):**

  ```lm2
  seq.klib\kputsn_(input_p input_l input_s)
  ```

  **Реализация в заголовке:** [kstring.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-185) · [LMX adapter: seq.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2868)

  Источник: [kstring.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-185) · [LMX adapter: seq.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2868)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_974312389bc596d9).

  <a id="reading-method-capi_974312389bc596d9"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kputuw`](../../docs/core_catalog/bindings/seq.lm2#L3804)

  **Форма вызова [`kputuw`](../../docs/core_catalog/bindings/seq.lm2#L3804):**

  ```lm2
  seq.klib\kputuw(input_c input_s)
  ```

  **Реализация в заголовке:** [kstring.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-223) · [LMX adapter: seq.lm2:3797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3797)

  Источник: [kstring.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-223) · [LMX adapter: seq.lm2:3797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_efc48c116154e556).

  <a id="reading-method-capi_efc48c116154e556"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kputw`](../../docs/core_catalog/bindings/seq.lm2#L3056)

  **Форма вызова [`kputw`](../../docs/core_catalog/bindings/seq.lm2#L3056):**

  ```lm2
  seq.klib\kputw(input_c input_s)
  ```

  **Реализация в заголовке:** [kstring.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-201) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3037)

  Источник: [kstring.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-201) · [LMX adapter: seq.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_75c86f02252f7967).

  <a id="reading-method-capi_75c86f02252f7967"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ks_len`](../../docs/core_catalog/bindings/seq.lm2#L4162)

  **Форма вызова [`ks_len`](../../docs/core_catalog/bindings/seq.lm2#L4162):**

  ```lm2
  seq.klib\ks_len(input_s)
  ```

  **Реализация в заголовке:** [kstring.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-115) · [LMX adapter: seq.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4157)

  Источник: [kstring.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-115) · [LMX adapter: seq.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dc2863b7a3402dba).

  <a id="reading-method-capi_dc2863b7a3402dba"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ks_release`](../../docs/core_catalog/bindings/seq.lm2#L4148)

  Передайте право владения базовым buffer чему-то другому (сделав это чем-то другим ответственным за его освобождение), оставив kstring_t пустым и готовым к использованию снова или готовым выйти за пределы области действия без необходимости использования free(str.s) для предотвращения утечки memory.

  **Форма вызова [`ks_release`](../../docs/core_catalog/bindings/seq.lm2#L4148):**

  ```lm2
  seq.klib\ks_release(input_s)
  ```

  **Реализация в заголовке:** [kstring.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-124) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4140)

  Источник: [kstring.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-120) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4140) · [kstring.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-124) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_36e1c3ab5cc97d26).

  <a id="reading-method-capi_36e1c3ab5cc97d26"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L3713)

  **Форма вызова [`ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L3713):**

  ```lm2
  seq.klib\ks_resize(input_s input_size)
  ```

  <a id="worked-capi_98f45ffff194b0e9"></a>
  **Пример на LMX · `ks_resize`**

  Сверим ответ `ks_resize` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := seq.klib\ks_resize(s size), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [kstring.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-96) · [LMX adapter: seq.lm2:3706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3706)

  Источник: [kstring.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-96) · [LMX adapter: seq.lm2:3706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3706)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_98f45ffff194b0e9).

  <a id="reading-method-capi_98f45ffff194b0e9"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ks_str`](../../docs/core_catalog/bindings/seq.lm2#L4153)

  **Форма вызова [`ks_str`](../../docs/core_catalog/bindings/seq.lm2#L4153):**

  ```lm2
  seq.klib\ks_str(input_s)
  ```

  **Реализация в заголовке:** [kstring.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-110) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4140)

  Источник: [kstring.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-110) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_285eea2cfa0cb52b).

  <a id="reading-method-capi_285eea2cfa0cb52b"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ksplit`](../../docs/core_catalog/bindings/seq.lm2#L3687)

  Возвращает 's', разделенный разделителем, где *n — количество компонентов; NULL при сбое.

  **Форма вызова [`ksplit`](../../docs/core_catalog/bindings/seq.lm2#L3687):**

  ```lm2
  seq.klib\ksplit(input_s input_delimiter input_n)
  ```

  **Реализация в заголовке:** [kstring.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-270) · [LMX adapter: seq.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3677)

  Источник: [kstring.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-266) · [LMX adapter: seq.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3677) · [kstring.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-270) · [LMX adapter: seq.lm2:3677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3677)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e23b2bd51ed296f3).

  <a id="reading-method-capi_e23b2bd51ed296f3"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3307)

  s должна быть string BE, завершающейся нулем; л = strlen(s)

  **Форма вызова [`ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3307):**

  ```lm2
  seq.klib\ksplit_core(input_s input_delimiter input__max input__offsets)
  ```

  **Реализация C:** [kstring.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-65)

  Источник: [kstring.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-64) · [kstring.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-74) · [LMX adapter: seq.lm2:3295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4777eee2fcedbe54).

  <a id="reading-method-capi_4777eee2fcedbe54"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ksprintf`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e)

  **Форма вызова `ksprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kstring.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-27)

  Источник: [kstring.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-73) · [Описание LMX: base_klib.lmx:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_592a35fedc146d3e).

  <a id="reading-method-capi_592a35fedc146d3e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L2711)

  **Форма вызова [`kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L2711):**

  ```lm2
  seq.klib\kstrnstr(input_str input_pat input_n input__prep)
  ```

  **Реализация C:** [kstring.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-202)

  Источник: [kstring.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-76) · [LMX adapter: seq.lm2:2701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2701)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bbdca4b3de7d1f52).

  <a id="reading-method-capi_bbdca4b3de7d1f52"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L2739)

  **Форма вызова [`kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L2739):**

  ```lm2
  seq.klib\kstrstr(input_str input_pat input__prep)
  ```

  **Реализация C:** [kstring.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-197)

  Источник: [kstring.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-75) · [LMX adapter: seq.lm2:2731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2731)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7bf61c60820554bc).

  <a id="reading-method-capi_7bf61c60820554bc"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L2726)

  kstrtok() аналогичен strtok_r(), за исключением того, что строка не изменяется, а строка и sep могут быть NULL. В целях эффективности рекомендуется установить для обоих значение NULL в последующих вызовах, если sep не изменен.

  **Форма вызова [`kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L2726):**

  ```lm2
  seq.klib\kstrtok(input_str input_sep input_aux)
  ```

  **Реализация C:** [kstring.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-37)

  Источник: [kstring.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-79) · [LMX adapter: seq.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2716) · [kstring.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-83) · [LMX adapter: seq.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_9b363cdd80130acb).

  <a id="reading-method-capi_9b363cdd80130acb"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3672)

  **Форма вызова [`kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3672):**

  ```lm2
  seq.klib\kvsprintf(input_s input_fmt input_ap)
  ```

  **Реализация C:** [kstring.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-8)

  Источник: [kstring.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-72) · [LMX adapter: seq.lm2:3663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3663)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d7ffd06d948c0176).

  <a id="reading-method-capi_d7ffd06d948c0176"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2543)

  LMX adapter, MIT. Частная замена ISO C99  для вызовов strdup POSIX. Исходный код восходящего потока включается оболочкой только после стандартных заголовков.

  **Форма вызова [`lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2543):**

  ```lm2
  seq.klib\lmx_klib_strdup(input_s)
  ```

  **Реализация в заголовке:** [c99_strdup.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=ru#line-7) · [LMX adapter: seq.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2536)

  Источник: [c99_strdup.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=ru#line-1) · [LMX adapter: seq.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2536) · [c99_strdup.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=ru#line-7) · [LMX adapter: seq.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2536)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a3a5a0cc000bbc49).

  <a id="reading-method-capi_a3a5a0cc000bbc49"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4805)

  использовать, когда значение представляет собой простую string (char*)

  **Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова [`ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4805):**

  ```lm2
  seq.netcdf\ncproplistaddstring(input_plist input_key input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте string, завершающуюся нулем, в список свойств.
  Обертывает ncproplistaddbytes.
  Проплист берет на себя управление значением => не освобождать.

  </details>

  **Реализация C:** [ncproplist.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-203)

  Источник: [ncproplist.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncproplist.c&lang=ru#line-192) · [ncproplist.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncproplist.h&lang=ru#line-105) · [LMX adapter: seq.lm2:4795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4795)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_efb2ed75be6c2790).

  <a id="reading-method-capi_efb2ed75be6c2790"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
