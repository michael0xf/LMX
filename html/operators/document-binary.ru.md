# Бинарные форматы данных

Бинарные форматы данных — библиотеки Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_cmp.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_cmp.lmx) |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_nanopb.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_nanopb.lmx) |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx) |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx) |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Байтовые буферы](document-binary--buffers.ru.md) | 51 |
| [Типы и значения](document-binary--values.ru.md) | 214 |
| [Декодирование и чтение — 1](document-binary--read-01.ru.md) | 300 |
| [Декодирование и чтение — 2](document-binary--read-02.ru.md) | 113 |
| [Кодирование и запись — 1](document-binary--write-01.ru.md) | 300 |
| [Кодирование и запись — 2](document-binary--write-02.ru.md) | 145 |

## Содержание

- [Контексты, параметры и ошибки](#purpose-configuration)
- [Деревья и обход](#purpose-trees)

<a id="purpose-configuration"></a>
## Контексты, параметры и ошибки

- [`document\binary\cbor_error_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L85)
- [`document\binary\cbor_parser_init`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L86)
- [`document\binary\cmp_init`](../../docs/core_catalog/catalog/archives_cmp.lmx#L49)
- [`document\binary\cmp_mp_version`](../../docs/core_catalog/catalog/archives_cmp.lmx#L50)
- [`document\binary\cmp_strerror`](../../docs/core_catalog/catalog/archives_cmp.lmx#L150)
- [`document\binary\cmp_version`](../../docs/core_catalog/catalog/archives_cmp.lmx#L151)
- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/catalog/archives_mpack.lmx#L94) — Задать пользовательскую функцию проверки утверждений при включённом MPACK_CUSTOM_ASSERT.
- [`document\binary\mpack_break_hit`](../../docs/core_catalog/catalog/archives_mpack.lmx#L98)
- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/catalog/archives_mpack.lmx#L100)
- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/catalog/archives_mpack.lmx#L115) — Получить строковое описание ошибки MPack.
- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/catalog/archives_mpack.lmx#L306)
- [`document\binary\mpack_print_flush`](../../docs/core_catalog/catalog/archives_mpack.lmx#L307)
- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/catalog/archives_mpack.lmx#L370)
- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/catalog/archives_mpack.lmx#L453)
- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/catalog/archives_mpack.lmx#L454)
- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L236)
- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L268)
- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L546) — Получить строковое описание кода ошибки.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/archives_cmp.help.lmx)

<a id="purpose-trees"></a>
## Деревья и обход

- [`document\binary\UsefulOutBuf_Advance`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L513) — Увеличить объём вывода на число байтов, уже записанных вызывающим кодом.
- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/catalog/archives_mpack.lmx#L421)
- [`document\binary\mpack_tree_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L427)
- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L428)
- [`document\binary\mpack_tree_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L429)
- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L431) — Установить состояние ошибки для дерева и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_tree_init`](../../docs/core_catalog/catalog/archives_mpack.lmx#L432)
- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/catalog/archives_mpack.lmx#L433) — Инициализировать древовидный парсер для заданных данных.
- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L434) — Инициализировать дерево MPack в состоянии ошибки.
- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/catalog/archives_mpack.lmx#L435)
- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/catalog/archives_mpack.lmx#L436) — Инициализировать дерево для разбора указанного файла.
- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/catalog/archives_mpack.lmx#L437) — Инициализировать древовидный парсер для заданных данных с пулом узлов для результатов.
- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/catalog/archives_mpack.lmx#L438) — Инициализировать дерево для разбора файла через FILE.
- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/catalog/archives_mpack.lmx#L439) — Инициализировать древовидный парсер для неограниченного потока или потока неизвестной длины.
- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/catalog/archives_mpack.lmx#L442) — Разобрать сообщение MessagePack в дерево неизменяемых узлов.
- [`document\binary\mpack_tree_root`](../../docs/core_catalog/catalog/archives_mpack.lmx#L444)
- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L445) — Задать пользовательский указатель для callback дерева, например завершения работы.
- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/catalog/archives_mpack.lmx#L446) — Задать обработчик ошибки дерева.
- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/catalog/archives_mpack.lmx#L447) — Задать предельный размер сообщения в байтах и предельное число узлов.
- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/catalog/archives_mpack.lmx#L448) — Задать функцию завершения работы при уничтожении дерева.
- [`document\binary\mpack_tree_size`](../../docs/core_catalog/catalog/archives_mpack.lmx#L449)
- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/catalog/archives_mpack.lmx#L451) — Попытаться разобрать сообщение MessagePack из неблокирующего потока в дерево неизменяемых узлов.
- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L251)
- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L252)
- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L253)
- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L254)
- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L255)
- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L256)
- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L257)

[Все группы операторов](../operators.ru.md)
