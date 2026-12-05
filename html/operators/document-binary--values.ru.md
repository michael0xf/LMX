# Типы и значения

Типы и значения — библиотеки CMP, MPack, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L479) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L3146) | Чтение и запись MessagePack, теги и деревья. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L18590) | Перестановка байтов чисел фиксированной ширины. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L10507) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L18650) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

<a id="purpose-values"></a>
## Типы и значения

Значение содержит тип и соответствующую нагрузку. Сначала определяют тип, затем читают число, строку или размер контейнера; типизированный тег MessagePack отличается от содержимого массива.

### Численные значения и порядок байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `value`, `obj`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `buffer`, `buffer_size` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | Скаляр, из которого строится тег, или число для перестановки байтов. В SDL_Swap* arg1 — само число, а не адрес массива. |

- [`document\binary\Swap16`](../../docs/core_catalog/bindings/document.lm2#L18596)
- [`document\binary\Swap32`](../../docs/core_catalog/bindings/document.lm2#L18601)
- [`document\binary\Swap64`](../../docs/core_catalog/bindings/document.lm2#L18606)
- [`document\binary\SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L18616) — Поменять порядок байтов числа с плавающей точкой.
- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L19105)
- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L19115)
- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L19120)
- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L19125)
- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L19130)
- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L19145)
- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L19175)
- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L1584)
- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L1611)
- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L1632)
- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L1643)
- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L1621)
- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L1648)
- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1713)
- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L1493)
- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L1503)
- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L1513)
- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L1518)
- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L1543)
- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L1558)
- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1563)
- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L5397)
- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L5422)
- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5427)
- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L5447)
- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5452)
- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L5457)
- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L5462)
- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L5467)
- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L5472)
- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L5477)
- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3262)
- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3498)
- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3267)
- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3272)
- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3503)
- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3508)
- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L5507)
- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3349)
- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3285)
- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3336)
- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L5512)
- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5517)
- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5522)
- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L5567)
- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L5572)
- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L5577)
- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L5582)
- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L5587)
- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L6375) — Выполнить сужающее преобразование непосредственно над 64-битным представлением double.
- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L3152)
- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6006) — Получить логическое значение тега `bool`.
- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L3168)
- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L3179)
- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L3221)
- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6026) — Получить знаковое целочисленное значение тега `int`.
- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L3157) — Создать тег `bool`.
- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L3226) — Создать тег целого числа со знаком.
- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6385) — Создать тег `double` из двоичного представления в `uint64_t`.
- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6364) — Создать тег `float` из двоичного представления в `uint32_t`.
- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L6390) — Создать тег беззнакового целого числа.
- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/document.lm2#L6036)
- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/document.lm2#L6041)
- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L6395)
- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6056) — Получить беззнаковое целочисленное значение тега `uint`.

### Массивы, map и обход узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L18967)
- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L18972)
- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L19013)
- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L19100)
- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L18987)
- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L19140)
- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L19018)
- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L19030)
- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L19059)
- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L18751)
- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L1675)
- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L1685)
- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L1483)
- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L1528)
- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3455)
- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L5382)
- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L5387)
- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L5392)
- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L5402) — Проверить корректность строки UTF-8 узла.
- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5407) — Проверить корректность строки UTF-8 узла и отсутствие NUL.
- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3444)
- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3378) — Проверить, что строка узла не содержит NUL, скопировать её в буфер и добавить завершающий ноль.
- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3361) — Скопировать байты узла в заданный буфер и вернуть число байтов узла.
- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3366) — Проверить корректность строки UTF-8 узла, скопировать её в буфер и вернуть число байтов.
- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3383) — Проверить корректность строки UTF-8 узла и отсутствие NUL, скопировать её в буфер и добавить завершающий ноль.
- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3476) — Выделить память через `MPACK_MALLOC()` и скопировать в неё строку узла с завершающим нулём.
- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L5412)
- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3481) — Выделить память через `MPACK_MALLOC()` и скопировать в неё байты узла.
- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L5417)
- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L3298) — Найти в массиве строку, совпадающую с указанным узлом, и вернуть её индекс.
- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3303) — Найти в массиве строку, совпадающую с указанным узлом; вернуть индекс или count, если совпадений нет.
- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L5432)
- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L5437)
- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L5442) — Проверить, что узел имеет тип `bool` и значение `false`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L5598) — Установить состояние ошибки для дерева узла и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L5482)
- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L5487)
- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L3315)
- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3395)
- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L5492)
- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L3320)
- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L3325)
- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3460)
- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L3400)
- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L3405)
- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3465)
- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L5497) — Проверить, что узел обозначает отсутствующий узел, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L5502) — Проверить тип узла `nil`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L5527)
- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L5532)
- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L5537)
- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5542)
- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L5547)
- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5552)
- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L5557) — Проверить, что узел имеет тип `bool` и значение `true`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L5562)
- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3486) — Выделить память через `MPACK_MALLOC()` и скопировать в неё строку UTF-8 узла с завершающим нулём.
- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L3190)
- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L5996) — Получить число элементов тега массива.
- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L6334) — Создать тег массива.
- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L6339) — Создать тег словаря.
- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L3195)
- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6031) — Получить число пар ключ–значение тега словаря.

<a id="example-capi_16462462601c975c"></a>
#### Пример: `document\binary\mpack_tag_array_count`

Чтение числа элементов из корректного тега массива.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\mpack\prepared\mpack_tag_array_count(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `tag` | Значение `mpack_tag_t`, созданное вызовом `mpack_tag_array(3)`, с типом `mpack_type_array`. |

Условия примера:

- Требуется точное размещение полей тега. Функция проверяет утверждение о типе array, поэтому другой тип тега для этого примера не подходит.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/archives_mpack.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/archives_mpack.help.lmx#L62)

### Строки и двоичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `obj`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `length`, `buffer`, `buflen`, `next`, `size`, `result` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `data`, `type`, `exttype`, `string`, `flags` | Строка/байты и их тип, код extension или семантический тег. Флаги и пределы выбирают представление и допустимый диапазон. |

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L19085)
- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L19253)
- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L19198)
- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L19203)
- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L19208)
- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L19213)
- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L19110)
- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L19165)
- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L19185)
- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L19351)
- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L18659)
- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L1680)
- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L1702)
- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L1690)
- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L1488)
- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L1508)
- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L1548)
- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L753)
- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L758)
- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L3205)
- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6001) — Получить длину тега `bin` в байтах.
- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6011) — Получить длину тега `str`, `bin` или `ext` в байтах.
- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L3238)
- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6016) — Получить тип расширения `exttype` тега `ext`.
- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6021) — Получить длину тега `ext` в байтах.
- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L6349) — Создать тег `bin`.
- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L3250) — Создать тег `ext`.
- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L6354) — Создать тег `str`.
- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L3210)
- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6046) — Получить длину тега `str` в байтах.
- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L5608) — Получить строковое имя типа MPack.

### Типы, теги и пустые значения

| Аргументы | Назначение и использование |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `obj`, `value`, `it`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `buffer`, `buffer_size`, `out` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Строка/байты и их тип, код extension или семантический тег. Флаги и пределы выбирают представление и допустимый диапазон. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L13911) — Проверить, пуст ли `UsefulBuf`.
- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L13916) — Проверить, пуст ли `UsefulBufC`.
- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L13921) — Проверить, равен ли `UsefulBuf` значению `NULLUsefulBuf`.
- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L13926) — Проверить, равен ли `UsefulBufC` значению `NULLUsefulBufC`.
- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L13931) — Проверить, равен ли `UsefulBuf` значению `NULLUsefulBuf` или пуст.
- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L13936) — Проверить, равен ли `UsefulBufC` значению `NULLUsefulBufC` или пуст.
- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L10644) — Найти первый байт, отличающийся от заданного значения.
- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14739) — Вернуть 1, если в UsefulOutBuf_Init() был передан NULL вместо буфера.
- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L18977)
- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L19135)
- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L19150)
- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L19155)
- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L19160)
- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L19170)
- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L19180)
- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L18992)
- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L18997)
- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L19054)
- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L18846)
- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L19002)
- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L1595)
- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L1616)
- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L1659)
- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L1600)
- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L1718)
- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L1664)
- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L1498)
- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L1523)
- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L1533)
- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L1538)
- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L1553)
- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L1568)
- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L1573)
- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1272)
- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1277)
- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L836)
- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L1078)
- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/document.lm2#L6148)
- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L5367) — Сравнить два тега в фиксированном произвольном порядке.
- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3417) — Записать отладочное описание тега в заданный буфер.
- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3432) — Записать отладочное описание тега в виде, похожем на JSON, в заданный буфер.
- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L5372) — Проверить равенство двух тегов.
- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L5320)
- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L5325) — Создать тег `bool` со значением `false`.
- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L5330) — Создать тег `nil`.
- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L5335) — Создать тег `bool` со значением `true`.
- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L5340)
- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L5345)
- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6051) — Получить тип тега.
- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6101)
- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6106)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
