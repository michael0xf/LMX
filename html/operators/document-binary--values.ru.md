# Типы и значения

Типы и значения — библиотеки CMP, MPack, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L542) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L3549) | Чтение и запись MessagePack, теги и деревья. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L20745) | Перестановка байтов чисел фиксированной ширины. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L11788) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L20812) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

<a id="purpose-values"></a>
## Типы и значения

Значение содержит тип и соответствующую нагрузку. Сначала определяют тип, затем читают число, строку или размер контейнера; типизированный тег MessagePack отличается от содержимого массива.

### Численные значения и порядок байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `value`, `obj`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `buffer`, `buffer_size` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | Скаляр, из которого строится тег, или число для перестановки байтов. В SDL_Swap* arg1 — само число, а не адрес массива. |

- [`document\binary\Swap16`](../../docs/core_catalog/bindings/document.lm2#L22820)
- [`document\binary\Swap32`](../../docs/core_catalog/bindings/document.lm2#L22821)
- [`document\binary\Swap64`](../../docs/core_catalog/bindings/document.lm2#L22822)
- [`document\binary\SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L22823) — Поменять порядок байтов числа с плавающей точкой.
- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L22967)
- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L22970)
- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L22971)
- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L22972)
- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L22973)
- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L22976)
- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L22982)
- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L23000)
- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L23002)
- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L23004)
- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L23005)
- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L23009)
- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L23012)
- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L23013)
- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L23018)
- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L23020)
- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L23022)
- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L23023)
- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L23028)
- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L23031)
- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L23032)
- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L23306)
- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L23318)
- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L23319)
- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L23326)
- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L23327)
- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L23328)
- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L23329)
- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L23330)
- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L23331)
- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L23332)
- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L23336)
- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L23338)
- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L23342)
- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L23343)
- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L23347)
- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L23348)
- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L23352)
- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L23353)
- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L23354)
- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L23355)
- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L23356)
- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L23357)
- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L23358)
- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L23367)
- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L23368)
- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L23369)
- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L23370)
- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L23371)
- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L23420) — Выполнить сужающее преобразование непосредственно над 64-битным представлением double.
- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L23444)
- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L23445) — Получить логическое значение тега `bool`.
- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L23450)
- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L23456)
- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L23457)
- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L23458) — Получить знаковое целочисленное значение тега `int`.
- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L23461) — Создать тег `bool`.
- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L23464) — Создать тег целого числа со знаком.
- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/document.lm2#L23467) — Создать тег `double` из двоичного представления в `uint64_t`.
- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/document.lm2#L23468) — Создать тег `float` из двоичного представления в `uint32_t`.
- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L23471) — Создать тег беззнакового целого числа.
- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/document.lm2#L23475)
- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/document.lm2#L23476)
- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L23481)
- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L23482) — Получить беззнаковое целочисленное значение тега `uint`.

### Массивы, map и обход узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L22934)
- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L22935)
- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L22943)
- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L22966)
- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L22969)
- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L22975)
- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L22984)
- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L22985)
- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L22991)
- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L22992)
- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L22998)
- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L23007)
- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L23016)
- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L23025)
- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L23302)
- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L23303)
- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L23304)
- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L23305)
- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L23307) — Проверить корректность строки UTF-8 узла.
- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L23308) — Проверить корректность строки UTF-8 узла и отсутствие NUL.
- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L23309)
- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L23310) — Проверить, что строка узла не содержит NUL, скопировать её в буфер и добавить завершающий ноль.
- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L23311) — Скопировать байты узла в заданный буфер и вернуть число байтов узла.
- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L23312) — Проверить корректность строки UTF-8 узла, скопировать её в буфер и вернуть число байтов.
- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L23313) — Проверить корректность строки UTF-8 узла и отсутствие NUL, скопировать её в буфер и добавить завершающий ноль.
- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L23314) — Выделить память через `MPACK_MALLOC()` и скопировать в неё строку узла с завершающим нулём.
- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L23315)
- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L23316) — Выделить память через `MPACK_MALLOC()` и скопировать в неё байты узла.
- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L23317)
- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L23320) — Найти в массиве строку, совпадающую с указанным узлом, и вернуть её индекс.
- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L23321) — Найти в массиве строку, совпадающую с указанным узлом; вернуть индекс или count, если совпадений нет.
- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L23322)
- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L23323)
- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L23324) — Проверить, что узел имеет тип `bool` и значение `false`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L23325) — Установить состояние ошибки для дерева узла и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L23333)
- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L23334)
- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L23335)
- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L23337)
- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L23339)
- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L23340)
- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L23341)
- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L23344)
- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L23345)
- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L23346)
- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L23349)
- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L23350) — Проверить, что узел обозначает отсутствующий узел, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L23351) — Проверить тип узла `nil`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L23359)
- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L23360)
- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L23361)
- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L23362)
- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L23363)
- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L23364)
- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L23365) — Проверить, что узел имеет тип `bool` и значение `true`, иначе выдать `mpack_error_type`.
- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L23366)
- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L23372) — Выделить память через `MPACK_MALLOC()` и скопировать в неё строку UTF-8 узла с завершающим нулём.
- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L23440)
- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L23441) — Получить число элементов тега массива.
- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L23459) — Создать тег массива.
- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L23465) — Создать тег словаря.
- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L23472)
- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L23473) — Получить число пар ключ–значение тега словаря.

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

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L22937)
- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L22938)
- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L22939)
- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L22940)
- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L22941)
- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L22942)
- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L22968)
- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L22980)
- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L22988)
- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L22989)
- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L22993)
- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L22999)
- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L23003)
- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L23010)
- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L23017)
- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L23021)
- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L23029)
- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L23035)
- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L23036)
- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L23442)
- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L23443) — Получить длину тега `bin` в байтах.
- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L23446) — Получить длину тега `str`, `bin` или `ext` в байтах.
- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L23452)
- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L23453) — Получить тип расширения `exttype` тега `ext`.
- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L23454) — Получить длину тега `ext` в байтах.
- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L23460) — Создать тег `bin`.
- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L23462) — Создать тег `ext`.
- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L23469) — Создать тег `str`.
- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L23477)
- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L23478) — Получить длину тега `str` в байтах.
- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L23517) — Получить строковое имя типа MPack.

### Типы, теги и пустые значения

| Аргументы | Назначение и использование |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `obj`, `value`, `it`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `buffer`, `buffer_size`, `out` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Строка/байты и их тип, код extension или семантический тег. Флаги и пределы выбирают представление и допустимый диапазон. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L22837) — Проверить, пуст ли `UsefulBuf`.
- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L22838) — Проверить, пуст ли `UsefulBufC`.
- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L22839) — Проверить, равен ли `UsefulBuf` значению `NULLUsefulBuf`.
- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L22840) — Проверить, равен ли `UsefulBufC` значению `NULLUsefulBufC`.
- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L22841) — Проверить, равен ли `UsefulBuf` значению `NULLUsefulBuf` или пуст.
- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L22842) — Проверить, равен ли `UsefulBufC` значению `NULLUsefulBufC` или пуст.
- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L22843) — Найти первый байт, отличающийся от заданного значения.
- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L22893) — Вернуть 1, если в UsefulOutBuf_Init() был передан NULL вместо буфера.
- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L22936)
- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L22974)
- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L22977)
- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L22978)
- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L22979)
- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L22981)
- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L22983)
- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L22986)
- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L22987)
- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L22990)
- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L22994)
- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L22995)
- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L23001)
- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L23006)
- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L23008)
- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L23011)
- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L23014)
- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L23015)
- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L23019)
- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L23024)
- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L23026)
- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L23027)
- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L23030)
- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L23033)
- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L23034)
- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L23090)
- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L23091)
- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L23092)
- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L23093)
- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/document.lm2#L23301)
- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L23447) — Сравнить два тега в фиксированном произвольном порядке.
- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L23448) — Записать отладочное описание тега в заданный буфер.
- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L23449) — Записать отладочное описание тега в виде, похожем на JSON, в заданный буфер.
- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L23451) — Проверить равенство двух тегов.
- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L23455)
- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L23463) — Создать тег `bool` со значением `false`.
- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L23466) — Создать тег `nil`.
- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L23470) — Создать тег `bool` со значением `true`.
- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L23474)
- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L23479)
- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L23480) — Получить тип тега.
- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L23507)
- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L23508)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
