# Декодирование и чтение — 2

Декодирование и чтение — библиотеки MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_nanopb.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_nanopb.lmx) |

<a id="purpose-read"></a>
## Декодирование и чтение

- [`document\binary\mpack_expect_int`](../../docs/core_catalog/catalog/archives_mpack.lmx#L161) — Прочитать знаковое целое int.
- [`document\binary\mpack_expect_int_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L162) — Прочитать знаковое целое и проверить точное совпадение с заданным значением.
- [`document\binary\mpack_expect_int_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L163) — Прочитать int в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_int_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L164) — Прочитать знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_key_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L165) — Прочитать строковый ключ словаря из заданного списка, отметить его в массиве `bool` и вернуть индекс.
- [`document\binary\mpack_expect_key_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L166) — Прочитать беззнаковый ключ словаря от `0` до `count-1`, отметить его в массиве `bool` и вернуть ключ.
- [`document\binary\mpack_expect_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L167) — Прочитать начало отображения и вернуть число элементов.
- [`document\binary\mpack_expect_map_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L168) — Прочитать начало отображения точно заданного размера.
- [`document\binary\mpack_expect_map_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L169) — Прочитать начало отображения не более чем из max_count элементов и вернуть их число.
- [`document\binary\mpack_expect_map_max_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L170) — Прочитать nil или начало отображения не более чем из max_count пар; вернуть признак отображения и число пар в count.
- [`document\binary\mpack_expect_map_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L171) — Прочитать nil или начало отображения; вернуть признак отображения и число пар ключ–значение в count.
- [`document\binary\mpack_expect_map_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L172) — Прочитать начало отображения с числом элементов в заданном диапазоне и вернуть их число.
- [`document\binary\mpack_expect_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L173) — Прочитать nil; для другого значения установить mpack_error_type.
- [`document\binary\mpack_expect_raw_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L174) — Прочитать битовое представление double как uint64_t.
- [`document\binary\mpack_expect_raw_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L175) — Прочитать битовое представление float как uint32_t.
- [`document\binary\mpack_expect_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L176) — Прочитать начало строки и вернуть размер в байтах.
- [`document\binary\mpack_expect_str_buf`](../../docs/core_catalog/catalog/archives_mpack.lmx#L177) — Прочитать строку не больше заданного размера в указанный буфер и вернуть размер в байтах.
- [`document\binary\mpack_expect_str_length`](../../docs/core_catalog/catalog/archives_mpack.lmx#L178) — Прочитать начало строки и проверить точное совпадение длины с заданным числом байтов без учёта завершающего NUL.
- [`document\binary\mpack_expect_str_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L179) — Прочитать строку и проверить точное совпадение с заданной строкой.
- [`document\binary\mpack_expect_str_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L180) — Прочитать начало строки и проверить, что длина не превышает заданного числа байтов без учёта завершающего NUL.
- [`document\binary\mpack_expect_tag`](../../docs/core_catalog/catalog/archives_mpack.lmx#L181) — Прочитать заголовок объекта MessagePack и проверить точное совпадение с указанным тегом.
- [`document\binary\mpack_expect_timestamp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L182)
- [`document\binary\mpack_expect_timestamp_truncate`](../../docs/core_catalog/catalog/archives_mpack.lmx#L183) — Прочитать временную метку в секундах, отбросив наносекунды.
- [`document\binary\mpack_expect_true`](../../docs/core_catalog/catalog/archives_mpack.lmx#L184) — Прочитать логическое значение; если оно не true, установить mpack_error_type.
- [`document\binary\mpack_expect_u16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L185) — Прочитать 16-битное беззнаковое целое.
- [`document\binary\mpack_expect_u16_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L186) — Прочитать 16-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u16_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L187) — Прочитать 16-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L188) — Прочитать 32-битное беззнаковое целое.
- [`document\binary\mpack_expect_u32_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L189) — Прочитать 32-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u32_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L190) — Прочитать 32-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L191) — Прочитать 64-битное беззнаковое целое.
- [`document\binary\mpack_expect_u64_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L192) — Прочитать 64-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u64_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L193) — Прочитать 64-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L194) — Прочитать 8-битное беззнаковое целое.
- [`document\binary\mpack_expect_u8_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L195) — Прочитать 8-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u8_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L196) — Прочитать 8-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L197) — Прочитать беззнаковое целое unsigned int.
- [`document\binary\mpack_expect_uint_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L198) — Прочитать беззнаковое целое и проверить точное совпадение с заданным значением.
- [`document\binary\mpack_expect_uint_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L199) — Прочитать беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_uint_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L200) — Прочитать беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_utf8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L201) — Прочитать строку в указанный буфер, проверить UTF-8 и вернуть размер в байтах.
- [`document\binary\mpack_expect_utf8_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L202) — Прочитать строку в указанный буфер, проверить UTF-8 и отсутствие NUL внутри, затем добавить завершающий NUL.
- [`document\binary\mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L203) — Выделить память и прочитать строку UTF-8 без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- [`document\binary\mpack_load_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L210)
- [`document\binary\mpack_load_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L211)
- [`document\binary\mpack_load_i16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L212)
- [`document\binary\mpack_load_i32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L213)
- [`document\binary\mpack_load_i64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L214)
- [`document\binary\mpack_load_i8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L215)
- [`document\binary\mpack_load_u16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L216)
- [`document\binary\mpack_load_u32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L217)
- [`document\binary\mpack_load_u64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L218)
- [`document\binary\mpack_load_u8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L219)
- [`document\binary\mpack_peek_tag`](../../docs/core_catalog/catalog/archives_mpack.lmx#L297) — Прочитать заголовок следующего объекта MessagePack, не сдвигая позицию чтения.
- [`document\binary\mpack_print`](../../docs/core_catalog/catalog/archives_mpack.lmx#L298)
- [`document\binary\mpack_print_data_to_buffer`](../../docs/core_catalog/catalog/archives_mpack.lmx#L302)
- [`document\binary\mpack_print_data_to_callback`](../../docs/core_catalog/catalog/archives_mpack.lmx#L303)
- [`document\binary\mpack_print_data_to_file`](../../docs/core_catalog/catalog/archives_mpack.lmx#L304)
- [`document\binary\mpack_print_data_to_stdout`](../../docs/core_catalog/catalog/archives_mpack.lmx#L305)
- [`document\binary\mpack_print_stdfile_to_callback`](../../docs/core_catalog/catalog/archives_mpack.lmx#L308)
- [`document\binary\mpack_read_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L309) — Прочитать байты строки, двоичного блока или объекта расширенного типа в указанный буфер.
- [`document\binary\mpack_read_bytes_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L310) — Выделить память для байтов строки, двоичного блока или объекта расширенного типа, прочитать их и вернуть указатель.
- [`document\binary\mpack_read_bytes_alloc_impl`](../../docs/core_catalog/catalog/archives_mpack.lmx#L311)
- [`document\binary\mpack_read_bytes_inplace`](../../docs/core_catalog/catalog/archives_mpack.lmx#L312) — Прочитать байты строки, двоичного блока или объекта расширенного типа непосредственно из буфера.
- [`document\binary\mpack_read_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L313) — Прочитать строку без NUL внутри в указанный буфер и добавить завершающий NUL.
- [`document\binary\mpack_read_native`](../../docs/core_catalog/catalog/archives_mpack.lmx#L314)
- [`document\binary\mpack_read_native_straddle`](../../docs/core_catalog/catalog/archives_mpack.lmx#L315)
- [`document\binary\mpack_read_tag`](../../docs/core_catalog/catalog/archives_mpack.lmx#L316) — Прочитать заголовок объекта MessagePack — тег MPack.
- [`document\binary\mpack_read_timestamp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L317) — Прочитать временную метку из объекта ext заданного размера и завершить чтение этого объекта.
- [`document\binary\mpack_read_utf8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L318) — Прочитать байты строки в указанный буфер с проверкой UTF-8.
- [`document\binary\mpack_read_utf8_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L319) — Прочитать строку UTF-8 без NUL внутри в указанный буфер и добавить завершающий NUL.
- [`document\binary\mpack_read_utf8_inplace`](../../docs/core_catalog/catalog/archives_mpack.lmx#L320) — Прочитать байты строки непосредственно из буфера и проверить UTF-8.
- [`document\binary\mpack_reader_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L321)
- [`document\binary\mpack_reader_destroy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L322) — Освободить объект чтения MPack, проверив, что все составные элементы прочитаны полностью.
- [`document\binary\mpack_reader_ensure`](../../docs/core_catalog/catalog/archives_mpack.lmx#L323)
- [`document\binary\mpack_reader_ensure_straddle`](../../docs/core_catalog/catalog/archives_mpack.lmx#L324)
- [`document\binary\mpack_reader_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L325) — Получить состояние ошибки средства чтения MPack.
- [`document\binary\mpack_reader_flag_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L328) — Установить состояние ошибки для средства чтения и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_reader_flag_if_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L329) — Если ошибка отличается от mpack_ok, установить её для средства чтения; вернуть итоговое состояние ошибки.
- [`document\binary\mpack_reader_init`](../../docs/core_catalog/catalog/archives_mpack.lmx#L330) — Инициализировать средство чтения MPack с указанным буфером.
- [`document\binary\mpack_reader_init_data`](../../docs/core_catalog/catalog/archives_mpack.lmx#L331) — Инициализировать средство чтения MPack для заранее загруженного непрерывного блока данных.
- [`document\binary\mpack_reader_init_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L332) — Инициализировать средство чтения MPack в состоянии ошибки.
- [`document\binary\mpack_reader_init_file`](../../docs/core_catalog/catalog/archives_mpack.lmx#L333)
- [`document\binary\mpack_reader_init_filename`](../../docs/core_catalog/catalog/archives_mpack.lmx#L334) — Инициализировать средство чтения MPack из файла.
- [`document\binary\mpack_reader_init_stdfile`](../../docs/core_catalog/catalog/archives_mpack.lmx#L338) — Инициализировать средство чтения MPack через FILE.
- [`document\binary\mpack_reader_remaining`](../../docs/core_catalog/catalog/archives_mpack.lmx#L339)
- [`document\binary\mpack_reader_set_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L340) — Задать пользовательский указатель для callback чтения, например заполнения буфера или завершения работы.
- [`document\binary\mpack_reader_set_error_handler`](../../docs/core_catalog/catalog/archives_mpack.lmx#L341) — Задать обработчик ошибки чтения.
- [`document\binary\mpack_reader_set_fill`](../../docs/core_catalog/catalog/archives_mpack.lmx#L342) — Задать функцию пополнения буфера после исчерпания данных.
- [`document\binary\mpack_reader_set_skip`](../../docs/core_catalog/catalog/archives_mpack.lmx#L343) — Задать функцию пропуска байтов во входном потоке.
- [`document\binary\mpack_reader_set_teardown`](../../docs/core_catalog/catalog/archives_mpack.lmx#L344) — Задать функцию завершения работы при уничтожении средства чтения.
- [`document\binary\mpack_reader_track_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L347)
- [`document\binary\mpack_reader_track_element`](../../docs/core_catalog/catalog/archives_mpack.lmx#L348)
- [`document\binary\mpack_reader_track_peek_element`](../../docs/core_catalog/catalog/archives_mpack.lmx#L349)
- [`document\binary\mpack_reader_track_str_bytes_all`](../../docs/core_catalog/catalog/archives_mpack.lmx#L350)
- [`document\binary\mpack_should_read_bytes_inplace`](../../docs/core_catalog/catalog/archives_mpack.lmx#L353)
- [`document\binary\mpack_skip_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L354) — Пропустить байты во входном потоке.
- [`document\binary\pb_close_string_substream`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L220)
- [`document\binary\pb_decode`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L221)
- [`document\binary\pb_decode_bool`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L222)
- [`document\binary\pb_decode_double_as_float`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L225)
- [`document\binary\pb_decode_ex`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L226)
- [`document\binary\pb_decode_fixed32`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L227)
- [`document\binary\pb_decode_fixed64`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L228)
- [`document\binary\pb_decode_svarint`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L231)
- [`document\binary\pb_decode_tag`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L232)
- [`document\binary\pb_decode_varint`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L234)
- [`document\binary\pb_decode_varint32`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L235)
- [`document\binary\pb_istream_from_buffer`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L260)
- [`document\binary\pb_make_string_substream`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L261)
- [`document\binary\pb_read`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L264)
- [`document\binary\pb_release`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L266)
- [`document\binary\pb_skip_field`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L267)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
