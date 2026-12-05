# Кодирование и запись — 2

Кодирование и запись — библиотеки CMP, MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `size`, `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3369)
- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3382)
- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3395)
- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4945) — Завершить запись массива.
- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4981) — Завершить запись словаря.
- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6762)
- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6802)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `writer`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `b`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3343)
- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3356)
- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3472)
- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3485)
- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3498)
- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3511)
- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3684)
- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3697)
- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3710)
- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3723)
- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3736)
- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3762)
- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6124)
- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6138)
- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6828)
- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6841)
- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6906)
- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6919)
- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6932)
- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6945)
- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8014)
- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8067)
- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8107)
- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8172) — Записать целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8225) — Записать double по битовому представлению uint64_t.
- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8238) — Записать float по битовому представлению uint32_t.
- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8330) — Записать 16-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8343) — Записать 32-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8356) — Записать 64-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8369) — Записать 8-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8382) — Записать беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L577)
- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L618)
- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L658)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `exttype`, `tag`, `wiretype`, `field_number`, `field` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `buffer` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3196)
- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3209)
- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3222)
- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3236)
- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3249)
- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3263)
- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3276)
- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3290)
- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3316)
- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3330)
- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3421)
- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3537)
- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3551)
- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3565)
- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3578)
- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3592)
- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3605)
- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3619)
- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3632)
- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3645)
- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3658)
- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4957) — Завершить запись двоичного блока.
- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4969) — Завершить запись двоичного блока расширенного типа.
- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4993) — Завершить запись строки.
- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6775) — Начать двоичный блок. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_bin().
- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6788) — Начать объект расширенного типа. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_ext().
- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6815) — Начать строку. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_str().
- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8000) — Записать двоичный блок.
- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8027) — Записать часть байтов строки, двоичного блока или объекта расширенного типа, начатого через mpack_write_tag() или mpack_start_*().
- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8041) — Записать строку без завершающего NUL.
- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8054) — Записать строку или nil, если cstr равен NULL; завершающий NUL не записывается.
- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8080) — Записать объект расширенного типа.
- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8199)
- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8211) — Записать уже закодированный объект MessagePack.
- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8251)
- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8265) — Записать заголовок объекта MessagePack — тег MPack.
- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8305)
- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8409) — Записать строку с проверкой UTF-8 без завершающего NUL.
- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8422) — Записать строку с проверкой UTF-8 или nil, если cstr равен NULL; завершающий NUL не записывается.
- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8471)
- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8483) — Освободить объект записи MPack, сбросив данные и закрыв его поток, если он есть.
- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8613) — Задать пользовательский указатель для callback записи, например сброса буфера или завершения работы.
- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8678)
- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L590)
- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L631)
- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L645)
- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L802)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3303)
- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3408)
- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3433)
- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3446)
- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3459)
- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3524)
- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3672)
- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3749)
- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3646) — Начать построение массива.
- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3658) — Начать построение отображения.
- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3670)
- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3682)
- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3694) — Завершить построение массива.
- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3706) — Завершить построение словаря.
- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5005) — Завершить запись заданного составного типа.
- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6854)
- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6867)
- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6880)
- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6893)
- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7987)
- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8095) — Записать логическое значение false.
- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8120) — Записать 16-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8133) — Записать 32-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8146) — Записать 64-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8159) — Записать 8-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8185)
- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8278)
- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8292) — Записать временную метку с указанным числом секунд и нулевыми наносекундами.
- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8318) — Записать логическое значение true.
- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8395) — Записать строку с проверкой UTF-8.
- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8435)
- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8447)
- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8459)
- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8495) — Получить состояние ошибки средства записи MPack.
- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8507) — Установить состояние ошибки для средства записи и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8520) — Сбросить буферизованные данные в нижележащий поток.
- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8532) — Инициализировать средство записи MPack с указанным буфером.
- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8546) — Инициализировать средство записи MPack в состоянии ошибки.
- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8559)
- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8572) — Инициализировать средство записи MPack в файл.
- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8585) — Инициализировать средство записи MPack с расширяемым буфером.
- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8599) — Инициализировать средство записи MPack через FILE.
- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8626) — Задать обработчик ошибки записи.
- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8639) — Задать функцию записи данных при заполнении буфера.
- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8652) — Задать функцию завершения работы при уничтожении средства записи.
- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8665) — Задать версию спецификации MessagePack для создаваемых данных.
- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8691)
- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8704)
- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8717)
- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8731)
- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L522)
- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L536)
- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L551)
- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L564)
- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L604)
- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L762)
- [`document\binary\pb_write`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L867)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
