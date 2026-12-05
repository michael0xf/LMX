# Бинарные форматы данных

Бинарные форматы данных — библиотеки Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md)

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

- `document\binary\cbor_error_string`
- `document\binary\cbor_parser_init`
- `document\binary\cmp_init`
- `document\binary\cmp_mp_version`
- `document\binary\cmp_strerror`
- `document\binary\cmp_version`
- `document\binary\mpack_assert_fail` — Задать пользовательскую функцию проверки утверждений при включённом MPACK_CUSTOM_ASSERT.
- `document\binary\mpack_break_hit`
- `document\binary\mpack_break_hit_format`
- `document\binary\mpack_error_to_string` — Получить строковое описание ошибки MPack.
- `document\binary\mpack_print_file_callback`
- `document\binary\mpack_print_flush`
- `document\binary\mpack_str_check_no_null`
- `document\binary\mpack_utf8_check`
- `document\binary\mpack_utf8_check_no_null`
- `document\binary\pb_default_field_callback`
- `document\binary\pb_validate_utf8`
- `document\binary\qcbor_err_to_str` — Получить строковое описание кода ошибки.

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

- `document\binary\UsefulOutBuf_Advance` — Увеличить объём вывода на число байтов, уже записанных вызывающим кодом.
- `document\binary\mpack_track_peek_element`
- `document\binary\mpack_tree_context`
- `document\binary\mpack_tree_destroy`
- `document\binary\mpack_tree_error`
- `document\binary\mpack_tree_flag_error` — Установить состояние ошибки для дерева и вызвать callback ошибки, если он задан.
- `document\binary\mpack_tree_init`
- `document\binary\mpack_tree_init_data` — Инициализировать древовидный парсер для заданных данных.
- `document\binary\mpack_tree_init_error` — Инициализировать дерево MPack в состоянии ошибки.
- `document\binary\mpack_tree_init_file`
- `document\binary\mpack_tree_init_filename` — Инициализировать дерево для разбора указанного файла.
- `document\binary\mpack_tree_init_pool` — Инициализировать древовидный парсер для заданных данных с пулом узлов для результатов.
- `document\binary\mpack_tree_init_stdfile` — Инициализировать дерево для разбора файла через FILE.
- `document\binary\mpack_tree_init_stream` — Инициализировать древовидный парсер для неограниченного потока или потока неизвестной длины.
- `document\binary\mpack_tree_parse` — Разобрать сообщение MessagePack в дерево неизменяемых узлов.
- `document\binary\mpack_tree_root`
- `document\binary\mpack_tree_set_context` — Задать пользовательский указатель для callback дерева, например завершения работы.
- `document\binary\mpack_tree_set_error_handler` — Задать обработчик ошибки дерева.
- `document\binary\mpack_tree_set_limits` — Задать предельный размер сообщения в байтах и предельное число узлов.
- `document\binary\mpack_tree_set_teardown` — Задать функцию завершения работы при уничтожении дерева.
- `document\binary\mpack_tree_size`
- `document\binary\mpack_tree_try_parse` — Попытаться разобрать сообщение MessagePack из неблокирующего потока в дерево неизменяемых узлов.
- `document\binary\pb_field_iter_begin`
- `document\binary\pb_field_iter_begin_const`
- `document\binary\pb_field_iter_begin_extension`
- `document\binary\pb_field_iter_begin_extension_const`
- `document\binary\pb_field_iter_find`
- `document\binary\pb_field_iter_find_extension`
- `document\binary\pb_field_iter_next`

[Все группы операторов](../operators.ru.md)
