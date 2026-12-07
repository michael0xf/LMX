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

  **Форма вызова [`cbor_error_string`](../../docs/core_catalog/bindings/document.lm2#L14433):**

  ```lm2
  document\binary\tinycbor\cbor_error_string(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbor.h:206](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_af53907239dc3b15).

- [`document\binary\cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L15001)

  Инициализирует анализатор CBOR для анализа byte `size`, начинающихся с buffer \a. При анализе будут использоваться flag, установленные в `flags.`. iterator для первого элемента возвращается в `it.`.

  **Форма вызова [`cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L15001):**

  ```lm2
  document\binary\tinycbor\cbor_parser_init(input_buffer input_size input_flags input_parser input_it)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cborparser.c:326](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L326) · [cbor.h:355](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_7bc3525d35c88fd2).

- [`document\binary\cmp_init`](../../docs/core_catalog/bindings/document.lm2#L1602)

  Инициализирует context CMP.

  **Форма вызова [`cmp_init`](../../docs/core_catalog/bindings/document.lm2#L1602):**

  ```lm2
  document\binary\cmp\cmp_init(input_ctx input_buf input_read input_skip input_write)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:126](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L126) · [cmp.h:137](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3fede6602bf80f33).

- [`document\binary\cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L2163)

  Возвращает версию MessagePack, используемую CMP.

  **Форма вызова [`cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L2163):**

  ```lm2
  document\binary\cmp\cmp_mp_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cmp.h:144](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L144) · [cmp.h:145](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_08f8746b69de6589).

- [`document\binary\cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L2214)

  Возвращает строковое описание ошибки context CMP.

  **Форма вызова [`cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L2214):**

  ```lm2
  document\binary\cmp\cmp_strerror(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cmp.h:147](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L147) · [cmp.h:148](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_09dcba533d2ecf6b).

- [`document\binary\cmp_version`](../../docs/core_catalog/bindings/document.lm2#L2169)

  Возвращает версию CMP.

  **Форма вызова [`cmp_version`](../../docs/core_catalog/bindings/document.lm2#L2169):**

  ```lm2
  document\binary\cmp\cmp_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cmp.h:141](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L141) · [cmp.h:142](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_481dd9eb7c705fb6).

- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L2535)

  Реализуйте это и определите `MPACK_CUSTOM_ASSERT` для использования пользовательской function утверждения.

  **Форма вызова [`mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L2535):**

  ```lm2
  document\binary\mpack\mpack_assert_fail(input_message)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-platform.h:891](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L891) · [mpack-platform.h:903](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fc6b05a21c9a44cf).

- [`document\binary\mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L2542)

  Если у нас есть собственный обработчик утверждений, по умолчанию он оборачивается функцией разрыва. Это позволяет пользователям MPack реализовывать только mpack_assert_fail(), не беспокоясь о разнице между утверждением и прерыванием.

  **Форма вызова [`mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L2542):**

  ```lm2
  document\binary\mpack\mpack_break_hit(input_message)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-platform.c:103](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L103) · [mpack-platform.h:1699](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1699)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_259c0718e55d36e3).

- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dd858b6825ec94b2)

  **Форма вызова `mpack_break_hit_format`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [mpack-platform.h:1701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1701)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_dd858b6825ec94b2).

- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L2682)

  Преобразует ошибку MPack в string. Эта function возвращает пустую string, если MPACK_DEBUG не установлен.

  **Форма вызова [`mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L2682):**

  ```lm2
  document\binary\mpack\mpack_error_to_string(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:174](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L174) · [mpack-common.h:178](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f23c0e829806d130).

- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L3689)

  **Форма вызова [`mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L3689):**

  ```lm2
  document\binary\mpack\mpack_print_file_callback(input_context input_data input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:736](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L736)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fb9c78e4683bccee).

- [`document\binary\mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L5953)

  **Форма вызова [`mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L5953):**

  ```lm2
  document\binary\mpack\mpack_print_flush(input_print)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:734](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fe2a7213dfc5307b).

- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3206)

  Возвращает true, если данная string не содержит нулевых byte.

  **Форма вызова [`mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3206):**

  ```lm2
  document\binary\mpack\mpack_str_check_no_null(input_str input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1174](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1174) · [mpack-common.h:1177](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1177)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e929009c2c9d9af3).

- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L3213)

  Возвращает true, если заданная string UTF-8  действительна.

  **Форма вызова [`mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L3213):**

  ```lm2
  document\binary\mpack\mpack_utf8_check(input_str input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1164) · [mpack-common.h:1167](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1167)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bbbb000d8d92d23f).

- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3220)

  Возвращает true, если заданная string UTF-8  действительна и не содержит нулевых символов.

  **Форма вызова [`mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L3220):**

  ```lm2
  document\binary\mpack\mpack_utf8_check_no_null(input_str input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1169](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1169) · [mpack-common.h:1172](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cb79da0415c2c689).

- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L7469)

  **Форма вызова [`pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L7469):**

  ```lm2
  document\binary\nanopb\pb_default_field_callback(input_istream input_ostream input_field)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb.h:438](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_3eab66be499737ff).

- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L7236)

  Проверьте текстовую string UTF-8 .

  **Форма вызова [`pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L7236):**

  ```lm2
  document\binary\nanopb\pb_validate_utf8(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_common.h:40](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L40) · [pb_common.h:41](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_a91b7bd7b30e865e).

- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L7853)

  Получить string, описывающую error code.

  **Результат:** string с описанием ошибки, завершающаяся NULL, или «Неопознанная ошибка», если ошибка неизвестна.

  Это не является thread-safe, поскольку для форматирования используется статический buffer, но это всего лишь диагностика, а единственным последствием является неправильное описание.

  **Форма вызова [`qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L7853):**

  ```lm2
  document\binary\qcbor\qcbor_err_to_str(input_uErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qcbor_common.h:570](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_common.h#L570) · [qcbor_common.h:583](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_common.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_613a46034d7a217c).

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

  Продвинуть вывод суммы, предполагая, что она была записана вызывающим абонентом.

  **Форма вызова [`UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/document.lm2#L13069):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Advance(input_pUOutBuf input_uAmount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.c:326](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L326) · [UsefulBuf.h:1343](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_158568affc2b0550).

- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L4954)

  **Форма вызова [`mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L4954):**

  ```lm2
  document\binary\mpack\mpack_track_peek_element(input_track input_read)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1145](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_85e623e5fbcb75d3).

- [`document\binary\mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L6433)

  Возвращает пользовательский context для callback дерева.

  **Форма вызова [`mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L6433):**

  ```lm2
  document\binary\mpack\mpack_tree_context(input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:543](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L543) · [mpack-node.h:549](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ea234ce4878c7653).

- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L6397)

  Уничтожает дерево.

  **Форма вызова [`mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L6397):**

  ```lm2
  document\binary\mpack\mpack_tree_destroy(input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:526](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L526) · [mpack-node.h:529](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d82bd3f9b9389285).

- [`document\binary\mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L6403)

  Возвращает состояние ошибки дерева.

  **Форма вызова [`mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L6403):**

  ```lm2
  document\binary\mpack\mpack_tree_error(input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:505](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L505) · [mpack-node.h:508](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4ff9db1471756334).

- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5088)

  Помещает дерево в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

  **Форма вызова [`mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5088):**

  ```lm2
  document\binary\mpack\mpack_tree_flag_error(input_tree input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:583](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L583) · [mpack-node.h:593](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8e68a095e8fb8e30).

- [`document\binary\mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L5028)

  Устарело.

  **Форма вызова [`mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L5028):**

  ```lm2
  document\binary\mpack\mpack_tree_init(input_tree input_data input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:320](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L320) · [mpack-node.h:325](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b5f4785bd744c09f).

- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L5036)

  Инициализирует анализатор дерева с заданными данными.

  **Форма вызова [`mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L5036):**

  ```lm2
  document\binary\mpack\mpack_tree_init_data(input_tree input_data input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L306) · [mpack-node.h:318](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b9db04ab02eec767).

- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L5096)

  Инициализирует дерево MPack непосредственно в состояние ошибки. Используйте это, если вы пишете оболочку для другой function <tt>mpack_tree_init*()</tt> , установка которой может привести к сбою.

  **Форма вызова [`mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L5096):**

  ```lm2
  document\binary\mpack\mpack_tree_init_error(input_tree input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L374) · [mpack-node.h:379](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ed9fb60c06aea73e).

- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L5049)

  Устарело.

  **Форма вызова [`mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L5049):**

  ```lm2
  document\binary\mpack\mpack_tree_init_file(input_tree input_filename input_max_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:395](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L395) · [mpack-node.h:400](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_89b5ec8723c3ebc8).

- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5058)

  Инициализирует дерево для анализа данного файла. Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

  **Форма вызова [`mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5058):**

  ```lm2
  document\binary\mpack\mpack_tree_init_filename(input_tree input_filename input_max_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:382](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L382) · [mpack-node.h:393](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e000073b4aad11ac).

- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L5076)

  Инициализирует анализатор дерева с заданными данными, используя заданный пул данных узла для хранения результатов.

  **Форма вызова [`mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L5076):**

  ```lm2
  document\binary\mpack\mpack_tree_init_pool(input_tree input_data input_length input_node_pool input_node_pool_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:360](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L360) · [mpack-node.h:371](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_93e2e3aadc3dcf0d).

- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5168)

  Инициализирует дерево для анализа данного libc FILE. Это можно использовать для чтения со стандартного ввода или из файла, открытого отдельно.

  **Форма вызова [`mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5168):**

  ```lm2
  document\binary\mpack\mpack_tree_init_stdfile(input_tree input_stdfile input_max_bytes input_close_when_done)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:404](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L404) · [mpack-node.h:424](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4e18b47ce8fa9e08).

- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L5126)

  Инициализирует анализатор дерева из неограниченного stream или stream неизвестной длины.

  **Форма вызова [`mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L5126):**

  ```lm2
  document\binary\mpack\mpack_tree_init_stream(input_tree input_read_fn input_context input_max_message_size input_max_message_nodes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:329](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L329) · [mpack-node.h:356](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2428ea94225aa229).

- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L6452)

  Анализирует сообщение MessagePack в дереве immutable узлов.

  **Форма вызова [`mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L6452):**

  ```lm2
  document\binary\mpack\mpack_tree_parse(input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:453](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L453) · [mpack-node.h:470](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_eef4ec5a7dc3f07d).

- [`document\binary\mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L6423)

  Возвращает корневой узел дерева, если дерево не находится в состоянии ошибки. В противном случае возвращает нулевой узел.

  **Форма вызова [`mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L6423):**

  ```lm2
  document\binary\mpack\mpack_tree_root(input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.c:989](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L989) · [mpack-node.h:496](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f8e99d1f938a5226).

- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L5150)

  Устанавливает пользовательский pointer для передачи в callback дерева, такие как демонтаж.

  **Форма вызова [`mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L5150):**

  ```lm2
  document\binary\mpack\mpack_tree_set_context(input_tree input_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:531](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L531) · [mpack-node.h:539](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c805ded352b63f2f).

- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5108)

  Устанавливает function ошибки, которая будет вызываться, когда в дереве отмечена ошибка.

  **Форма вызова [`mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5108):**

  ```lm2
  document\binary\mpack\mpack_tree_set_error_handler(input_tree input_error_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:553](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L553) · [mpack-node.h:566](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7c545f350576b7e9).

- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L5195)

  Устанавливает максимальный размер byte и максимальное количество узлов, разрешенных для одного сообщения.

  **Форма вызова [`mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L5195):**

  ```lm2
  document\binary\mpack\mpack_tree_set_limits(input_tree input_max_message_size input_max_message_nodes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:436](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L436) · [mpack-node.h:450](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cffb990a5e1d2993).

- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5138)

  Устанавливает function удаления, которая будет вызываться при уничтожении дерева.

  **Форма вызова [`mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5138):**

  ```lm2
  document\binary\mpack\mpack_tree_set_teardown(input_tree input_teardown)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:570](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L570) · [mpack-node.h:579](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c2bc267336e27c1a).

- [`document\binary\mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L6443)

  Возвращает размер текущего проанализированного сообщения в byte.

  **Форма вызова [`mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L6443):**

  ```lm2
  document\binary\mpack\mpack_tree_size(input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:512](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L512) · [mpack-node.h:522](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a5ac14d4475c244a).

- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L6387)

  Пытается проанализировать сообщение MessagePack из неблокирующего stream в дерево immutable узлов.

  **Форма вызова [`mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L6387):**

  ```lm2
  document\binary\mpack\mpack_tree_try_parse(input_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-node.h:472](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L472) · [mpack-node.h:494](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b06c3d134583060c).

- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L7320)

  Инициализируйте structure iterator field в начале. Возвращает false, если type сообщения пуст.

  **Форма вызова [`pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L7320):**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin(input_iter input_desc input_message)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_common.h:14](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L14) · [pb_common.h:16](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_eb471c4867fb7323).

- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L7305)

  То же, что pb_field_iter_begin(), но для константного pointer сообщения. Обратите внимание, что pointer в pb_field_iter_t не будут константными, но их не следует записывать при использовании этих function.

  **Форма вызова [`pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L7305):**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_const(input_iter input_desc input_message)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_common.h:21](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L21) · [pb_common.h:24](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_b893e321c12cd883).

- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L7346)

  Получите iterator field для field расширения.

  **Форма вызова [`pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L7346):**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_extension(input_iter input_extension)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_common.h:18](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L18) · [pb_common.h:19](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_578b259e10b59f75).

- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L7289)

  **Форма вызова [`pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L7289):**

  ```lm2
  document\binary\nanopb\pb_field_iter_begin_extension_const(input_iter input_extension)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_common.h:25](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_3eb6e85baedeaa3d).

- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L7333)

  Перемещайте iterator до тех пор, пока он не укажет на field с данным тегом. Возвращает false, если такого field не существует.

  **Форма вызова [`pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L7333):**

  ```lm2
  document\binary\nanopb\pb_field_iter_find(input_iter input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_common.h:31](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L31) · [pb_common.h:33](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_9b9ee467dc069452).

- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L7716)

  Найдите field type PB_LTYPE_EXTENSION или верните false, если оно не найдено. В сообщении может быть только одно field диапазона расширений.

  **Форма вызова [`pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L7716):**

  ```lm2
  document\binary\nanopb\pb_field_iter_find_extension(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_common.h:35](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L35) · [pb_common.h:37](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_0ce51e3e884ffe94).

- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L7722)

  Переместить iterator к следующему field. Возвращает false, когда iterator возвращается к первому field.

  **Форма вызова [`pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L7722):**

  ```lm2
  document\binary\nanopb\pb_field_iter_next(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pb_common.h:27](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L27) · [pb_common.h:29](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_nanopb.ru.md#method-capi_b1fbdf1349b110c0).

[Все группы операторов](../operators.ru.md)
