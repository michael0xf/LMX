# Типы и значения

Типы и значения — библиотеки CMP, MPack, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `value`, `obj`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `buffer`, `buffer_size` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | Скаляр, из которого строится тег, или число для перестановки байтов. В SDL_Swap* arg1 — само число, а не адрес массива. |

- [`document\binary\SDL_Swap16`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56197)
- [`document\binary\SDL_Swap32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56209)
- [`document\binary\SDL_Swap64`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56221)
- [`document\binary\SDL_SwapFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41851) — Поменять порядок байтов числа с плавающей точкой.
- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1626)
- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1662)
- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1674)
- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1686)
- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1698)
- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1734)
- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1806)
- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1592)
- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1618)
- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1645)
- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1658)
- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1710)
- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1749)
- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1762)
- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1825)
- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1849)
- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1873)
- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1885)
- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1945)
- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1981)
- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1993)
- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5256)
- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5411)
- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5423)
- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5512)
- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5524)
- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5536)
- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5548)
- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5560)
- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5572)
- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5584)
- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5633)
- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5660)
- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5711)
- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5724)
- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5778)
- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5791)
- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5841)
- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5853)
- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5867)
- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5881)
- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5894)
- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5906)
- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5918)
- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6026)
- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6038)
- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6050)
- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6062)
- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6074)
- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6724) — Выполнить сужающее преобразование непосредственно над 64-битным представлением double.
- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7031)
- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7043) — Получить логическое значение тега `bool`.
- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7110)
- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7183)
- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7195)
- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7207) — Получить знаковое целочисленное значение тега `int`.
- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7243) — Создать тег `bool`.
- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7279) — Создать тег целого числа со знаком.
- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7314) — Создать тег `double` из двоичного представления в `uint64_t`.
- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7326) — Создать тег `float` из двоичного представления в `uint32_t`.
- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7361) — Создать тег беззнакового целого числа.
- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7408)
- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7420)
- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7479)
- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7491) — Получить беззнаковое целочисленное значение тега `uint`.

### Массивы, map и обход узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1193)
- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1205)
- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1314)
- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1614)
- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1650)
- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1722)
- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1830)
- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1843)
- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1920)
- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1933)
- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1566)
- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1684)
- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1801)
- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1909)
- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5207)
- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5220)
- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5232)
- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5244)
- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5268) — Проверить корректность строки UTF-8 узла.
- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5280) — Проверить корректность строки UTF-8 узла и отсутствие NUL.
- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5292)
- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5305) — Проверить, что строка узла не содержит NUL, скопировать её в буфер и добавить завершающий ноль.
- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5319) — Скопировать байты узла в заданный буфер и вернуть число байтов узла.
- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5333) — Проверить корректность строки UTF-8 узла, скопировать её в буфер и вернуть число байтов.
- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5347) — Проверить корректность строки UTF-8 узла и отсутствие NUL, скопировать её в буфер и добавить завершающий ноль.
- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5361) — Выделить память через `MPACK_MALLOC()` и скопировать в неё строку узла с завершающим нулём.
- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5374)
- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5386) — Выделить память через `MPACK_MALLOC()` и скопировать в неё байты узла.
- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5399)
- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5435) — Найти в массиве строку, совпадающую с указанным узлом, и вернуть её индекс.
- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5449) — Найти в массиве строку, совпадающую с указанным узлом; вернуть индекс или count, если совпадений нет.
- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5463)
- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5475)
- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5487) — Проверить, что узел имеет тип `bool` и значение `false`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5499) — Установить состояние ошибки для дерева узла и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5596)
- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5608)
- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5620)
- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5646)
- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5673)
- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5685)
- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5698)
- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5737)
- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5750)
- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5764)
- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5804)
- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5817) — Проверить, что узел обозначает отсутствующий узел, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5829) — Проверить тип узла `nil`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5930)
- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5942)
- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5954)
- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5966)
- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5978)
- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5990)
- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6002) — Проверить, что узел имеет тип `bool` и значение `true`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6014)
- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6086) — Выделить память через `MPACK_MALLOC()` и скопировать в неё строку UTF-8 узла с завершающим нулём.
- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6983)
- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6995) — Получить число элементов тега массива.
- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7219) — Создать тег массива.
- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7291) — Создать тег словаря.
- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7373)
- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7385) — Получить число пар ключ–значение тега словаря.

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

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `obj`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `length`, `buffer`, `buflen`, `next`, `size`, `result` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `data`, `type`, `exttype`, `string`, `flags` | Строка/байты и их тип, код extension или семантический тег. Флаги и пределы выбирают представление и допустимый диапазон. |

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1229)
- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1241)
- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1254)
- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1269)
- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1284)
- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1299)
- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1638)
- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1782)
- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1881)
- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1893)
- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1947)
- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1579)
- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1631)
- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1723)
- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1813)
- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1861)
- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1957)
- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2029)
- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2044)
- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7007)
- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7019) — Получить длину тега `bin` в байтах.
- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7055) — Получить длину тега `str`, `bin` или `ext` в байтах.
- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7135)
- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7148) — Получить тип расширения `exttype` тега `ext`.
- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7160) — Получить длину тега `ext` в байтах.
- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7231) — Создать тег `bin`.
- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7255) — Создать тег `ext`.
- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7338) — Создать тег `str`.
- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7432)
- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7444) — Получить длину тега `str` в байтах.
- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7949) — Получить строковое имя типа MPack.

### Типы, теги и пустые значения

| Аргументы | Назначение и использование |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `obj`, `value`, `it`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `buffer`, `buffer_size`, `out` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Строка/байты и их тип, код extension или семантический тег. Флаги и пределы выбирают представление и допустимый диапазон. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9164) — Проверить, пуст ли `UsefulBuf`.
- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9176) — Проверить, пуст ли `UsefulBufC`.
- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9188) — Проверить, равен ли `UsefulBuf` значению `NULLUsefulBuf`.
- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9200) — Проверить, равен ли `UsefulBufC` значению `NULLUsefulBufC`.
- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9212) — Проверить, равен ли `UsefulBuf` значению `NULLUsefulBuf` или пуст.
- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9224) — Проверить, равен ли `UsefulBufC` значению `NULLUsefulBufC` или пуст.
- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9236) — Найти первый байт, отличающийся от заданного значения.
- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9881) — Вернуть 1, если в UsefulOutBuf_Init() был передан NULL вместо буфера.
- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1217)
- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1710)
- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1746)
- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1758)
- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1770)
- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1794)
- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1818)
- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1857)
- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1869)
- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1907)
- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1962)
- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1975)
- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1605)
- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1671)
- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1697)
- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1736)
- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1775)
- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1788)
- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1837)
- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1897)
- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1921)
- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1933)
- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1969)
- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2005)
- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2017)
- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2766)
- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2779)
- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2792)
- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2806)
- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5194)
- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7067) — Сравнить два тега в фиксированном произвольном порядке.
- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7080) — Записать отладочное описание тега в заданный буфер.
- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7094) — Записать отладочное описание тега в виде, похожем на JSON, в заданный буфер.
- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7122) — Проверить равенство двух тегов.
- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7172)
- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7268) — Создать тег `bool` со значением `false`.
- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7303) — Создать тег `nil`.
- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7350) — Создать тег `bool` со значением `true`.
- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7397)
- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7456)
- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7467) — Получить тип тега.
- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7824)
- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7836)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
