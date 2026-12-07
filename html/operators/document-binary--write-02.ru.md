# Кодирование и запись — 2

Кодирование и запись — библиотеки CMP, MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L604) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2466) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L7227) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-write"></a>
## Кодирование и запись

Кодер последовательно записывает значения и границы контейнеров. После массива или map закрывают его вложенность, затем завершают кодирование и получают фактический диапазон выходных байтов.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `size`, `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L1428)

  Записывает карту в бэкэнд.

  **Форма вызова [`cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L1428):**

  ```lm2
  document\binary\cmp\cmp_write_map(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:223](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L223) · [cmp.h:224](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_587d1535266d2638).

- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L1371)

  **Форма вызова [`cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L1371):**

  ```lm2
  document\binary\cmp\cmp_write_map16(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:443](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_24493c349a6ed228).

- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L1434)

  **Форма вызова [`cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L1434):**

  ```lm2
  document\binary\cmp\cmp_write_map32(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:444](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_dd7be8ae41042fa6).

- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L6524)

  Завершает запись array.

  **Форма вызова [`mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L6524):**

  ```lm2
  document\binary\mpack\mpack_finish_array(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:731](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L731) · [mpack-writer.h:742](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L742)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d71cbb29de71125c).

- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L6542)

  Заканчивает писать карту.

  **Форма вызова [`mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L6542):**

  ```lm2
  document\binary\mpack\mpack_finish_map(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:747](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L747) · [mpack-writer.h:758](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9e61dcedef2fc997).

- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5619)

  Открывает array.

  **Форма вызова [`mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5619):**

  ```lm2
  document\binary\mpack\mpack_start_array(input_writer input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:676](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L676) · [mpack-writer.h:688](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fb45552f692c8c72).

- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5634)

  Открывает карту.

  **Форма вызова [`mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5634):**

  ```lm2
  document\binary\mpack\mpack_start_map(input_writer input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:690](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L690) · [mpack-writer.h:706](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bd2f290699c30e4c).

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `writer`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `b`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L1584)

  **Форма вызова [`cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L1584):**

  ```lm2
  document\binary\cmp\cmp_write_float(input_ctx input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:418](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_03a5dad719bd7c3b).

- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L945)

  Записывает integer со знаком в серверную часть

  **Форма вызова [`cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L945):**

  ```lm2
  document\binary\cmp\cmp_write_integer(input_ctx input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:150](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L150) · [cmp.h:151](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c92bc0c0b3b53402).

- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L920)

  **Форма вызова [`cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L920):**

  ```lm2
  document\binary\cmp\cmp_write_s16(input_ctx input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:407](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1fbec8cea52790c4).

- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L932)

  **Форма вызова [`cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L932):**

  ```lm2
  document\binary\cmp\cmp_write_s32(input_ctx input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:408](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_25953c1b0b0d750b).

- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L956)

  **Форма вызова [`cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L956):**

  ```lm2
  document\binary\cmp\cmp_write_s64(input_ctx input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:409](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3d24718fc35f3030).

- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L974)

  **Форма вызова [`cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L974):**

  ```lm2
  document\binary\cmp\cmp_write_s8(input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:406](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_50867ca57f36e0f1).

- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L1348)

  **Форма вызова [`cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L1348):**

  ```lm2
  document\binary\cmp\cmp_write_u16(input_ctx input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:413](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_58d3858325613e12).

- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L1389)

  **Форма вызова [`cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L1389):**

  ```lm2
  document\binary\cmp\cmp_write_u32(input_ctx input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:414](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_21fdd4ba2f3b4552).

- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L1469)

  **Форма вызова [`cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L1469):**

  ```lm2
  document\binary\cmp\cmp_write_u64(input_ctx input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:415](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_043abc8fada47c4b).

- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L1512)

  **Форма вызова [`cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L1512):**

  ```lm2
  document\binary\cmp\cmp_write_u8(input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:412](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cb8543a1759378ee).

- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L1495)

  Записывает unsigned значение char на серверную часть как boolean значение. Это полезно, если вы используете в своем приложении другой boolean type.

  **Форма вызова [`cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L1495):**

  ```lm2
  document\binary\cmp\cmp_write_u8_as_bool(input_ctx input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:176](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L176) · [cmp.h:180](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ddda511c45fb181c).

- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1481)

  Записывает integer без знака на серверную часть

  **Форма вызова [`cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1481):**

  ```lm2
  document\binary\cmp\cmp_write_uinteger(input_ctx input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:153](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L153) · [cmp.h:154](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_5ad8b72c153de5cf).

- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L3770)

  **Форма вызова [`mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L3770):**

  ```lm2
  document\binary\mpack\mpack_print_append(input_print input_data input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:728](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L728)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_09c5fbd06acc061d).

- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L3757)

  **Форма вызова [`mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L3757):**

  ```lm2
  document\binary\mpack\mpack_print_append_cstr(input_print input_cstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:730](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_efe7902cc6c20e57).

- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L5896)

  **Форма вызова [`mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L5896):**

  ```lm2
  document\binary\mpack\mpack_store_double(input_p input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:986](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_29274a4e3c6cc227).

- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L5907)

  **Форма вызова [`mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L5907):**

  ```lm2
  document\binary\mpack\mpack_store_float(input_p input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:974](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_25aa60895af49d20).

- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L5852)

  **Форма вызова [`mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L5852):**

  ```lm2
  document\binary\mpack\mpack_store_u16(input_p input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:897](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L897)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ba6a49ea38e2fdb1).

- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L5863)

  **Форма вызова [`mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L5863):**

  ```lm2
  document\binary\mpack\mpack_store_u32(input_p input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:908](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L908)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4a1f90953d74d6e5).

- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L5874)

  **Форма вызова [`mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L5874):**

  ```lm2
  document\binary\mpack\mpack_store_u64(input_p input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:921](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L921)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e1353552cf7bf3d9).

- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L5885)

  **Форма вызова [`mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L5885):**

  ```lm2
  document\binary\mpack\mpack_store_u8(input_p input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:892](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2020525d38ffc6af).

- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L5207)

  Записывает boolean значение.

  **Форма вызова [`mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L5207):**

  ```lm2
  document\binary\mpack\mpack_write_bool(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:618](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L618) · [mpack-writer.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_835683f852b2a7d8).

- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L5718)

  Пишет double.

  **Форма вызова [`mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L5718):**

  ```lm2
  document\binary\mpack\mpack_write_double(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:611](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L611) · [mpack-writer.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7442950fa35fd528).

- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L5730)

  Пишет float.

  **Форма вызова [`mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L5730):**

  ```lm2
  document\binary\mpack\mpack_write_float(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:603](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L603) · [mpack-writer.h:604](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3e6baab94dd58df6).

- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L5261)

  Записывает integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L5261):**

  ```lm2
  document\binary\mpack\mpack_write_int(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:571](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L571) · [mpack-writer.h:572](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0bd2ec2bd48cd56d).

- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5676)

  Записывает double из необработанного uint64_t.

  **Форма вызова [`mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5676):**

  ```lm2
  document\binary\mpack\mpack_write_raw_double(input_writer input_raw_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L614) · [mpack-writer.h:615](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c7f5cd4217023529).

- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5653)

  Записывает float из необработанного uint32_t.

  **Форма вызова [`mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5653):**

  ```lm2
  document\binary\mpack\mpack_write_raw_float(input_writer input_raw_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L606) · [mpack-writer.h:607](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cfb729cd54ec5cb6).

- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L5607)

  Записывает 16-битное integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L5607):**

  ```lm2
  document\binary\mpack\mpack_write_u16(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:579](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L579) · [mpack-writer.h:580](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d89ddcc75333315a).

- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5664)

  Записывает 32-битное integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5664):**

  ```lm2
  document\binary\mpack\mpack_write_u32(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:582](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L582) · [mpack-writer.h:583](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2b697484f272de59).

- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5687)

  Записывает 64-битное integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5687):**

  ```lm2
  document\binary\mpack\mpack_write_u64(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:585](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L585) · [mpack-writer.h:586](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L586)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2b40115b7786d8fa).

- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5706)

  Записывает 8-битное integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5706):**

  ```lm2
  document\binary\mpack\mpack_write_u8(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:576](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L576) · [mpack-writer.h:577](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b442bbd42e269639).

- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5694)

  Записывает integer без знака в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5694):**

  ```lm2
  document\binary\mpack\mpack_write_uint(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:588](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L588) · [mpack-writer.h:589](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_93efe0fac0270d80).

- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L7689)

  Закодируйте значение float, чтобы оно выглядело в закодированном сообщении как double.

  **Форма вызова [`pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L7689):**

  ```lm2
  document\binary\nanopb\pb_encode_float_as_double(input_stream input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:179](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L179) · [pb_encode.h:181](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_4d8e57d91903814f).

- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L7539)

  Закодируйте integer в зигзагообразном format сварта. Это работает для sint32 и sint64.

  **Форма вызова [`pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L7539):**

  ```lm2
  document\binary\nanopb\pb_encode_svarint(input_stream input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:157](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L157) · [pb_encode.h:160](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_80b46ca6f04d3e98).

- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L7676)

  Закодируйте integer в format varint. Это работает для type field bool, enum, int32, int64, uint32 и uint64.

  **Форма вызова [`pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L7676):**

  ```lm2
  document\binary\nanopb\pb_encode_varint(input_stream input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:149](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L149) · [pb_encode.h:152](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_c147d1fb808842eb).

<a id="example-capi_c147d1fb808842eb"></a>
#### Шаблон вызова: `document\binary\pb_encode_varint`

Кодирование беззнакового числа 150 в двухбайтовый varint Protocol Buffers.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.pb_ostream_t: stream
        c.uint64_t: value
        return: c.bool
        run:
            return: document\binary\pb_encode_varint(stream value)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `stream` | A writable pb_ostream_t created with pb_ostream_from_buffer over a live two-byte output buffer, reset before each test. |
| `value` | `150` — Unsigned integer to encode. |

Условия этого примера:

- Keep stream and buffer alive through the call and verify bytes_written = 2 and output bytes [150, 1] after successful encoding.

Проверка ожидает нативный результат: `1`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the bytes produced in stream. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[150, 1]` |
| Read the actual stream bytes_written field after encoding. | `2` |

[Пример LMX](../../docs/core_catalog/bindings/archives_nanopb.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/archives_nanopb.help.lm2#L83)

Статус исполнения проверок: `NOT_RUN`.

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `exttype`, `tag`, `wiretype`, `field_number`, `field` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `buffer` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L991)

  **Форма вызова [`cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L991):**

  ```lm2
  document\binary\cmp\cmp_write_fixext16_marker(input_ctx input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:454](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b4e503628c013b0a).

- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L997)

  **Форма вызова [`cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L997):**

  ```lm2
  document\binary\cmp\cmp_write_fixext1_marker(input_ctx input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:446](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ba41197947096747).

- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1043)

  **Форма вызова [`cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1043):**

  ```lm2
  document\binary\cmp\cmp_write_fixext2(input_ctx input_type input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:449](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2a800ce247d9cbdc).

- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1003)

  **Форма вызова [`cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1003):**

  ```lm2
  document\binary\cmp\cmp_write_fixext2_marker(input_ctx input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:448](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7af59ec3d236ee05).

- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1050)

  **Форма вызова [`cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1050):**

  ```lm2
  document\binary\cmp\cmp_write_fixext4(input_ctx input_type input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:451](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_bbaa73d8af176a04).

- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1009)

  **Форма вызова [`cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1009):**

  ```lm2
  document\binary\cmp\cmp_write_fixext4_marker(input_ctx input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:450](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f799e18d25c89f2f).

- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1057)

  **Форма вызова [`cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1057):**

  ```lm2
  document\binary\cmp\cmp_write_fixext8(input_ctx input_type input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:453](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d4609ac2e34c47af).

- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1015)

  **Форма вызова [`cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1015):**

  ```lm2
  document\binary\cmp\cmp_write_fixext8_marker(input_ctx input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:452](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1a28b87a4ad856e7).

- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L1226)

  **Форма вызова [`cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L1226):**

  ```lm2
  document\binary\cmp\cmp_write_fixstr(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:423](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_4d65966295a18e77).

- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L1547)

  **Форма вызова [`cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L1547):**

  ```lm2
  document\binary\cmp\cmp_write_fixstr_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:422](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cee901a9b04e0b15).

- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L2198)

  Записывает NULL на серверную часть.

  **Форма вызова [`cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L2198):**

  ```lm2
  document\binary\cmp\cmp_write_nil(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:164](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L164) · [cmp.h:165](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8a6b8dfd0594c33f).

- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L1195)

  Записывает string в серверную часть; согласно спецификации MessagePack, это должно быть закодировано с использованием UTF-8, , но CMP оставляет эту работу программисту.

  **Форма вызова [`cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L1195):**

  ```lm2
  document\binary\cmp\cmp_write_str(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:182](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L182) · [cmp.h:186](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d98cbbd83f8b4c6f).

- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L1179)

  **Форма вызова [`cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L1179):**

  ```lm2
  document\binary\cmp\cmp_write_str16(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:427](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_82f40d3ba4b38e2a).

- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L1377)

  **Форма вызова [`cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L1377):**

  ```lm2
  document\binary\cmp\cmp_write_str16_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:426](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9345929c8d49aee0).

- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L1202)

  **Форма вызова [`cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L1202):**

  ```lm2
  document\binary\cmp\cmp_write_str32(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:429](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3313000eb1c39f14).

- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L1440)

  **Форма вызова [`cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L1440):**

  ```lm2
  document\binary\cmp\cmp_write_str32_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:428](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9b05a96305eddb4b).

- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L1233)

  **Форма вызова [`cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L1233):**

  ```lm2
  document\binary\cmp\cmp_write_str8(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:425](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c63e11c28651fd46).

- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L1553)

  **Форма вызова [`cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L1553):**

  ```lm2
  document\binary\cmp\cmp_write_str8_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:424](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8096cbc1ca38e988).

- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L1448)

  Записывает строковый маркер в серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

  **Форма вызова [`cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L1448):**

  ```lm2
  document\binary\cmp\cmp_write_str_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:196](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L196) · [cmp.h:200](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_43010949c1792447).

- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L1457)

  Записывает строковый маркер в серверную часть. Это полезно, если вы записываете данные порциями, а не по одному. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack. В этом случае не предполагается никакого кодирования, но это не имеет значения.

  **Форма вызова [`cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L1457):**

  ```lm2
  document\binary\cmp\cmp_write_str_marker_v4(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:202](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L202) · [cmp.h:209](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1eeba44b5b193d99).

- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L1212)

  Записывает string в серверную часть. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack. В этом случае не предполагается никакого кодирования, но это не имеет значения.

  **Форма вызова [`cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L1212):**

  ```lm2
  document\binary\cmp\cmp_write_str_v4(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:188](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L188) · [cmp.h:194](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_49aca786596f7d3c).

- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L6530)

  Завершает запись двоичного объекта.

  **Форма вызова [`mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L6530):**

  ```lm2
  document\binary\mpack\mpack_finish_bin(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:1039](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1039) · [mpack-writer.h:1050](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1050)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7ccd7367ff5cd067).

- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L6536)

  Завершает запись двоичного объекта расширенного type.

  **Форма вызова [`mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L6536):**

  ```lm2
  document\binary\mpack\mpack_finish_ext(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:1055](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1055) · [mpack-writer.h:1068](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1068)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2a8809877d0dec24).

- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L6548)

  Завершает запись string.

  **Форма вызова [`mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L6548):**

  ```lm2
  document\binary\mpack\mpack_finish_str(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:1024](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1024) · [mpack-writer.h:1035](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1035)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9b51951e7af6ef4c).

- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5627)

  Открывает двоичный объект. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_bin().

  **Форма вызова [`mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5627):**

  ```lm2
  document\binary\mpack\mpack_start_bin(input_writer input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:979](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L979) · [mpack-writer.h:984](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ff07501cb1ac410a).

- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L5330)

  Открывает type расширения. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_ext().

  **Форма вызова [`mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L5330):**

  ```lm2
  document\binary\mpack\mpack_start_ext(input_writer input_exttype input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:987](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L987) · [mpack-writer.h:997](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L997)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e3ccc3e330654e04).

- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5642)

  Открывает string. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_str().

  **Форма вызова [`mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5642):**

  ```lm2
  document\binary\mpack\mpack_start_str(input_writer input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:966](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L966) · [mpack-writer.h:977](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L977)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bb8280610c50e2db).

- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L5411)

  Записывает двоичный объект.

  **Форма вызова [`mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L5411):**

  ```lm2
  document\binary\mpack\mpack_write_bin(input_writer input_data input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:930](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L930) · [mpack-writer.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L938)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_41bdf82b81018ad8).

- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L5460)

  Записывает часть byte для string, двоичного объекта или type расширения, который был открыт mpack_write_tag() или одной из function mpack_start_*().

  **Форма вызова [`mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L5460):**

  ```lm2
  document\binary\mpack\mpack_write_bytes(input_writer input_data input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:1000](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1000) · [mpack-writer.h:1022](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1022)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_82bdb2ab5af035be).

- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L5342)

  Записывает string, завершающуюся нулем. (Нулевой терминатор не записывается.)

  **Форма вызова [`mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L5342):**

  ```lm2
  document\binary\mpack\mpack_write_cstr(input_writer input_cstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L874) · [mpack-writer.h:885](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L885)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b07f3659922b6d07).

- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5350)

  Записывает string с нулевым завершением или нулевой узел, если данный pointer cstr равен NULL. (Нулевой терминатор не записывается.)

  **Форма вызова [`mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5350):**

  ```lm2
  document\binary\mpack\mpack_write_cstr_or_nil(input_writer input_cstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:887](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L887) · [mpack-writer.h:899](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L899)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7fa961f4f87b4eae).

- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L5315)

  Записывает type расширения.

  **Форма вызова [`mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L5315):**

  ```lm2
  document\binary\mpack\mpack_write_ext(input_writer input_exttype input_data input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:941](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L941) · [mpack-writer.h:954](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2229d4f1c281bfe2).

- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L6560)

  Пишет ноль.

  **Форма вызова [`mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L6560):**

  ```lm2
  document\binary\mpack\mpack_write_nil(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:627](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L627) · [mpack-writer.h:628](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cefc3dba276d9ec8).

- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L5446)

  Напишите предварительно закодированный object пакета сообщений.

  **Форма вызова [`mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L5446):**

  ```lm2
  document\binary\mpack\mpack_write_object_bytes(input_writer input_data input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:630](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L630) · [mpack-writer.h:631](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_23fd96a6c4aba9f1).

- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L5424)

  Пишет string.

  **Форма вызова [`mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L5424):**

  ```lm2
  document\binary\mpack\mpack_write_str(input_writer input_str input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.c:1244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.c#L1244) · [mpack-writer.h:846](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L846)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1fa06c4dd09eba00).

- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L5492)

  Записывает заголовок object MessagePack (тег MPack).

  **Форма вызова [`mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L5492):**

  ```lm2
  document\binary\mpack\mpack_write_tag(input_writer input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:532](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L532) · [mpack-writer.h:548](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_41db42b324b84b29).

- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L5504)

  Записывает timestamp.

  **Форма вызова [`mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L5504):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp_struct(input_writer input_timestamp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:657](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L657) · [mpack-writer.h:662](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L662)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c315c6bcdba2c294).

- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5357)

  Записывает string с нулевым завершением, гарантируя, что она действительна. UTF-8. (Нулевой терминатор не записывается.)

  **Форма вызова [`mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5357):**

  ```lm2
  document\binary\mpack\mpack_write_utf8_cstr(input_writer input_cstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:901](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L901) · [mpack-writer.h:913](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L913)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4dad4c2af4a596f6).

- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5365)

  Записывает string с нулевым завершением, гарантируя, что она действительна UTF-8, или записывает ноль, если данный pointer cstr равен NULL. (Нулевой терминатор не записывается.)

  **Форма вызова [`mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5365):**

  ```lm2
  document\binary\mpack\mpack_write_utf8_cstr_or_nil(input_writer input_cstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:915](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L915) · [mpack-writer.h:928](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L928)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f3f8c85f230e598b).

- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L6480)

  Возвращает пользовательский context для callback записи.

  **Форма вызова [`mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L6480):**

  ```lm2
  document\binary\mpack\mpack_writer_context(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:394](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L394) · [mpack-writer.h:400](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ab9d21f22d7f79c3).

- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6464)

  Очищает модуль записи MPack, очищая и закрывая базовый stream, если таковой имеется. Возвращает окончательное состояние ошибки средства записи.

  **Форма вызова [`mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6464):**

  ```lm2
  document\binary\mpack\mpack_writer_destroy(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L330) · [mpack-writer.h:356](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1feed7fdf766ac83).

- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L5742)

  Устанавливает пользовательский pointer для передачи в callback средства записи, такие как сброс или удаление.

  **Форма вызова [`mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L5742):**

  ```lm2
  document\binary\mpack\mpack_writer_set_context(input_writer input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L381) · [mpack-writer.h:390](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8bf1978dceba90f3).

- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L5797)

  **Форма вызова [`mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L5797):**

  ```lm2
  document\binary\mpack\mpack_writer_track_bytes(input_writer input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:199](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_93abca2121690913).

- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L7569)

  Закодируйте field type string или byte. Для string передайте strlen(s) в качестве размера.

  **Форма вызова [`pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L7569):**

  ```lm2
  document\binary\nanopb\pb_encode_string(input_stream input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L165) · [pb_encode.h:166](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_485f0b4ddeac7324).

- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L7663)

  Закодируйте заголовок field, указав type провода вручную. Вам нужно использовать это, если вы хотите записать упакованные array из field callback.

  **Форма вызова [`pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L7663):**

  ```lm2
  document\binary\nanopb\pb_encode_tag(input_stream input_wiretype input_field_number)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:145](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L145) · [pb_encode.h:147](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_a54e4a7cd9436da1).

- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L7583)

  Кодируйте заголовок field на основе type и номера field, определенных в structure field. Вызовите это из callback перед записью содержимого field.

  **Форма вызова [`pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L7583):**

  ```lm2
  document\binary\nanopb\pb_encode_tag_for_field(input_stream input_field)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:141](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L141) · [pb_encode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_cc645e2bce8325eb).

- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7277)

  Создайте output stream для записи в buffer memory. Количество записанных byte можно узнать в потокеstream.bytes_written после кодирования сообщения.

  **Форма вызова [`pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7277):**

  ```lm2
  document\binary\nanopb\pb_ostream_from_buffer(input_buf input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:107](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L107) · [pb_encode.h:114](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_8176051447849d37).

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L1541)

  **Форма вызова [`cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L1541):**

  ```lm2
  document\binary\cmp\cmp_write_fixmap(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:442](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_36a44cbd4e0e9502).

- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L968)

  **Форма вызова [`cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L968):**

  ```lm2
  document\binary\cmp\cmp_write_nfix(input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:403](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d96adb997b6fc456).

- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1246)

  Записывает object в бэкэнд

  **Форма вызова [`cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1246):**

  ```lm2
  document\binary\cmp\cmp_write_object(input_ctx input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:236](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L236) · [cmp.h:237](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d9ddecef8467c90d).

- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1254)

  Записывает object на серверную часть. Это позволяет избежать использования маркера STR8, который не поддерживается MessagePack v4, версией, реализованной многими другими библиотеками MessagePack.

  **Форма вызова [`cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1254):**

  ```lm2
  document\binary\cmp\cmp_write_object_v4(input_ctx input_obj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:239](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L239) · [cmp.h:244](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_48b11c380099c404).

- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L1506)

  **Форма вызова [`cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L1506):**

  ```lm2
  document\binary\cmp\cmp_write_pfix(input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:402](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_eedd40dad7a83583).

- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L980)

  **Форма вызова [`cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L980):**

  ```lm2
  document\binary\cmp\cmp_write_sfix(input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:405](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c8ff0112bfdd724f).

- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L2204)

  Пишет правду на серверную часть

  **Форма вызова [`cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L2204):**

  ```lm2
  document\binary\cmp\cmp_write_true(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:167](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L167) · [cmp.h:168](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b8a09e70b3398efd).

- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L1518)

  **Форма вызова [`cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L1518):**

  ```lm2
  document\binary\cmp\cmp_write_ufix(input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:411](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2ac5310d4e9e3df0).

- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L2653)

  Начинает создавать array.

  **Форма вызова [`mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L2653):**

  ```lm2
  document\binary\mpack\mpack_build_array(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:763](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L763) · [mpack-writer.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L781)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7f5fd06cbe309516).

- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L2659)

  Начинает строить карту.

  **Форма вызова [`mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L2659):**

  ```lm2
  document\binary\mpack\mpack_build_map(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:783](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L783) · [mpack-writer.h:821](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L821)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_67770a2733cdbc24).

- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L6513)

  **Форма вызова [`mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L6513):**

  ```lm2
  document\binary\mpack\mpack_builder_compound_pop(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:719](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L719)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bdc3b3e486d7cbc8).

- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L6518)

  **Форма вызова [`mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L6518):**

  ```lm2
  document\binary\mpack\mpack_builder_compound_push(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:708](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_733a67333bb950fd).

- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L2665)

  Завершает строящийся array.

  **Форма вызова [`mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L2665):**

  ```lm2
  document\binary\mpack\mpack_complete_array(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:823](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L823) · [mpack-writer.h:828](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L828)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2f54a3195e816cc1).

- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L2671)

  Завершает построение карты.

  **Форма вызова [`mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L2671):**

  ```lm2
  document\binary\mpack\mpack_complete_map(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:830](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L830) · [mpack-writer.h:835](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2e869dc675c38adb).

- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L5516)

  Завершает запись данного составного type.

  **Форма вызова [`mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L5516):**

  ```lm2
  document\binary\mpack\mpack_finish_type(input_writer input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:1073](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1073) · [mpack-writer.h:1082](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1082)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_614d576dd6da1bd1).

- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L5808)

  **Форма вызова [`mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L5808):**

  ```lm2
  document\binary\mpack\mpack_store_i16(input_p input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:943](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L943)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_75dca7baaf3576b1).

- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L5819)

  **Форма вызова [`mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L5819):**

  ```lm2
  document\binary\mpack\mpack_store_i32(input_p input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:944](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L944)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e721a25d72d990e1).

- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L5830)

  **Форма вызова [`mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L5830):**

  ```lm2
  document\binary\mpack\mpack_store_i64(input_p input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:945](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L945)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f13c67308d97362f).

- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L5841)

  **Форма вызова [`mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L5841):**

  ```lm2
  document\binary\mpack\mpack_store_i8(input_p input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:942](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L942)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2596d32edeebfe11).

- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/document.lm2#L5288)

  Универсальные средства записи C++ для примитивных значений

  **Форма вызова [`mpack_write`](../../docs/core_catalog/bindings/document.lm2#L5288):**

  ```lm2
  document\binary\mpack\mpack_write(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:1176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1176) · [mpack-writer.h:1185](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f0839668df1a57fa).

- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L6554)

  Записывает boolean значение со значением false.

  **Форма вызова [`mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L6554):**

  ```lm2
  document\binary\mpack\mpack_write_false(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:624](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L624) · [mpack-writer.h:625](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f67947729fefdee6).

- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L5219)

  Записывает 16-битное integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L5219):**

  ```lm2
  document\binary\mpack\mpack_write_i16(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:562](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L562) · [mpack-writer.h:563](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e47410e655b94d05).

- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L5231)

  Записывает 32-битное integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L5231):**

  ```lm2
  document\binary\mpack\mpack_write_i32(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:565](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L565) · [mpack-writer.h:566](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c1eafd5678fd8bab).

- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L5254)

  Записывает 64-битное integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L5254):**

  ```lm2
  document\binary\mpack\mpack_write_i64(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:568](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L568) · [mpack-writer.h:569](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a9a9b202f7e51c5b).

- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L5299)

  Записывает 8-битное integer в наиболее эффективной доступной упаковке.

  **Форма вызова [`mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L5299):**

  ```lm2
  document\binary\mpack\mpack_write_i8(input_writer input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:559](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L559) · [mpack-writer.h:560](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0fce32f512f6b486).

- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L5397)

  Универсальная запись C++ для пар ключ-значение

  **Форма вызова [`mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L5397):**

  ```lm2
  document\binary\mpack\mpack_write_kv(input_writer input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:1237](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1237) · [mpack-writer.h:1239](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1239)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b53f1222a57a609b).

- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5275)

  Записывает timestamp.

  **Форма вызова [`mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5275):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp(input_writer input_seconds input_nanoseconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:634](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L634) · [mpack-writer.h:643](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7b216b4948881c38).

- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5243)

  Записывает метку времени с заданным количеством секунд (и нулевыми наносекундами).

  **Форма вызова [`mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5243):**

  ```lm2
  document\binary\mpack\mpack_write_timestamp_seconds(input_writer input_seconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:645](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L645) · [mpack-writer.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9365c7522e4c4420).

- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L6566)

  Записывает boolean значение со значением true.

  **Форма вызова [`mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L6566):**

  ```lm2
  document\binary\mpack\mpack_write_true(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:621](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L621) · [mpack-writer.h:622](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_02f008906efffc20).

- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L5432)

  Записывает string, проверяя ее корректность UTF-8..

  **Форма вызова [`mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L5432):**

  ```lm2
  document\binary\mpack\mpack_write_utf8(input_writer input_str input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:861](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L861) · [mpack-writer.h:872](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L872)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6ae4f0263848e039).

- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L6491)

  Возвращает объем оставшегося места в buffer. Это значение может быть сброшено после записи, если byte сбрасываются в базовый stream.

  **Форма вызова [`mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L6491):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_left(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:488](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L488) · [mpack-writer.h:492](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2b8976a67a745d6f).

- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L6498)

  Возвращает (текущий) размер buffer. Это может измениться после записи, если callback сброса изменит buffer.

  **Форма вызова [`mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L6498):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_size(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:496](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L496) · [mpack-writer.h:500](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c65c200fe1e86757).

- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L6505)

  Возвращает количество byte, хранящихся в данный момент в buffer. Это может быть меньше общего количества записанных byte, если byte были сброшены в базовый stream.

  **Форма вызова [`mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L6505):**

  ```lm2
  document\binary\mpack\mpack_writer_buffer_used(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:479](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L479) · [mpack-writer.h:484](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4bdcb9ebc7c45162).

- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L6470)

  Запрашивает состояние ошибки средства записи MPack.

  **Форма вызова [`mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L6470):**

  ```lm2
  document\binary\mpack\mpack_writer_error(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:522](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L522) · [mpack-writer.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L528)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_031ac310a99cd714).

- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5472)

  Помещает средство записи в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

  **Форма вызова [`mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5472):**

  ```lm2
  document\binary\mpack\mpack_writer_flag_error(input_writer input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:504](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L504) · [mpack-writer.h:520](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4faaa64440a4d631).

- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L6572)

  Сбрасывает любые буферизованные данные в базовый stream.

  **Форма вызова [`mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L6572):**

  ```lm2
  document\binary\mpack\mpack_writer_flush_message(input_writer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:459](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L459) · [mpack-writer.h:477](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4028be0111232b5d).

- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L5772)

  Инициализирует модуль записи MPack с заданным buffer. Средство записи не принимает на себя владение buffer.

  **Форма вызова [`mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L5772):**

  ```lm2
  document\binary\mpack\mpack_writer_init(input_writer input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:231](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L231) · [mpack-writer.h:244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_07873768560b69d6).

- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L5480)

  Инициализирует модуль записи MPack непосредственно в состояние ошибки. Используйте это, если вы пишете оболочку для mpack_writer_init(), которая может привести к сбою при настройке.

  **Форма вызова [`mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L5480):**

  ```lm2
  document\binary\mpack\mpack_writer_init_error(input_writer input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:267](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L267) · [mpack-writer.h:271](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_673b615344c00b20).

- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L5376)

  Устарело.

  **Форма вызова [`mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L5376):**

  ```lm2
  document\binary\mpack\mpack_writer_init_file(input_writer input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:282](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L282) · [mpack-writer.h:287](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cbff09b5417446b4).

- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5383)

  Инициализирует модуль записи MPack, который записывает в файл.

  **Форма вызова [`mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5383):**

  ```lm2
  document\binary\mpack\mpack_writer_init_filename(input_writer input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:274](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L274) · [mpack-writer.h:280](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_13c0e4297473490b).

- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L5786)

  Инициализирует модуль записи MPack, используя расширяемый buffer.

  **Форма вызова [`mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L5786):**

  ```lm2
  document\binary\mpack\mpack_writer_init_growable(input_writer input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:247](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L247) · [mpack-writer.h:264](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_076a676cd78471eb).

- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5758)

  Инициализирует модуль записи MPack, который записывает в libc FILE. Это можно использовать для записи в стандартный вывод или стандартный поток ошибок или в файл, открытый отдельно.

  **Форма вызова [`mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5758):**

  ```lm2
  document\binary\mpack\mpack_writer_init_stdfile(input_writer input_stdfile input_close_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:291](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L291) · [mpack-writer.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6c37617af322963d).

- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5571)

  Устанавливает function ошибки, которая будет вызываться, когда на записывающем устройстве отмечена ошибка.

  **Форма вызова [`mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5571):**

  ```lm2
  document\binary\mpack\mpack_writer_set_error_handler(input_writer input_error_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:420](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L420) · [mpack-writer.h:433](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fbe555075402e1db).

- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L5583)

  Устанавливает function сброса для записи данных, когда buffer заполнен.

  **Форма вызова [`mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L5583):**

  ```lm2
  document\binary\mpack\mpack_writer_set_flush(input_writer input_flush)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:404](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L404) · [mpack-writer.h:418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_97db13325372ab5e).

- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5595)

  Устанавливает function удаления, которая будет вызываться при уничтожении средства записи.

  **Форма вызова [`mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5595):**

  ```lm2
  document\binary\mpack\mpack_writer_set_teardown(input_writer input_teardown)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:437](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L437) · [mpack-writer.h:446](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_165b885842a63868).

- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L5559)

  Устанавливает версию спецификации MessagePack, которая будет создана.

  **Форма вызова [`mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L5559):**

  ```lm2
  document\binary\mpack\mpack_writer_set_version(input_writer input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:368](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L368) · [mpack-writer.h:376](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e4fb99da4091d31b).

- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L5522)

  **Форма вызова [`mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L5522):**

  ```lm2
  document\binary\mpack\mpack_writer_track_pop(input_writer input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:197](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_317809427e13ad07).

- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L5528)

  **Форма вызова [`mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L5528):**

  ```lm2
  document\binary\mpack\mpack_writer_track_pop_builder(input_writer input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:198](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f66dcbc1716a3c2c).

- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L5547)

  **Форма вызова [`mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L5547):**

  ```lm2
  document\binary\mpack\mpack_writer_track_push(input_writer input_type input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:195](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8b2b1b22443529e5).

- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5534)

  **Форма вызова [`mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5534):**

  ```lm2
  document\binary\mpack\mpack_writer_track_push_builder(input_writer input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-writer.h:196](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9b4691253f72c131).

- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/document.lm2#L7617)

  Закодируйте сообщение buffer одного протокола из structure C в stream. Возвращает true в случае успеха и false в случае неудачи. Фактическая structure, на которую указывает src_struct, должна соответствовать описанию в field. Предполагается, что все обязательные field в structure заполнены.

  **Форма вызова [`pb_encode`](../../docs/core_catalog/bindings/document.lm2#L7617):**

  ```lm2
  document\binary\nanopb\pb_encode(input_stream input_fields input_src_struct)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.c:517](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.c#L517) · [pb_encode.h:63](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_33f10b4ea11fed0d).

- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L7600)

  Расширенная версия pb_encode с несколькими опциями управления процессом кодирования:

  **Форма вызова [`pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L7600):**

  ```lm2
  document\binary\nanopb\pb_encode_ex(input_stream input_fields input_src_struct input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:79](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L79) · [pb_encode.h:93](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_fd5681b3d8d2645f).

- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L7640)

  Закодируйте значение fixed32, sfixed32 или float. Вам нужно передать pointer на C-переменную размером 4 bytes.

  **Форма вызова [`pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L7640):**

  ```lm2
  document\binary\nanopb\pb_encode_fixed32(input_stream input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L168) · [pb_encode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_21725e27a32d82e2).

- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L7647)

  Закодируйте значение fixed64, sfixed64 или double. Вам нужно передать pointer на C-переменную размером 8 bytes.

  **Форма вызова [`pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L7647):**

  ```lm2
  document\binary\nanopb\pb_encode_fixed64(input_stream input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L173) · [pb_encode.h:175](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_88816a066ece8c87).

- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L7627)

  Закодируйте field подсообщения. Вам нужно передать array pb_field_t и pointer на структуру, как и в случае с pb_encode(). При этом подсообщение кодируется дважды: сначала для расчета размера сообщения, а затем для его фактической записи.

  **Форма вызова [`pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L7627):**

  ```lm2
  document\binary\nanopb\pb_encode_submessage(input_stream input_fields input_src_struct)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:184](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L184) · [pb_encode.h:189](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_59ee3ef668f7aa1b).

- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L7704)

  Закодируйте сообщение, чтобы получить размер закодированных данных, но не сохраняйте данные.

  **Форма вызова [`pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L7704):**

  ```lm2
  document\binary\nanopb\pb_get_encoded_size(input_size input_fields input_src_struct)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L99) · [pb_encode.h:101](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_2c2de848b28f8979).

- [`document\binary\pb_write`](../../docs/core_catalog/bindings/document.lm2#L7555)

  function для записи в stream pb_ostream_t. Вы можете использовать это, если вам нужно добавить к сообщению некоторые пользовательские заголовки.

  **Форма вызова [`pb_write`](../../docs/core_catalog/bindings/document.lm2#L7555):**

  ```lm2
  document\binary\nanopb\pb_write(input_stream input_buf input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_encode.h:131](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L131) · [pb_encode.h:134](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_7cbc287123f968c0).

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
