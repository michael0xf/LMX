# Кодирование и запись — 2

Кодирование и запись — библиотеки CMP, MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L479) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L3146) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L9791) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-write"></a>
## Кодирование и запись

Кодер последовательно записывает значения и границы контейнеров. После массива или map закрывают его вложенность, затем завершают кодирование и получают фактический диапазон выходных байтов.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `size`, `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L940)
- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L892)
- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L945)
- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L6188) — Завершить запись массива.
- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L6203) — Завершить запись словаря.
- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L5079)
- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L5089)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `writer`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `b`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L515)
- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L551)
- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L527)
- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L539)
- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L562)
- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L579)
- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L871)
- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L909)
- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L972)
- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L1011)
- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L995)
- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L983)
- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L4377)
- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L5700)
- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L3589)
- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L3625)
- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L4952)
- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L4999)
- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L5176)
- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L5250)
- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L3547)
- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L3600)
- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L3636)
- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L3804) — Записать целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5209) — Записать double по битовому представлению uint64_t.
- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5105) — Записать float по битовому представлению uint32_t.
- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L4974) — Записать 16-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L5116) — Записать 32-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L5220) — Записать 64-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L5272) — Записать 8-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L5225) — Записать беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L9798)
- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L9810)
- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L9939)

<a id="example-capi_c147d1fb808842eb"></a>
#### Пример: `document\binary\pb_encode_varint`

Кодирование беззнакового числа 150 в двухбайтовый varint Protocol Buffers.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\nanopb\prepared\pb_encode_varint(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `stream` | Доступный для записи `pb_ostream_t`, созданный через `pb_ostream_from_buffer` поверх живого двухбайтового выходного буфера. Перед каждой проверкой поток сбрасывается. |
| `value` | `150` — Беззнаковое целое для кодирования. |

Условия примера:

- Поток и буфер должны жить до завершения вызова. После успешного кодирования проверьте `bytes_written = 2` и выходные байты `[150, 1]`.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/archives_nanopb.help.lmx#L56) · [Тест на LMX](../../docs/core_catalog/bindings/archives_nanopb.help.lmx#L82)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `exttype`, `tag`, `wiretype`, `field_number`, `field` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `buffer` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L595)
- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L600)
- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L638)
- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L605)
- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L643)
- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L610)
- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L648)
- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L615)
- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L854)
- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L1042)
- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L1093)
- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L814)
- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L791)
- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L897)
- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L819)
- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L950)
- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L859)
- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L1047)
- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L955)
- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L960)
- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L824)
- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L6193) — Завершить запись двоичного блока.
- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L6198) — Завершить запись двоичного блока расширенного типа.
- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L6208) — Завершить запись строки.
- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L5084) — Начать двоичный блок. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_bin().
- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L3909) — Начать объект расширенного типа. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_ext().
- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L5094) — Начать строку. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_str().
- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L4690) — Записать двоичный блок.
- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L4566) — Записать часть байтов строки, двоичного блока или объекта расширенного типа, начатого через mpack_write_tag() или mpack_start_*().
- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L6280) — Записать строку без завершающего NUL.
- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L6285) — Записать строку или nil, если cstr равен NULL; завершающий NUL не записывается.
- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L3896) — Записать объект расширенного типа.
- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L6218)
- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L4554) — Записать уже закодированный объект MessagePack.
- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L4702)
- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L4227) — Записать заголовок объекта MessagePack — тег MPack.
- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L4238)
- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L6290) — Записать строку с проверкой UTF-8 без завершающего NUL.
- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L6295) — Записать строку с проверкой UTF-8 или nil, если cstr равен NULL; завершающий NUL не записывается.
- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L6243)
- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L6248) — Освободить объект записи MPack, сбросив данные и закрыв его поток, если он есть.
- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L6269) — Задать пользовательский указатель для callback записи, например сброса буфера или завершения работы.
- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4834)
- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L9892)
- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L9835)
- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L10085)
- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L9904)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L1037)
- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L574)
- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L1282)
- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L1287)
- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L1006)
- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L584)
- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L1098)
- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L1016)
- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L6158) — Начать построение массива.
- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L6163) — Начать построение отображения.
- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L6168)
- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L6173)
- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L6178) — Завершить построение массива.
- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L6183) — Завершить построение словаря.
- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L4249) — Завершить запись заданного составного типа.
- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L3661)
- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L3708)
- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L3755)
- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L3842)
- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/document.lm2#L3864)
- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L6213) — Записать логическое значение false.
- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L3683) — Записать 16-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L3730) — Записать 32-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L3799) — Записать 64-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L3869) — Записать 8-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L4338)
- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L3830)
- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L3788) — Записать временную метку с указанным числом секунд и нулевыми наносекундами.
- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L6223) — Записать логическое значение true.
- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L4707) — Записать строку с проверкой UTF-8.
- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L6228)
- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L6233)
- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L6238)
- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L6253) — Получить состояние ошибки средства записи MPack.
- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L4211) — Установить состояние ошибки для средства записи и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L6258) — Сбросить буферизованные данные в нижележащий поток.
- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L4542) — Инициализировать средство записи MPack с указанным буфером.
- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L4216) — Инициализировать средство записи MPack в состоянии ошибки.
- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L6318)
- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L6323) — Инициализировать средство записи MPack в файл.
- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L6307) — Инициализировать средство записи MPack с расширяемым буфером.
- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L4325) — Инициализировать средство записи MPack через FILE.
- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L4025) — Задать обработчик ошибки записи.
- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L4036) — Задать функцию записи данных при заполнении буфера.
- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L4047) — Задать функцию завершения работы при уничтожении средства записи.
- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L4275) — Задать версию спецификации MessagePack для создаваемых данных.
- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4254)
- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4259)
- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L4300)
- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4264)
- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/document.lm2#L10109)
- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L9862)
- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L10141)
- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L10146)
- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L10114)
- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L10033)
- [`document\binary\pb_write`](../../docs/core_catalog/bindings/document.lm2#L9880)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
