# Кодирование и запись — 2

Кодирование и запись — библиотеки CMP, MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L542) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L3549) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L10994) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-write"></a>
## Кодирование и запись

Кодер последовательно записывает значения и границы контейнеров. После массива или map закрывают его вложенность, затем завершают кодирование и получают фактический диапазон выходных байтов.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `size`, `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L23135)
- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L23136)
- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L23137)
- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L23281) — Завершить запись массива.
- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L23284) — Завершить запись словаря.
- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L23423)
- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L23426)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `writer`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `b`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `count` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L23133)
- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L23134)
- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L23143)
- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L23144)
- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L23145)
- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L23146)
- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L23159)
- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L23160)
- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L23161)
- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L23162)
- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L23163)
- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L23165)
- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L23375)
- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L23376)
- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L23428)
- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L23429)
- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L23434)
- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L23435)
- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L23436)
- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L23437)
- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L23522)
- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L23526)
- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L23529)
- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L23534) — Записать целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L23538) — Записать double по битовому представлению uint64_t.
- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L23539) — Записать float по битовому представлению uint32_t.
- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L23546) — Записать 16-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L23547) — Записать 32-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L23548) — Записать 64-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L23549) — Записать 8-битное беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L23550) — Записать беззнаковое целое в наиболее компактном доступном представлении.
- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L23594)
- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L23597)
- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L23600)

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

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L23122)
- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L23123)
- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L23124)
- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L23125)
- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L23126)
- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L23127)
- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L23128)
- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L23129)
- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L23131)
- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L23132)
- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L23139)
- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L23148)
- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L23149)
- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L23150)
- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L23151)
- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L23152)
- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L23153)
- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L23154)
- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L23155)
- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L23156)
- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L23157)
- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L23282) — Завершить запись двоичного блока.
- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L23283) — Завершить запись двоичного блока расширенного типа.
- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L23285) — Завершить запись строки.
- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L23424) — Начать двоичный блок. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_bin().
- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L23425) — Начать объект расширенного типа. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_ext().
- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L23427) — Начать строку. Записать count байтов через mpack_write_bytes(), затем вызвать mpack_finish_str().
- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L23521) — Записать двоичный блок.
- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L23523) — Записать часть байтов строки, двоичного блока или объекта расширенного типа, начатого через mpack_write_tag() или mpack_start_*().
- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L23524) — Записать строку без завершающего NUL.
- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L23525) — Записать строку или nil, если cstr равен NULL; завершающий NUL не записывается.
- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L23527) — Записать объект расширенного типа.
- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L23536)
- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L23537) — Записать уже закодированный объект MessagePack.
- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L23540)
- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L23541) — Записать заголовок объекта MessagePack — тег MPack.
- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L23544)
- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L23552) — Записать строку с проверкой UTF-8 без завершающего NUL.
- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L23553) — Записать строку с проверкой UTF-8 или nil, если cstr равен NULL; завершающий NUL не записывается.
- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L23557)
- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L23558) — Освободить объект записи MPack, сбросив данные и закрыв его поток, если он есть.
- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L23568) — Задать пользовательский указатель для callback записи, например сброса буфера или завершения работы.
- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L23573)
- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L23595)
- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L23598)
- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L23599)
- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L23611)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `ctx`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `val`, `data` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `count`, `length` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L23130)
- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L23138)
- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L23140)
- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L23141)
- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L23142)
- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L23147)
- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L23158)
- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L23164)
- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L23181) — Начать построение массива.
- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L23182) — Начать построение отображения.
- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L23183)
- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L23184)
- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L23185) — Завершить построение массива.
- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L23186) — Завершить построение словаря.
- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L23286) — Завершить запись заданного составного типа.
- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L23430)
- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L23431)
- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L23432)
- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L23433)
- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/document.lm2#L23520)
- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L23528) — Записать логическое значение false.
- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L23530) — Записать 16-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L23531) — Записать 32-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L23532) — Записать 64-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L23533) — Записать 8-битное целое в наиболее компактном доступном представлении.
- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L23535)
- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L23542)
- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L23543) — Записать временную метку с указанным числом секунд и нулевыми наносекундами.
- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L23545) — Записать логическое значение true.
- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L23551) — Записать строку с проверкой UTF-8.
- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L23554)
- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L23555)
- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L23556)
- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L23559) — Получить состояние ошибки средства записи MPack.
- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L23560) — Установить состояние ошибки для средства записи и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L23561) — Сбросить буферизованные данные в нижележащий поток.
- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L23562) — Инициализировать средство записи MPack с указанным буфером.
- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L23563) — Инициализировать средство записи MPack в состоянии ошибки.
- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L23564)
- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L23565) — Инициализировать средство записи MPack в файл.
- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L23566) — Инициализировать средство записи MPack с расширяемым буфером.
- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L23567) — Инициализировать средство записи MPack через FILE.
- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L23569) — Задать обработчик ошибки записи.
- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L23570) — Задать функцию записи данных при заполнении буфера.
- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L23571) — Задать функцию завершения работы при уничтожении средства записи.
- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L23572) — Задать версию спецификации MessagePack для создаваемых данных.
- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L23574)
- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L23575)
- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L23576)
- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L23577)
- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/document.lm2#L23590)
- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L23591)
- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L23592)
- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L23593)
- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L23596)
- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L23608)
- [`document\binary\pb_write`](../../docs/core_catalog/bindings/document.lm2#L23616)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
