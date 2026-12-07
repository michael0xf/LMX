# Строковые последовательности

Строковые последовательности — библиотеки Apache APR, klib, netCDF, SDL 3 и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2101) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4910) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L12) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4269) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4103) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-strings"></a>
## Строковые последовательности

Строковое представление задаёт диапазон без копирования, а изменяемая строка владеет своим буфером. Операции поиска и разбиения сохраняют эту разницу; cregex отдельно компилирует и применяет шаблон.

### Представления строк без копирования

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | Строковые views, строка/подстрока поиска и разделитель. View ссылается на исходные байты; их сохраняют на время использования представления. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Позиция/длина среза. U8pos/u8len измеряют кодовые точки UTF-8, обычные позиции views — байтовые участки; p1/p2 задают границы. |

- [`seq\csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L5528)

  csview — это строковое представление, не заканчивающееся нулем.

  **Форма вызова:**

  ```lm2
  seq\stc\csview_advance(it := input_it; u8pos := input_u8pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L23) · [csview.h:36](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d73ba06d5a316230).

- [`seq\csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L5113)

  iterator utf8

  **Форма вызова:**

  ```lm2
  seq\stc\csview_begin(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L108) · [csview.h:109](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3d136fae3eabdd3e).

- [`seq\csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6311)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_clear(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:48](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_01bb36a15bdac590).

- [`seq\csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L5156)

  ---- Вспомогательные function контейнера ----

  **Форма вызова:**

  ```lm2
  seq\stc\csview_cmp(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:141](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L141) · [csview.h:143](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4b3d9d7666f1931d).

- [`seq\csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L5454)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_contains(sv := input_sv; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:69](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d3f2372a5a2fcf13).

- [`seq\csview_end`](../../docs/core_catalog/bindings/seq.lm2#L5118)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_end(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:114](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5d64417bf3d54354).

- [`seq\csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L5460)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_ends_with(sv := input_sv; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:77](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ff9bba2b0e0578f8).

- [`seq\csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L5138)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_eq(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:149](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_15ed5985ac226be1).

- [`seq\csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L5466)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_equals(sv := input_sv; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:55](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_04ddced93b6bd8e3).

- [`seq\csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L4949)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_equals_sv(sv1 := input_sv1; sv2 := input_sv2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:52](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_24e075150bf3ea2e).

- [`seq\csview_find`](../../docs/core_catalog/bindings/seq.lm2#L5501)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_find(sv := input_sv; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:66](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_20db4cab7d6d259c).

- [`seq\csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L4967)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_find_sv(sv := input_sv; search := input_search)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:61](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1e7e1084a18d279c).

- [`seq\csview_from`](../../docs/core_catalog/bindings/seq.lm2#L5072)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_from(str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5d176f98dd5ad980).

- [`seq\csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L5162)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_icmp(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:163](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_fa601d4c0760af48).

- [`seq\csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L5472)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_iends_with(sv := input_sv; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:171](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cc02524c840fca3a).

- [`seq\csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L5144)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_ieq(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:160](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d9b68960329e4183).

- [`seq\csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L5478)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_iequals(sv := input_sv; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:157](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0c8577a3577edfec).

- [`seq\csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L4956)

  ---- регистронезависимо ----

  **Форма вызова:**

  ```lm2
  seq\stc\csview_iequals_sv(sv1 := input_sv1; sv2 := input_sv2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:152](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L152) · [csview.h:154](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3f771b71a4b7c883).

- [`seq\csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L4976)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_is_empty(sv := input_sv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:50](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b4c9b43d9ca46063).

- [`seq\csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L5484)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_istarts_with(sv := input_sv; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:166](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_657acf5241be31c7).

- [`seq\csview_next`](../../docs/core_catalog/bindings/seq.lm2#L6320)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_next(it := input_it)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:117](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b872d8deb60c3d3c).

- [`seq\csview_size`](../../docs/core_catalog/bindings/seq.lm2#L4990)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_size(sv := input_sv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:49](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b94c8d68fe07fb64).

- [`seq\csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L5403)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_slice(sv := input_sv; p1 := input_p1; p2 := input_p2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_387e1b17e88b626b).

- [`seq\csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L5490)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_starts_with(sv := input_sv; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:72](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_275877dc7eb8208f).

- [`seq\csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L5416)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_subview(sv := input_sv; pos := input_pos; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:82](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_752c9c7fd337df97).

- [`seq\csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L5429)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_subview_pro(sv := input_sv; pos := input_pos; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:37](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_583fb1001eb866f5).

- [`seq\csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L5367)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_tail(sv := input_sv; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:105](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aa7872e77a77c67f).

- [`seq\csview_token`](../../docs/core_catalog/bindings/seq.lm2#L5515)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_token(sv := input_sv; sep := input_sep; pos := input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:38](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5fce2c51790b68de).

- [`seq\csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L4928)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_trim(sv := input_sv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:102](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aec28bc82f1ddabd).

- [`seq\csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L4933)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_trim_end(sv := input_sv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_213874c493ba56e7).

- [`seq\csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L4938)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_trim_start(sv := input_sv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:96](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c326b2858b44109e).

- [`seq\csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L5389)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_u8_at(sv := input_sv; u8pos := input_u8pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:41](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0e643c6b67ea4204).

- [`seq\csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L5590)

  utf8

  **Форма вызова:**

  ```lm2
  seq\stc\csview_u8_from(str := input_str; u8pos := input_u8pos; u8len := input_u8len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:123](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L123) · [csview.h:124](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_745660c36cb4cebd).

- [`seq\csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L4995)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_u8_size(sv := input_sv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:127](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4a7b1db97cc467fa).

- [`seq\csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L5442)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_u8_subview(sv := input_sv; u8pos := input_u8pos; u8len := input_u8len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:39](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_653e4eea2dc7f258).

- [`seq\csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L5378)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_u8_tail(sv := input_sv; u8len := input_u8len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:40](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0b3dbbcd329b9350).

- [`seq\csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L4981)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_u8_valid(sv := input_sv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:130](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1cafc644f0651393).

- [`seq\csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L5575)

  **Форма вызова:**

  ```lm2
  seq\stc\csview_with_n(str := input_str; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [csview.h:45](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/csview.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3e2d0ff770cd8847).

- [`seq\zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L5940)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_advance(it := input_it; u8pos := input_u8pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:132](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_aa707f0518b2dce5).

- [`seq\zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L5173)

  iterator utf8

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_begin(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:116](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L116) · [zsview.h:118](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4bc26f6ed19700b1).

- [`seq\zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L6329)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_clear(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:40](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ae80b219be7f75b2).

- [`seq\zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L5216)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_cmp(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:144](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_313a8960ccc33efe).

- [`seq\zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L5891)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_contains(zs := input_zs; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:56](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ddef91d1870be468).

- [`seq\zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L5178)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_end(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:122](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_189a69e58ea3202f).

- [`seq\zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L5897)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_ends_with(zs := input_zs; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:64](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a31a14c088f2437a).

- [`seq\zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L5199)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_eq(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:147](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_de69d05c1d0a0a8b).

- [`seq\zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L5903)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_equals(zs := input_zs; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:46](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1e8b8d2dc389e58d).

- [`seq\zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L5880)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_find(zs := input_zs; search := input_search)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:51](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_4c22d142ffd86b50).

- [`seq\zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L5082)

  zsview — это строковое представление с нулевым завершением.

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_from(str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:24](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L24) · [zsview.h:38](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3cc4a3f619bb1c22).

- [`seq\zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L5807)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_from_pos(zs := input_zs; pos := input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:69](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0997938dae921cc8).

- [`seq\zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L5222)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_icmp(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:150](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_7dd94195be578dd7).

- [`seq\zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L5909)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_iends_with(zs := input_zs; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:164](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a18c1cc8219d39cc).

- [`seq\zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L5205)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_ieq(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:153](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_42b2fbbd775bb905).

- [`seq\zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L5916)

  ---- регистронезависимо ----

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_iequals(zs := input_zs; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:156](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L156) · [zsview.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a1cafb48086e35fb).

- [`seq\zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L5309)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_is_empty(zs := input_zs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:44](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_185bf56015495ce5).

- [`seq\zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L5922)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_istarts_with(zs := input_zs; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5e0d76d4cd08a870).

- [`seq\zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L6338)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_next(it := input_it)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:126](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_655c188e57b823e5).

- [`seq\zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L5332)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_size(zs := input_zs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:43](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8db705bcad6c6b45).

- [`seq\zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L5928)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_starts_with(zs := input_zs; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:59](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_abef0db42d236df5).

- [`seq\zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L5855)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_subview(zs := input_zs; pos := input_pos; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:74](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a5fa3b3065e55844).

- [`seq\zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L5323)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_sv(zs := input_zs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:41](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f49e0e27f4ddd469).

- [`seq\zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L5796)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_tail(zs := input_zs; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:80](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0b8daca597e9fd9e).

- [`seq\zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L5841)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_u8_at(zs := input_zs; u8pos := input_u8pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d8b997bdefb1b10c).

- [`seq\zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L5830)

  utf8

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_u8_from_pos(zs := input_zs; u8pos := input_u8pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:87](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L87) · [zsview.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9a099be311f3148f).

- [`seq\zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L5337)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_u8_size(zs := input_zs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:110](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_bc5903e309f36dba).

- [`seq\zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L5868)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_u8_subview(zs := input_zs; u8pos := input_u8pos; u8len := input_u8len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:100](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c0b7cdca53591efd).

- [`seq\zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L5818)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_u8_tail(zs := input_zs; u8len := input_u8len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:92](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8d2553e3a876bd47).

- [`seq\zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L5314)

  **Форма вызова:**

  ```lm2
  seq\stc\zsview_u8_valid(zs := input_zs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zsview.h:113](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/zsview.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_73054bf93fa29d78).

### Регулярные выражения

| Аргументы | Назначение и использование |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | Скомпилированный regex, шаблон/вход, массив совпадений и замена. Cflags/mflags/rflags разделяют настройки компиляции, поиска и замены; transform обрабатывает заменяемый фрагмент. |

- [`seq\cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L5102)

  количество групп захвата в шаблоне регулярного выражения, исключая захват полного совпадения (0)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_captures(re := input_re)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L108) · [cregex.h:109](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_db858b3d4647e394).

- [`seq\cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L6153)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_compile(re := input_re; pattern := input_pattern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3ec8f060c162d032).

- [`seq\cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6168)

  скомпилировать регулярное выражение по шаблону. в случае сбоя верните CREG_OK или отрицательный error code.

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_compile_pro(re := input_re; pattern := input_pattern; cflags := input_cflags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex_prv.c:1271](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/priv/cregex_prv.c#L1271) · [cregex.h:92](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_d90cde3232737fe3).

- [`seq\cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L6302)

  уничтожить регулярное выражение

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_drop(re := input_re)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:162](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L162) · [cregex.h:163](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_2b33d15869e33f3d).

- [`seq\cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L5063)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_from(pattern := input_pattern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:104](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_fe2b003e6a69ce59).

- [`seq\cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L5741)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_is_match(re := input_re; input := input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:123](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_a445887439b85bbc).

- [`seq\cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L5634)

  построить и вернуть регулярное выражение из шаблона. в случае сбоя верните CREG_OK или отрицательный error code.

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_make(pattern := input_pattern; cflags := input_cflags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:98](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L98) · [cregex.h:99](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_3b5387cc6267165d).

- [`seq\cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L5705)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_match(re := input_re; input := input_input; match := input_match)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:120](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_dd4c6120768043c4).

- [`seq\cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L5621)

  сопоставить + скомпилировать шаблон RE

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_match_aio(pattern := input_pattern; input := input_input; match := input_match)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:138](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L138) · [cregex.h:139](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9a4e35cc19ed9451).

- [`seq\cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L5712)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_match_next(re := input_re; input := input_input; match := input_match)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:134](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e29bd49cbf965bf6).

- [`seq\cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L5648)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_match_next_sv(re := input_re; input := input_input; match := input_match)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:126](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c712bd4a776fdb20).

- [`seq\cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L5729)

  верните CREG_OK, CREG_NOMATCH  или CREG_MATCHERROR.

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_match_pro(re := input_re; input := input_input; match := input_match; mflags := input_mflags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:112](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L112) · [cregex.h:113](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_30b65a9b776c12cd).

- [`seq\cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L5655)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_match_sv(re := input_re; input := input_input; match := input_match)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:115](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_6f699756a2a890e5).

- [`seq\cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L5691)

  замените ввод const char* на замену, используя шаблон регулярного выражения

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_replace(re := input_re; input := input_input; replace := input_replace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:146](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L146) · [cregex.h:147](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cfab0a381cc59115).

- [`seq\cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L5054)

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_replace_aio(pattern := input_pattern; input := input_input; replace := input_replace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:157](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_47e226c366e5bcec).

- [`seq\cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L5563)

  заменить + скомпилировать шаблон RE и дополнительные argument

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_replace_aio_pro(pattern := input_pattern; input := input_input; replace := input_replace; count := input_count; transform := input_transform; crflags := input_crflags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:153](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L153) · [cregex.h:154](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_8713da8435ae9b33).

- [`seq\cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L5676)

  заменить ввод csview на замену, используя шаблон регулярного выражения

  **Форма вызова:**

  ```lm2
  seq\stc\cregex_replace_pro(re := input_re; input := input_input; replace := input_replace; count := input_count; transform := input_transform; rflags := input_rflags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cregex.h:142](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L142) · [cregex.h:143](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cregex.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9bc40a34a2ded929).

<a id="example-capi_db858b3d4647e394"></a>
#### Шаблон вызова: `seq\cregex_captures`

Подсчёт явных захватывающих групп в (a)(b).

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_base_stc_readonly_cregex_ffa9f507e9: re
        return: int
        run:
            return: seq\cregex_captures(re := re)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `re` | A cregex successfully compiled from the exact pattern (a)(b) with default flags. |

Условия этого примера:

- Check compilation success and retain the regex program through the query; release it with cregex_drop afterward.

Проверка ожидает нативный результат: `2`.

[Пример LMX](../../docs/core_catalog/bindings/base_stc.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/base_stc.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

### Изменяемые строки и объединение

| Аргументы | Назначение и использование |
| --- | --- |
| `arr`, `plist`, `props` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `s`, `c`, `str`, `p`, `n`, `sep`, `delimiter`, `fmt` | Изменяемая строка/её источник с длиной, разделитель объединения или формат. Для чтения передают поток и функцию чтения; offsets хранит найденные позиции. |

- [`seq\GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L4520)

  Получите строковое свойство из группы свойств.

  **Результат:** значение свойства или `default_value`, если оно не установлено или не является строковым свойством.

  **Форма вызова:**

  ```lm2
  seq\sdl\GetStringProperty(props := input_props; name := input_name; default_value := input_default_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_properties.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L407) · [SDL_properties.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_properties.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3af3301dad4cf8e6).

- [`seq\array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L199)

  Создайте новую string из apr_pool_t, содержащую объединенную последовательность подстрок, на которые ссылаются как на элементы внутри array. string будет пустой, если все подстроки пусты или имеют значение NULL или если в array нет элементов. Если sep не NUL, он будет вставлен между элементами в качестве разделителя.

  **Результат:** string, содержащая все данные array.

  **Форма вызова:**

  ```lm2
  seq\apr\array_pstrcat(p := input_p; arr := input_arr; sep := input_sep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_tables.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L210) · [apr_tables.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f5b61bc87ddf3f13).

- [`seq\kgetline`](../../docs/core_catalog/bindings/seq.lm2#L3427)

  **Форма вызова:**

  ```lm2
  seq\klib\kgetline(s := input_s; fgets := input_fgets; fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dbe88944f6deb6a0).

- [`seq\kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L2815)

  **Форма вызова:**

  ```lm2
  seq\klib\kmemmem(_str := input__str; n := input_n; _pat := input__pat; m := input_m; _prep := input__prep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0e467b574fbbaef6).

- [`seq\kputc`](../../docs/core_catalog/bindings/seq.lm2#L2988)

  **Форма вызова:**

  ```lm2
  seq\klib\kputc(c := input_c; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:154](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6de02f8cf9193cdb).

- [`seq\kputc_`](../../docs/core_catalog/bindings/seq.lm2#L2994)

  **Форма вызова:**

  ```lm2
  seq\klib\kputc_(c := input_c; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_07c4cc335c91daa5).

- [`seq\kputl`](../../docs/core_catalog/bindings/seq.lm2#L2880)

  **Форма вызова:**

  ```lm2
  seq\klib\kputl(c := input_c; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:244](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f932c72937b07ab7).

- [`seq\kputs`](../../docs/core_catalog/bindings/seq.lm2#L2518)

  **Форма вызова:**

  ```lm2
  seq\klib\kputs(p := input_p; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:149](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1c72c7eb93234261).

- [`seq\kputsn`](../../docs/core_catalog/bindings/seq.lm2#L2506)

  **Форма вызова:**

  ```lm2
  seq\klib\kputsn(p := input_p; l := input_l; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:132](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e625cb1e50973be8).

- [`seq\kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L2829)

  **Форма вызова:**

  ```lm2
  seq\klib\kputsn_(p := input_p; l := input_l; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_974312389bc596d9).

- [`seq\kputuw`](../../docs/core_catalog/bindings/seq.lm2#L3508)

  **Форма вызова:**

  ```lm2
  seq\klib\kputuw(c := input_c; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:223](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_efc48c116154e556).

- [`seq\kputw`](../../docs/core_catalog/bindings/seq.lm2#L3000)

  **Форма вызова:**

  ```lm2
  seq\klib\kputw(c := input_c; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:201](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_75c86f02252f7967).

- [`seq\ks_len`](../../docs/core_catalog/bindings/seq.lm2#L3793)

  **Форма вызова:**

  ```lm2
  seq\klib\ks_len(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:115](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dc2863b7a3402dba).

- [`seq\ks_release`](../../docs/core_catalog/bindings/seq.lm2#L3779)

  Передайте право владения базовым buffer чему-то другому (сделав это чем-то другим ответственным за его освобождение), оставив kstring_t пустым и готовым к использованию снова или готовым выйти за пределы области действия без необходимости использования free(str.s) для предотвращения утечки memory.

  **Форма вызова:**

  ```lm2
  seq\klib\ks_release(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:120](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L120) · [kstring.h:124](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_36e1c3ab5cc97d26).

- [`seq\ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L3439)

  **Форма вызова:**

  ```lm2
  seq\klib\ks_resize(s := input_s; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:96](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_98f45ffff194b0e9).

- [`seq\ks_str`](../../docs/core_catalog/bindings/seq.lm2#L3784)

  **Форма вызова:**

  ```lm2
  seq\klib\ks_str(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:110](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_285eea2cfa0cb52b).

- [`seq\ksplit`](../../docs/core_catalog/bindings/seq.lm2#L3413)

  Возвращает 's', разделенный разделителем, где *n — количество компонентов; NULL при сбое.

  **Форма вызова:**

  ```lm2
  seq\klib\ksplit(s := input_s; delimiter := input_delimiter; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:266](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L266) · [kstring.h:270](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_e23b2bd51ed296f3).

- [`seq\ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L3496)

  s должна быть string BE, завершающейся нулем; л = strlen(s)

  **Форма вызова:**

  ```lm2
  seq\klib\ksplit_core(s := input_s; delimiter := input_delimiter; _max := input__max; _offsets := input__offsets)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.c:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.c#L64) · [kstring.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4777eee2fcedbe54).

- [`seq\ksprintf`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_592a35fedc146d3e)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [kstring.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_592a35fedc146d3e).

- [`seq\kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L2492)

  **Форма вызова:**

  ```lm2
  seq\klib\kstrnstr(str := input_str; pat := input_pat; n := input_n; _prep := input__prep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bbdca4b3de7d1f52).

- [`seq\kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L2476)

  **Форма вызова:**

  ```lm2
  seq\klib\kstrstr(str := input_str; pat := input_pat; _prep := input__prep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7bf61c60820554bc).

- [`seq\kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L2462)

  kstrtok() аналогичен strtok_r(), за исключением того, что строка не изменяется, а строка и sep могут быть NULL. В целях эффективности рекомендуется установить для обоих значение NULL в последующих вызовах, если sep не изменен.

  **Форма вызова:**

  ```lm2
  seq\klib\kstrtok(str := input_str; sep := input_sep; aux := input_aux)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L79) · [kstring.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_9b363cdd80130acb).

- [`seq\kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3398)

  **Форма вызова:**

  ```lm2
  seq\klib\kvsprintf(s := input_s; fmt := input_fmt; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kstring.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d7ffd06d948c0176).

- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L2186)

  Адаптер LMX, MIT. Частная замена ISO C99  для вызовов strdup POSIX. Исходный код восходящего потока включается оболочкой только после стандартных заголовков.

  **Форма вызова:**

  ```lm2
  seq\klib\lmx_klib_strdup(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [c99_strdup.h:1](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L1) · [c99_strdup.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L7)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a3a5a0cc000bbc49).

- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L4209)

  использовать, когда значение представляет собой простую string (char*)

  **Результат:** >= 0 в случае успеха, < 0 в случае неудачи.

  **Форма вызова:**

  ```lm2
  seq\netcdf\ncproplistaddstring(plist := input_plist; key := input_key; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncproplist.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L192) · [ncproplist.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_efb2ed75be6c2790).

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
