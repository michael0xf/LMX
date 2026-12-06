# Бинарные форматы данных

Бинарные форматы данных — библиотеки Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L604) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2466) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L7227) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L7817) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L14425) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Байтовые буферы](document-binary--buffers.ru.md) | 51 |
| [Типы и значения](document-binary--values.ru.md) | 214 |
| [Декодирование и чтение — 1](document-binary--read-01.ru.md) | 302 |
| [Декодирование и чтение — 2](document-binary--read-02.ru.md) | 113 |
| [Кодирование и запись — 1](document-binary--write-01.ru.md) | 298 |
| [Кодирование и запись — 2](document-binary--write-02.ru.md) | 145 |

## Содержание

- [Контексты, параметры и ошибки](#purpose-configuration)
- [Деревья и обход](#purpose-trees)

<a id="purpose-configuration"></a>
## Контексты, параметры и ошибки

Контекст связывает формат с источником байтов, выходным буфером и обработкой ошибок. CMP и MPack работают с MessagePack, QCBOR и TinyCBOR — с CBOR, Nanopb — с Protocol Buffers.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `parser`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data`, `buffer`, `buf`, `size` | Исходный или выходной буфер с длиной; пределы MPack ограничивают размер сообщения и число узлов, node_pool предоставляет заранее выделенные узлы. |
| `error`, `read`, `write`, `skip`, `context` | Callbacks ввода-вывода, обработки ошибок и завершения с пользовательским контекстом; close_when_done задаёт закрытие переданного файлового потока. |
| `str`, `bytes`, `message`, `format`, `varargs`, `print`, `istream`, `ostream` | Строка/байты сообщения, формат диагностического вывода или Nanopb-поток с описанием поля. Flags задаёт режим операции, uErr — сохраняемый код ошибки QCBOR. |

- [`document\binary\cbor_error_string`](../../docs/core_catalog/bindings/document.lm2#L14433)

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_error_string(error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cbor.h:206](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_af53907239dc3b15).

- [`document\binary\cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L15001)

  Initializes the CBOR parser for parsing `size` bytes beginning at \a buffer. Parsing will use flags set in `flags.` The iterator to the first element is returned in `it.`

  **Форма вызова:**

  ```lm2
  document\binary\tinycbor\cbor_parser_init(buffer := input_buffer; size := input_size; flags := input_flags; parser := input_parser; it := input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cborparser.c:326](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L326) · [cbor.h:355](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_7bc3525d35c88fd2).

- [`document\binary\cmp_init`](../../docs/core_catalog/bindings/document.lm2#L1602)

  Initializes a CMP context

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_init(ctx := input_ctx; buf := input_buf; read := input_read; skip := input_skip; write := input_write)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:126](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L126) · [cmp.h:137](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3fede6602bf80f33).

- [`document\binary\cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L2163)

  Returns the MessagePack version employed by CMP

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_mp_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [cmp.h:144](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L144) · [cmp.h:145](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_08f8746b69de6589).

- [`document\binary\cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L2214)

  Returns a string description of a CMP context's error

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_strerror(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmp.h:147](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L147) · [cmp.h:148](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_09dcba533d2ecf6b).

- [`document\binary\cmp_version`](../../docs/core_catalog/bindings/document.lm2#L2169)

  Returns CMP's version

  **Форма вызова:**

  ```lm2
  document\binary\cmp\cmp_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [cmp.h:141](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L141) · [cmp.h:142](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_481dd9eb7c705fb6).

- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L2535)

  Implement this and define `MPACK_CUSTOM_ASSERT` to use a custom assertion function.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_assert_fail(message := input_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-platform.h:891](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L891) · [mpack-platform.h:903](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc6b05a21c9a44cf).

- [`document\binary\mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L2542)

  If we have a custom assert handler, break wraps it by default. This allows users of MPack to only implement mpack_assert_fail() without having to worry about the difference between assert and break.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_break_hit(message := input_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-platform.c:103](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L103) · [mpack-platform.h:1699](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1699)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_259c0718e55d36e3).

- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dd858b6825ec94b2)

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [mpack-platform.h:1701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1701)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dd858b6825ec94b2).

- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L2682)

  Converts an MPack error to a string. This function returns an empty string when MPACK_DEBUG is not set.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_error_to_string(error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:174](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L174) · [mpack-common.h:178](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f23c0e829806d130).

- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L3689)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_print_file_callback(context := input_context; data := input_data; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:736](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L736)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fb9c78e4683bccee).

- [`document\binary\mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L5953)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_print_flush(print := input_print)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:734](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fe2a7213dfc5307b).

- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3206)

  Returns true if the given string has no null bytes.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_str_check_no_null(str := input_str; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1174](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1174) · [mpack-common.h:1177](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1177)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e929009c2c9d9af3).

- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L3213)

  Returns true if the given UTF-8 string is valid.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_utf8_check(str := input_str; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1164) · [mpack-common.h:1167](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1167)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bbbb000d8d92d23f).

- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3220)

  Returns true if the given UTF-8 string is valid and contains no null characters.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_utf8_check_no_null(str := input_str; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1169](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1169) · [mpack-common.h:1172](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb79da0415c2c689).

- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L7469)

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_default_field_callback(istream := input_istream; ostream := input_ostream; field := input_field)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb.h:438](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_3eab66be499737ff).

- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L7236)

  Validate UTF-8 text string

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_validate_utf8(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb_common.h:40](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L40) · [pb_common.h:41](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_a91b7bd7b30e865e).

- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L7853)

  Get string describing an error code.

  **Результат:** NULL-terminated string describing error or "Unidentified
  error" if the error is not known.

  This is not thread-safe because it uses a static buffer
  for formatting, but this is only a diagnostic and the only
  consequence is the wrong description.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\qcbor_err_to_str(uErr := input_uErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qcbor_common.h:570](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_common.h#L570) · [qcbor_common.h:583](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_common.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_613a46034d7a217c).

<a id="example-capi_08f8746b69de6589"></a>
### Пример: `document\binary\cmp_mp_version`

Чтение поддерживаемой версии спецификации MessagePack.

```lm2
Examples:
    usage:
        return: c.uint32_t
        run:
            return: document\binary\cmp_mp_version()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_archives_cmp\Examples\usage\run()
```

Проверка ожидает нативный результат: `5`.

[Пример LMX](../../docs/core_catalog/bindings/archives_cmp.help.lm2#L40) · [Проверка LMX](../../docs/core_catalog/bindings/archives_cmp.help.lm2#L52)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-trees"></a>
## Деревья и обход

MPack может разобрать сообщение в дерево и предоставить корневой узел для последующего обхода. Дерево владеет своим состоянием; буфер исходных данных сохраняют согласно выбранному способу загрузки.

| Аргументы | Назначение и использование |
| --- | --- |
| `tree`, `iter`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data`, `length`, `max_bytes`, `max_message_size`, `max_message_nodes`, `node_pool`, `node_pool_count` | Исходный или выходной буфер с длиной; пределы MPack ограничивают размер сообщения и число узлов, node_pool предоставляет заранее выделенные узлы. |
| `context`, `error`, `filename`, `read`, `read_fn`, `error_fn`, `teardown`, `stdfile` | Callbacks ввода-вывода, обработки ошибок и завершения с пользовательским контекстом; close_when_done задаёт закрытие переданного файлового потока. |

- [`document\binary\UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/document.lm2#L13069)

  Advance the amount output assuming it was written by the caller.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Advance(pUOutBuf := input_pUOutBuf; uAmount := input_uAmount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:326](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L326) · [UsefulBuf.h:1343](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_158568affc2b0550).

- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L4954)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_peek_element(track := input_track; read := input_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1145](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_85e623e5fbcb75d3).

- [`document\binary\mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L6433)

  Returns the custom context for tree callbacks.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_context(tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:543](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L543) · [mpack-node.h:549](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ea234ce4878c7653).

- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L6397)

  Destroys the tree.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_destroy(tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:526](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L526) · [mpack-node.h:529](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d82bd3f9b9389285).

- [`document\binary\mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L6403)

  Returns the error state of the tree.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_error(tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:505](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L505) · [mpack-node.h:508](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4ff9db1471756334).

- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5088)

  Places the tree in the given error state, calling the error callback if one is set.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_flag_error(tree := input_tree; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:583](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L583) · [mpack-node.h:593](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8e68a095e8fb8e30).

- [`document\binary\mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L5028)

  Deprecated.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_init(tree := input_tree; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:320](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L320) · [mpack-node.h:325](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b5f4785bd744c09f).

- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L5036)

  Initializes a tree parser with the given data.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_init_data(tree := input_tree; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L306) · [mpack-node.h:318](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b9db04ab02eec767).

- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L5096)

  Initializes an MPack tree directly into an error state. Use this if you are writing a wrapper to another <tt>mpack_tree_init*()</tt> function which can fail its setup.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_init_error(tree := input_tree; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L374) · [mpack-node.h:379](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ed9fb60c06aea73e).

- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L5049)

  Deprecated.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_init_file(tree := input_tree; filename := input_filename; max_bytes := input_max_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:395](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L395) · [mpack-node.h:400](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_89b5ec8723c3ebc8).

- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5058)

  Initializes a tree to parse the given file. The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_init_filename(tree := input_tree; filename := input_filename; max_bytes := input_max_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:382](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L382) · [mpack-node.h:393](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e000073b4aad11ac).

- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L5076)

  Initializes a tree parser with the given data, using the given node data pool to store the results.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_init_pool(tree := input_tree; data := input_data; length := input_length; node_pool := input_node_pool; node_pool_count := input_node_pool_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:360](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L360) · [mpack-node.h:371](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93e2e3aadc3dcf0d).

- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5168)

  Initializes a tree to parse the given libc FILE. This can be used to read from stdin, or from a file opened separately.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_init_stdfile(tree := input_tree; stdfile := input_stdfile; max_bytes := input_max_bytes; close_when_done := input_close_when_done)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:404](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L404) · [mpack-node.h:424](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4e18b47ce8fa9e08).

- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L5126)

  Initializes a tree parser from an unbounded stream, or a stream of unknown length.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_init_stream(tree := input_tree; read_fn := input_read_fn; context := input_context; max_message_size := input_max_message_size; max_message_nodes := input_max_message_nodes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:329](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L329) · [mpack-node.h:356](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2428ea94225aa229).

- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L6452)

  Parses a MessagePack message into a tree of immutable nodes.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_parse(tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:453](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L453) · [mpack-node.h:470](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_eef4ec5a7dc3f07d).

- [`document\binary\mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L6423)

  Returns the root node of the tree, if the tree is not in an error state. Returns a nil node otherwise.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_root(tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.c:989](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L989) · [mpack-node.h:496](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f8e99d1f938a5226).

- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L5150)

  Sets the custom pointer to pass to the tree callbacks, such as teardown.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_set_context(tree := input_tree; context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:531](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L531) · [mpack-node.h:539](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c805ded352b63f2f).

- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5108)

  Sets the error function to call when an error is flagged on the tree.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_set_error_handler(tree := input_tree; error_fn := input_error_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:553](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L553) · [mpack-node.h:566](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7c545f350576b7e9).

- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L5195)

  Sets the maximum byte size and maximum number of nodes allowed per message.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_set_limits(tree := input_tree; max_message_size := input_max_message_size; max_message_nodes := input_max_message_nodes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:436](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L436) · [mpack-node.h:450](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cffb990a5e1d2993).

- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5138)

  Sets the teardown function to call when the tree is destroyed.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_set_teardown(tree := input_tree; teardown := input_teardown)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:570](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L570) · [mpack-node.h:579](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c2bc267336e27c1a).

- [`document\binary\mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L6443)

  Returns the size in bytes of the current parsed message.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_size(tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:512](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L512) · [mpack-node.h:522](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a5ac14d4475c244a).

- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L6387)

  Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_tree_try_parse(tree := input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-node.h:472](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L472) · [mpack-node.h:494](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b06c3d134583060c).

- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L7320)

  Initialize the field iterator structure to beginning. Returns false if the message type is empty.

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin(iter := input_iter; desc := input_desc; message := input_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb_common.h:14](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L14) · [pb_common.h:16](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_eb471c4867fb7323).

- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L7305)

  Same as pb_field_iter_begin(), but for const message pointer. Note that the pointers in pb_field_iter_t will be non-const but shouldn't be written to when using these functions.

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_const(iter := input_iter; desc := input_desc; message := input_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb_common.h:21](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L21) · [pb_common.h:24](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_b893e321c12cd883).

- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L7346)

  Get a field iterator for extension field.

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_extension(iter := input_iter; extension := input_extension)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb_common.h:18](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L18) · [pb_common.h:19](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_578b259e10b59f75).

- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L7289)

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_extension_const(iter := input_iter; extension := input_extension)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb_common.h:25](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_3eb6e85baedeaa3d).

- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L7333)

  Advance the iterator until it points at a field with the given tag. Returns false if no such field exists.

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_field_iter_find(iter := input_iter; tag := input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb_common.h:31](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L31) · [pb_common.h:33](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_9b9ee467dc069452).

- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L7716)

  Find a field with type PB_LTYPE_EXTENSION, or return false if not found. There can be only one extension range field per message.

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_field_iter_find_extension(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb_common.h:35](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L35) · [pb_common.h:37](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_0ce51e3e884ffe94).

- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L7722)

  Advance the iterator to the next field. Returns false when the iterator wraps back to the first field.

  **Форма вызова:**

  ```lm2
  document\binary\nanopb\pb_field_iter_next(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pb_common.h:27](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L27) · [pb_common.h:29](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_b1fbdf1349b110c0).

[Все группы операторов](../operators.ru.md)
