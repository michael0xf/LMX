# Бинарные форматы данных

Бинарные форматы данных — библиотеки Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_cmp.lm3) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_nanopb.lm3) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document\binary\cbor_error_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1150)
- [`document\binary\cbor_parser_init`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1162)
- [`document\binary\cmp_init`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1539)
- [`document\binary\cmp_mp_version`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1555)
- [`document\binary\cmp_strerror`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2818)
- [`document\binary\cmp_version`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2830)
- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3609) — Задать пользовательскую функцию проверки утверждений при включённом MPACK_CUSTOM_ASSERT.
- [`document\binary\mpack_break_hit`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3621)
- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3633)
- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3803) — Получить строковое описание ошибки MPack.
- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6208)
- [`document\binary\mpack_print_flush`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6222)
- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6958)
- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7961)
- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7974)
- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L508)
- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L855)
- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9968) — Получить строковое описание кода ошибки.

<a id="example-capi_08f8746b69de6589"></a>
### Пример: `document\binary\cmp_mp_version`

Чтение поддерживаемой версии спецификации MessagePack.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_cmp\capi_08f8746b69de6589(request := activeRequest)
```

В проверке примера ожидается: `5`.

[Пример на LMX](../../docs/core_catalog/bindings/archives_cmp.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/archives_cmp.help.lmx#L58)

<a id="purpose-trees"></a>
## Деревья и обход

MPack может разобрать сообщение в дерево и предоставить корневой узел для последующего обхода. Дерево владеет своим состоянием; буфер исходных данных сохраняют согласно выбранному способу загрузки.

| Аргументы | Назначение и использование |
| --- | --- |
| `tree`, `iter`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data`, `length`, `max_bytes`, `max_message_size`, `max_message_nodes`, `node_pool`, `node_pool_count` | Исходный или выходной буфер с длиной; пределы MPack ограничивают размер сообщения и число узлов, node_pool предоставляет заранее выделенные узлы. |
| `context`, `error`, `filename`, `read`, `read_fn`, `error_fn`, `teardown`, `stdfile` | Callbacks ввода-вывода, обработки ошибок и завершения с пользовательским контекстом; close_when_done задаёт закрытие переданного файлового потока. |

- [`document\binary\UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9549) — Увеличить объём вывода на число байтов, уже записанных вызывающим кодом.
- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7579)
- [`document\binary\mpack_tree_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7659)
- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7671)
- [`document\binary\mpack_tree_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7683)
- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7695) — Установить состояние ошибки для дерева и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_tree_init`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7708)
- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7722) — Инициализировать древовидный парсер для заданных данных.
- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7736) — Инициализировать дерево MPack в состоянии ошибки.
- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7749)
- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7763) — Инициализировать дерево для разбора указанного файла.
- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7777) — Инициализировать древовидный парсер для заданных данных с пулом узлов для результатов.
- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7793) — Инициализировать дерево для разбора файла через FILE.
- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7808) — Инициализировать древовидный парсер для неограниченного потока или потока неизвестной длины.
- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7848) — Разобрать сообщение MessagePack в дерево неизменяемых узлов.
- [`document\binary\mpack_tree_root`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7860)
- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7872) — Задать пользовательский указатель для callback дерева, например завершения работы.
- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7885) — Задать обработчик ошибки дерева.
- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7898) — Задать предельный размер сообщения в байтах и предельное число узлов.
- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7912) — Задать функцию завершения работы при уничтожении дерева.
- [`document\binary\mpack_tree_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7925)
- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7937) — Попытаться разобрать сообщение MessagePack из неблокирующего потока в дерево неизменяемых узлов.
- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L671)
- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L685)
- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L699)
- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L712)
- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L725)
- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L738)
- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L750)

[Все группы операторов](../operators.ru.md)
