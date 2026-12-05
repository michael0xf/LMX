# Типы и значения

Типы и значения — библиотеки CMP, MPack, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_cmp.lm3) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | Чтение и запись MessagePack, теги и деревья. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Перестановка байтов чисел фиксированной ширины. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

<a id="purpose-values"></a>
## Типы и значения

Значение содержит тип и соответствующую нагрузку. Сначала определяют тип, затем читают число, строку или размер контейнера; типизированный тег MessagePack отличается от содержимого массива.

### Численные значения и порядок байтов

- `document\binary\SDL_Swap16`
- `document\binary\SDL_Swap32`
- `document\binary\SDL_Swap64`
- `document\binary\SDL_SwapFloat` — Поменять порядок байтов числа с плавающей точкой.
- `document\binary\cbor_value_is_boolean`
- `document\binary\cbor_value_is_double`
- `document\binary\cbor_value_is_float`
- `document\binary\cbor_value_is_half_float`
- `document\binary\cbor_value_is_integer`
- `document\binary\cbor_value_is_negative_integer`
- `document\binary\cbor_value_is_unsigned_integer`
- `document\binary\cmp_object_as_bool`
- `document\binary\cmp_object_as_double`
- `document\binary\cmp_object_as_float`
- `document\binary\cmp_object_as_int`
- `document\binary\cmp_object_as_sinteger`
- `document\binary\cmp_object_as_uint`
- `document\binary\cmp_object_as_uinteger`
- `document\binary\cmp_object_is_bool`
- `document\binary\cmp_object_is_double`
- `document\binary\cmp_object_is_float`
- `document\binary\cmp_object_is_int`
- `document\binary\cmp_object_is_sinteger`
- `document\binary\cmp_object_is_uint`
- `document\binary\cmp_object_is_uinteger`
- `document\binary\mpack_node_bool`
- `document\binary\mpack_node_double`
- `document\binary\mpack_node_double_strict`
- `document\binary\mpack_node_float`
- `document\binary\mpack_node_float_strict`
- `document\binary\mpack_node_i16`
- `document\binary\mpack_node_i32`
- `document\binary\mpack_node_i64`
- `document\binary\mpack_node_i8`
- `document\binary\mpack_node_int`
- `document\binary\mpack_node_map_contains_int`
- `document\binary\mpack_node_map_contains_uint`
- `document\binary\mpack_node_map_int`
- `document\binary\mpack_node_map_int_optional`
- `document\binary\mpack_node_map_uint`
- `document\binary\mpack_node_map_uint_optional`
- `document\binary\mpack_node_print`
- `document\binary\mpack_node_print_to_buffer`
- `document\binary\mpack_node_print_to_callback`
- `document\binary\mpack_node_print_to_file`
- `document\binary\mpack_node_print_to_stdout`
- `document\binary\mpack_node_raw_double`
- `document\binary\mpack_node_raw_float`
- `document\binary\mpack_node_u16`
- `document\binary\mpack_node_u32`
- `document\binary\mpack_node_u64`
- `document\binary\mpack_node_u8`
- `document\binary\mpack_node_uint`
- `document\binary\mpack_shorten_raw_double_to_float` — Выполнить сужающее преобразование непосредственно над 64-битным представлением double.
- `document\binary\mpack_tag_bool`
- `document\binary\mpack_tag_bool_value` — Получить логическое значение тега `bool`.
- `document\binary\mpack_tag_double`
- `document\binary\mpack_tag_float`
- `document\binary\mpack_tag_int`
- `document\binary\mpack_tag_int_value` — Получить знаковое целочисленное значение тега `int`.
- `document\binary\mpack_tag_make_bool` — Создать тег `bool`.
- `document\binary\mpack_tag_make_int` — Создать тег целого числа со знаком.
- `document\binary\mpack_tag_make_raw_double` — Создать тег `double` из двоичного представления в `uint64_t`.
- `document\binary\mpack_tag_make_raw_float` — Создать тег `float` из двоичного представления в `uint32_t`.
- `document\binary\mpack_tag_make_uint` — Создать тег беззнакового целого числа.
- `document\binary\mpack_tag_raw_double_value`
- `document\binary\mpack_tag_raw_float_value`
- `document\binary\mpack_tag_uint`
- `document\binary\mpack_tag_uint_value` — Получить беззнаковое целочисленное значение тега `uint`.

### Массивы, map и обход узлов

- `document\binary\cbor_value_advance`
- `document\binary\cbor_value_advance_fixed`
- `document\binary\cbor_value_enter_container`
- `document\binary\cbor_value_is_array`
- `document\binary\cbor_value_is_container`
- `document\binary\cbor_value_is_map`
- `document\binary\cbor_value_leave_container`
- `document\binary\cbor_value_map_find_value`
- `document\binary\cbor_value_to_pretty_advance`
- `document\binary\cbor_value_to_pretty_advance_flags`
- `document\binary\cmp_object_as_array`
- `document\binary\cmp_object_as_map`
- `document\binary\cmp_object_is_array`
- `document\binary\cmp_object_is_map`
- `document\binary\mpack_node_array_at`
- `document\binary\mpack_node_array_length`
- `document\binary\mpack_node_bin_data`
- `document\binary\mpack_node_bin_size`
- `document\binary\mpack_node_check_utf8` — Проверить корректность строки UTF-8 узла.
- `document\binary\mpack_node_check_utf8_cstr` — Проверить корректность строки UTF-8 узла и отсутствие NUL.
- `document\binary\mpack_node_child`
- `document\binary\mpack_node_copy_cstr` — Проверить, что строка узла не содержит NUL, скопировать её в буфер и добавить завершающий ноль.
- `document\binary\mpack_node_copy_data` — Скопировать байты узла в заданный буфер и вернуть число байтов узла.
- `document\binary\mpack_node_copy_utf8` — Проверить корректность строки UTF-8 узла, скопировать её в буфер и вернуть число байтов.
- `document\binary\mpack_node_copy_utf8_cstr` — Проверить корректность строки UTF-8 узла и отсутствие NUL, скопировать её в буфер и добавить завершающий ноль.
- `document\binary\mpack_node_cstr_alloc` — Выделить память через `MPACK_MALLOC()` и скопировать в неё строку узла с завершающим нулём.
- `document\binary\mpack_node_data`
- `document\binary\mpack_node_data_alloc` — Выделить память через `MPACK_MALLOC()` и скопировать в неё байты узла.
- `document\binary\mpack_node_data_len`
- `document\binary\mpack_node_enum` — Найти в массиве строку, совпадающую с указанным узлом, и вернуть её индекс.
- `document\binary\mpack_node_enum_optional` — Найти в массиве строку, совпадающую с указанным узлом; вернуть индекс или count, если совпадений нет.
- `document\binary\mpack_node_error`
- `document\binary\mpack_node_exttype`
- `document\binary\mpack_node_false` — Проверить, что узел имеет тип `bool` и значение `false`, иначе выдать `mpack_error_type`.
- `document\binary\mpack_node_flag_error` — Установить состояние ошибки для дерева узла и вызвать callback ошибки, если он задан.
- `document\binary\mpack_node_is_missing`
- `document\binary\mpack_node_is_nil`
- `document\binary\mpack_node_map_contains_cstr`
- `document\binary\mpack_node_map_contains_str`
- `document\binary\mpack_node_map_count`
- `document\binary\mpack_node_map_cstr`
- `document\binary\mpack_node_map_cstr_optional`
- `document\binary\mpack_node_map_key_at`
- `document\binary\mpack_node_map_str`
- `document\binary\mpack_node_map_str_optional`
- `document\binary\mpack_node_map_value_at`
- `document\binary\mpack_node_missing` — Проверить, что узел обозначает отсутствующий узел, иначе выдать `mpack_error_type`.
- `document\binary\mpack_node_nil` — Проверить тип узла `nil`, иначе выдать `mpack_error_type`.
- `document\binary\mpack_node_str`
- `document\binary\mpack_node_strlen`
- `document\binary\mpack_node_tag`
- `document\binary\mpack_node_timestamp`
- `document\binary\mpack_node_timestamp_nanoseconds`
- `document\binary\mpack_node_timestamp_seconds`
- `document\binary\mpack_node_true` — Проверить, что узел имеет тип `bool` и значение `true`, иначе выдать `mpack_error_type`.
- `document\binary\mpack_node_type`
- `document\binary\mpack_node_utf8_cstr_alloc` — Выделить память через `MPACK_MALLOC()` и скопировать в неё строку UTF-8 узла с завершающим нулём.
- `document\binary\mpack_tag_array`
- `document\binary\mpack_tag_array_count` — Получить число элементов тега массива.
- `document\binary\mpack_tag_make_array` — Создать тег массива.
- `document\binary\mpack_tag_make_map` — Создать тег словаря.
- `document\binary\mpack_tag_map`
- `document\binary\mpack_tag_map_count` — Получить число пар ключ–значение тега словаря.

<a id="example-capi_16462462601c975c"></a>
#### Пример: `document\binary\mpack_tag_array_count`

Чтение числа элементов из корректного тега массива.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_mpack\capi_16462462601c975c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `tag` | Значение `mpack_tag_t`, созданное вызовом `mpack_tag_array(3)`, с типом `mpack_type_array`. |

Условия примера:

- Требуется точное размещение полей тега. Функция проверяет утверждение о типе array, поэтому другой тип тега для этого примера не подходит.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/archives_mpack.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/archives_mpack.help.lmx#L61)

### Строки и двоичные значения

- `document\binary\cbor_value_begin_string_iteration`
- `document\binary\cbor_value_calculate_string_length`
- `document\binary\cbor_value_copy_byte_string`
- `document\binary\cbor_value_copy_text_string`
- `document\binary\cbor_value_dup_byte_string`
- `document\binary\cbor_value_dup_text_string`
- `document\binary\cbor_value_is_byte_string`
- `document\binary\cbor_value_is_text_string`
- `document\binary\cbor_value_string_iteration_at_end`
- `document\binary\cbor_value_text_string_equals`
- `document\binary\cbor_value_to_pretty_stream`
- `document\binary\cmp_object_as_bin`
- `document\binary\cmp_object_as_ext`
- `document\binary\cmp_object_as_str`
- `document\binary\cmp_object_is_bin`
- `document\binary\cmp_object_is_ext`
- `document\binary\cmp_object_is_str`
- `document\binary\cmp_object_to_bin`
- `document\binary\cmp_object_to_str`
- `document\binary\mpack_tag_bin`
- `document\binary\mpack_tag_bin_length` — Получить длину тега `bin` в байтах.
- `document\binary\mpack_tag_bytes` — Получить длину тега `str`, `bin` или `ext` в байтах.
- `document\binary\mpack_tag_ext`
- `document\binary\mpack_tag_ext_exttype` — Получить тип расширения `exttype` тега `ext`.
- `document\binary\mpack_tag_ext_length` — Получить длину тега `ext` в байтах.
- `document\binary\mpack_tag_make_bin` — Создать тег `bin`.
- `document\binary\mpack_tag_make_ext` — Создать тег `ext`.
- `document\binary\mpack_tag_make_str` — Создать тег `str`.
- `document\binary\mpack_tag_str`
- `document\binary\mpack_tag_str_length` — Получить длину тега `str` в байтах.
- `document\binary\mpack_type_to_string` — Получить строковое имя типа MPack.

### Типы, теги и пустые значения

- `document\binary\UsefulBuf_IsEmpty` — Проверить, пуст ли `UsefulBuf`.
- `document\binary\UsefulBuf_IsEmptyC` — Проверить, пуст ли `UsefulBufC`.
- `document\binary\UsefulBuf_IsNULL` — Проверить, равен ли `UsefulBuf` значению `NULLUsefulBuf`.
- `document\binary\UsefulBuf_IsNULLC` — Проверить, равен ли `UsefulBufC` значению `NULLUsefulBufC`.
- `document\binary\UsefulBuf_IsNULLOrEmpty` — Проверить, равен ли `UsefulBuf` значению `NULLUsefulBuf` или пуст.
- `document\binary\UsefulBuf_IsNULLOrEmptyC` — Проверить, равен ли `UsefulBufC` значению `NULLUsefulBufC` или пуст.
- `document\binary\UsefulBuf_IsValue` — Найти первый байт, отличающийся от заданного значения.
- `document\binary\UsefulOutBuf_IsBufferNULL` — Вернуть 1, если в UsefulOutBuf_Init() был передан NULL вместо буфера.
- `document\binary\cbor_value_at_end`
- `document\binary\cbor_value_is_length_known`
- `document\binary\cbor_value_is_null`
- `document\binary\cbor_value_is_simple_type`
- `document\binary\cbor_value_is_tag`
- `document\binary\cbor_value_is_undefined`
- `document\binary\cbor_value_is_valid`
- `document\binary\cbor_value_reparse`
- `document\binary\cbor_value_skip_tag`
- `document\binary\cbor_value_to_pretty`
- `document\binary\cbor_value_validate`
- `document\binary\cbor_value_validate_basic`
- `document\binary\cmp_object_as_char`
- `document\binary\cmp_object_as_long`
- `document\binary\cmp_object_as_short`
- `document\binary\cmp_object_as_uchar`
- `document\binary\cmp_object_as_ulong`
- `document\binary\cmp_object_as_ushort`
- `document\binary\cmp_object_is_char`
- `document\binary\cmp_object_is_long`
- `document\binary\cmp_object_is_nil`
- `document\binary\cmp_object_is_short`
- `document\binary\cmp_object_is_uchar`
- `document\binary\cmp_object_is_ulong`
- `document\binary\cmp_object_is_ushort`
- `document\binary\cmp_skip_object`
- `document\binary\cmp_skip_object_flat`
- `document\binary\cmp_skip_object_limit`
- `document\binary\cmp_skip_object_no_limit`
- `document\binary\mpack_node`
- `document\binary\mpack_tag_cmp` — Сравнить два тега в фиксированном произвольном порядке.
- `document\binary\mpack_tag_debug_describe` — Записать отладочное описание тега в заданный буфер.
- `document\binary\mpack_tag_debug_pseudo_json` — Записать отладочное описание тега в виде, похожем на JSON, в заданный буфер.
- `document\binary\mpack_tag_equal` — Проверить равенство двух тегов.
- `document\binary\mpack_tag_false`
- `document\binary\mpack_tag_make_false` — Создать тег `bool` со значением `false`.
- `document\binary\mpack_tag_make_nil` — Создать тег `nil`.
- `document\binary\mpack_tag_make_true` — Создать тег `bool` со значением `true`.
- `document\binary\mpack_tag_nil`
- `document\binary\mpack_tag_true`
- `document\binary\mpack_tag_type` — Получить тип тега.
- `document\binary\mpack_tree_missing_node`
- `document\binary\mpack_tree_nil_node`

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
