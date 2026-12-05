# Кодирование и запись — 2

Кодирование и запись — библиотеки CMP, MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_cmp.lm3) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_nanopb.lm3) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-write"></a>
## Кодирование и запись

Кодер последовательно записывает значения и границы контейнеров. После массива или map закрывают его вложенность, затем завершают кодирование и получают фактический диапазон выходных байтов.

### Контейнеры и поля map

- `document\binary\cmp_write_map`
- `document\binary\cmp_write_map16`
- `document\binary\cmp_write_map32`
- `document\binary\mpack_finish_array` — Завершить запись массива.
- `document\binary\mpack_finish_map` — Завершить запись словаря.
- `document\binary\mpack_start_array`
- `document\binary\mpack_start_map`

### Числа и логические значения

- `document\binary\cmp_write_float`
- `document\binary\cmp_write_integer`
- `document\binary\cmp_write_s16`
- `document\binary\cmp_write_s32`
- `document\binary\cmp_write_s64`
- `document\binary\cmp_write_s8`
- `document\binary\cmp_write_u16`
- `document\binary\cmp_write_u32`
- `document\binary\cmp_write_u64`
- `document\binary\cmp_write_u8`
- `document\binary\cmp_write_u8_as_bool`
- `document\binary\cmp_write_uinteger`
- `document\binary\mpack_print_append`
- `document\binary\mpack_print_append_cstr`
- `document\binary\mpack_store_double`
- `document\binary\mpack_store_float`
- `document\binary\mpack_store_u16`
- `document\binary\mpack_store_u32`
- `document\binary\mpack_store_u64`
- `document\binary\mpack_store_u8`
- `document\binary\mpack_write_bool`
- `document\binary\mpack_write_double`
- `document\binary\mpack_write_float`
- `document\binary\mpack_write_int` — Записать целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_raw_double` — Записать double по битовому представлению uint64_t.
- `document\binary\mpack_write_raw_float` — Записать float по битовому представлению uint32_t.
- `document\binary\mpack_write_u16` — Записать 16-битное беззнаковое целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_u32` — Записать 32-битное беззнаковое целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_u64` — Записать 64-битное беззнаковое целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_u8` — Записать 8-битное беззнаковое целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_uint` — Записать беззнаковое целое в наиболее компактном доступном представлении.
- `document\binary\pb_encode_float_as_double`
- `document\binary\pb_encode_svarint`
- `document\binary\pb_encode_varint`

<a id="example-capi_c147d1fb808842eb"></a>
#### Пример: `document\binary\pb_encode_varint`

Кодирование беззнакового числа 150 в двухбайтовый varint Protocol Buffers.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_nanopb\capi_c147d1fb808842eb(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `stream` | Доступный для записи `pb_ostream_t`, созданный через `pb_ostream_from_buffer` поверх живого двухбайтового выходного буфера. Перед каждой проверкой поток сбрасывается. |
| `value` | `150` — Беззнаковое целое для кодирования. |

Условия примера:

- Поток и буфер должны жить до завершения вызова. После успешного кодирования проверьте `bytes_written = 2` и выходные байты `[150, 1]`.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/archives_nanopb.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/archives_nanopb.help.lmx#L81)

### Строки, байты и специальные значения

- `document\binary\cmp_write_fixext16_marker`
- `document\binary\cmp_write_fixext1_marker`
- `document\binary\cmp_write_fixext2`
- `document\binary\cmp_write_fixext2_marker`
- `document\binary\cmp_write_fixext4`
- `document\binary\cmp_write_fixext4_marker`
- `document\binary\cmp_write_fixext8`
- `document\binary\cmp_write_fixext8_marker`
- `document\binary\cmp_write_fixstr`
- `document\binary\cmp_write_fixstr_marker`
- `document\binary\cmp_write_nil`
- `document\binary\cmp_write_str`
- `document\binary\cmp_write_str16`
- `document\binary\cmp_write_str16_marker`
- `document\binary\cmp_write_str32`
- `document\binary\cmp_write_str32_marker`
- `document\binary\cmp_write_str8`
- `document\binary\cmp_write_str8_marker`
- `document\binary\cmp_write_str_marker`
- `document\binary\cmp_write_str_marker_v4`
- `document\binary\cmp_write_str_v4`
- `document\binary\mpack_finish_bin` — Завершить запись двоичного блока.
- `document\binary\mpack_finish_ext` — Завершить запись двоичного блока расширенного типа.
- `document\binary\mpack_finish_str` — Завершить запись строки.
- `document\binary\mpack_start_bin` — Начать двоичный блок. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_bin().
- `document\binary\mpack_start_ext` — Начать объект расширенного типа. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_ext().
- `document\binary\mpack_start_str` — Начать строку. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_str().
- `document\binary\mpack_write_bin` — Записать двоичный блок.
- `document\binary\mpack_write_bytes` — Записать часть байтов строки, двоичного блока или объекта расширенного типа, начатого через mpack_write_tag() или mpack_start_*().
- `document\binary\mpack_write_cstr` — Записать строку без завершающего NUL.
- `document\binary\mpack_write_cstr_or_nil` — Записать строку или nil, если cstr равен NULL; завершающий NUL не записывается.
- `document\binary\mpack_write_ext` — Записать объект расширенного типа.
- `document\binary\mpack_write_nil`
- `document\binary\mpack_write_object_bytes` — Записать уже закодированный объект MessagePack.
- `document\binary\mpack_write_str`
- `document\binary\mpack_write_tag` — Записать заголовок объекта MessagePack — тег MPack.
- `document\binary\mpack_write_timestamp_struct`
- `document\binary\mpack_write_utf8_cstr` — Записать строку с проверкой UTF-8 без завершающего NUL.
- `document\binary\mpack_write_utf8_cstr_or_nil` — Записать строку с проверкой UTF-8 или nil, если cstr равен NULL; завершающий NUL не записывается.
- `document\binary\mpack_writer_context`
- `document\binary\mpack_writer_destroy` — Освободить объект записи MPack, сбросив данные и закрыв его поток, если он есть.
- `document\binary\mpack_writer_set_context` — Задать пользовательский указатель для callback записи, например сброса буфера или завершения работы.
- `document\binary\mpack_writer_track_bytes`
- `document\binary\pb_encode_string`
- `document\binary\pb_encode_tag`
- `document\binary\pb_encode_tag_for_field`
- `document\binary\pb_ostream_from_buffer`

### Состояние, буферы и завершение

- `document\binary\cmp_write_fixmap`
- `document\binary\cmp_write_nfix`
- `document\binary\cmp_write_object`
- `document\binary\cmp_write_object_v4`
- `document\binary\cmp_write_pfix`
- `document\binary\cmp_write_sfix`
- `document\binary\cmp_write_true`
- `document\binary\cmp_write_ufix`
- `document\binary\mpack_build_array` — Начать построение массива.
- `document\binary\mpack_build_map` — Начать построение отображения.
- `document\binary\mpack_builder_compound_pop`
- `document\binary\mpack_builder_compound_push`
- `document\binary\mpack_complete_array` — Завершить построение массива.
- `document\binary\mpack_complete_map` — Завершить построение словаря.
- `document\binary\mpack_finish_type` — Завершить запись заданного составного типа.
- `document\binary\mpack_store_i16`
- `document\binary\mpack_store_i32`
- `document\binary\mpack_store_i64`
- `document\binary\mpack_store_i8`
- `document\binary\mpack_write`
- `document\binary\mpack_write_false` — Записать логическое значение false.
- `document\binary\mpack_write_i16` — Записать 16-битное целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_i32` — Записать 32-битное целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_i64` — Записать 64-битное целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_i8` — Записать 8-битное целое в наиболее компактном доступном представлении.
- `document\binary\mpack_write_kv`
- `document\binary\mpack_write_timestamp`
- `document\binary\mpack_write_timestamp_seconds` — Записать временную метку с указанным числом секунд и нулевыми наносекундами.
- `document\binary\mpack_write_true` — Записать логическое значение true.
- `document\binary\mpack_write_utf8` — Записать строку с проверкой UTF-8.
- `document\binary\mpack_writer_buffer_left`
- `document\binary\mpack_writer_buffer_size`
- `document\binary\mpack_writer_buffer_used`
- `document\binary\mpack_writer_error` — Получить состояние ошибки средства записи MPack.
- `document\binary\mpack_writer_flag_error` — Установить состояние ошибки для средства записи и вызвать callback ошибки, если он задан.
- `document\binary\mpack_writer_flush_message` — Сбросить буферизованные данные в нижележащий поток.
- `document\binary\mpack_writer_init` — Инициализировать средство записи MPack с указанным буфером.
- `document\binary\mpack_writer_init_error` — Инициализировать средство записи MPack в состоянии ошибки.
- `document\binary\mpack_writer_init_file`
- `document\binary\mpack_writer_init_filename` — Инициализировать средство записи MPack в файл.
- `document\binary\mpack_writer_init_growable` — Инициализировать средство записи MPack с расширяемым буфером.
- `document\binary\mpack_writer_init_stdfile` — Инициализировать средство записи MPack через FILE.
- `document\binary\mpack_writer_set_error_handler` — Задать обработчик ошибки записи.
- `document\binary\mpack_writer_set_flush` — Задать функцию записи данных при заполнении буфера.
- `document\binary\mpack_writer_set_teardown` — Задать функцию завершения работы при уничтожении средства записи.
- `document\binary\mpack_writer_set_version` — Задать версию спецификации MessagePack для создаваемых данных.
- `document\binary\mpack_writer_track_pop`
- `document\binary\mpack_writer_track_pop_builder`
- `document\binary\mpack_writer_track_push`
- `document\binary\mpack_writer_track_push_builder`
- `document\binary\pb_encode`
- `document\binary\pb_encode_ex`
- `document\binary\pb_encode_fixed32`
- `document\binary\pb_encode_fixed64`
- `document\binary\pb_encode_submessage`
- `document\binary\pb_get_encoded_size`
- `document\binary\pb_write`

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
