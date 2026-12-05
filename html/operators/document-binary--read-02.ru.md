# Декодирование и чтение — 2

Декодирование и чтение — библиотеки MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_nanopb.lm3) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-read"></a>
## Декодирование и чтение

Декодирование продвигается по входным байтам и проверяет ожидаемый тип. В MPack expect-варианты также проверяют границы или точное значение; QCBOR позволяет входить в контейнер и выбирать поле map по метке.

### Контейнеры и поля map

- `document\binary\mpack_expect_map` — Прочитать начало отображения и вернуть число элементов.
- `document\binary\mpack_expect_map_match` — Прочитать начало отображения точно заданного размера.
- `document\binary\mpack_expect_map_max` — Прочитать начало отображения не более чем из max_count элементов и вернуть их число.
- `document\binary\mpack_expect_map_max_or_nil` — Прочитать nil или начало отображения не более чем из max_count пар; вернуть признак отображения и число пар в count.
- `document\binary\mpack_expect_map_or_nil` — Прочитать nil или начало отображения; вернуть признак отображения и число пар ключ–значение в count.
- `document\binary\mpack_expect_map_range` — Прочитать начало отображения с числом элементов в заданном диапазоне и вернуть их число.
- `document\binary\pb_close_string_substream`

### Числа и логические значения

- `document\binary\mpack_expect_int` — Прочитать знаковое целое int.
- `document\binary\mpack_expect_int_match` — Прочитать знаковое целое и проверить точное совпадение с заданным значением.
- `document\binary\mpack_expect_int_max` — Прочитать int в диапазоне от 0 до max_value.
- `document\binary\mpack_expect_int_range` — Прочитать знаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_expect_key_uint` — Прочитать беззнаковый ключ словаря от `0` до `count-1`, отметить его в массиве `bool` и вернуть ключ.
- `document\binary\mpack_expect_raw_double` — Прочитать битовое представление double как uint64_t.
- `document\binary\mpack_expect_raw_float` — Прочитать битовое представление float как uint32_t.
- `document\binary\mpack_expect_u16` — Прочитать 16-битное беззнаковое целое.
- `document\binary\mpack_expect_u16_max` — Прочитать 16-битное беззнаковое целое не больше max_value.
- `document\binary\mpack_expect_u16_range` — Прочитать 16-битное беззнаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_expect_u32` — Прочитать 32-битное беззнаковое целое.
- `document\binary\mpack_expect_u32_max` — Прочитать 32-битное беззнаковое целое не больше max_value.
- `document\binary\mpack_expect_u32_range` — Прочитать 32-битное беззнаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_expect_u64` — Прочитать 64-битное беззнаковое целое.
- `document\binary\mpack_expect_u64_max` — Прочитать 64-битное беззнаковое целое не больше max_value.
- `document\binary\mpack_expect_u64_range` — Прочитать 64-битное беззнаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_expect_u8` — Прочитать 8-битное беззнаковое целое.
- `document\binary\mpack_expect_u8_max` — Прочитать 8-битное беззнаковое целое не больше max_value.
- `document\binary\mpack_expect_u8_range` — Прочитать 8-битное беззнаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_expect_uint` — Прочитать беззнаковое целое unsigned int.
- `document\binary\mpack_expect_uint_match` — Прочитать беззнаковое целое и проверить точное совпадение с заданным значением.
- `document\binary\mpack_expect_uint_max` — Прочитать беззнаковое целое не больше max_value.
- `document\binary\mpack_expect_uint_range` — Прочитать беззнаковое целое с проверкой заданного диапазона.
- `document\binary\mpack_load_double`
- `document\binary\mpack_load_float`
- `document\binary\mpack_load_u16`
- `document\binary\mpack_load_u32`
- `document\binary\mpack_load_u64`
- `document\binary\mpack_load_u8`
- `document\binary\mpack_print`
- `document\binary\mpack_print_data_to_buffer`
- `document\binary\mpack_print_data_to_callback`
- `document\binary\mpack_print_data_to_file`
- `document\binary\mpack_print_data_to_stdout`
- `document\binary\mpack_print_stdfile_to_callback`
- `document\binary\pb_decode_bool`
- `document\binary\pb_decode_double_as_float`
- `document\binary\pb_decode_svarint`
- `document\binary\pb_decode_varint`
- `document\binary\pb_decode_varint32`

### Строки, байты и специальные значения

- `document\binary\mpack_expect_key_cstr` — Прочитать строковый ключ словаря из заданного списка, отметить его в массиве `bool` и вернуть индекс.
- `document\binary\mpack_expect_nil` — Прочитать nil; для другого значения установить mpack_error_type.
- `document\binary\mpack_expect_str` — Прочитать начало строки и вернуть размер в байтах.
- `document\binary\mpack_expect_str_buf` — Прочитать строку не больше заданного размера в указанный буфер и вернуть размер в байтах.
- `document\binary\mpack_expect_str_length` — Прочитать начало строки и проверить точное совпадение длины с заданным числом байтов без учёта завершающего NUL.
- `document\binary\mpack_expect_str_match` — Прочитать строку и проверить точное совпадение с заданной строкой.
- `document\binary\mpack_expect_str_max` — Прочитать начало строки и проверить, что длина не превышает заданного числа байтов без учёта завершающего NUL.
- `document\binary\mpack_expect_tag` — Прочитать заголовок объекта MessagePack и проверить точное совпадение с указанным тегом.
- `document\binary\mpack_expect_utf8_cstr` — Прочитать строку в указанный буфер, проверить UTF-8 и отсутствие NUL внутри, затем добавить завершающий NUL.
- `document\binary\mpack_expect_utf8_cstr_alloc` — Выделить память и прочитать строку UTF-8 без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- `document\binary\mpack_peek_tag` — Прочитать заголовок следующего объекта MessagePack, не сдвигая позицию чтения.
- `document\binary\mpack_read_bytes` — Прочитать байты строки, двоичного блока или объекта расширенного типа в указанный буфер.
- `document\binary\mpack_read_bytes_alloc` — Выделить память для байтов строки, двоичного блока или объекта расширенного типа, прочитать их и вернуть указатель.
- `document\binary\mpack_read_bytes_alloc_impl`
- `document\binary\mpack_read_bytes_inplace` — Прочитать байты строки, двоичного блока или объекта расширенного типа непосредственно из буфера.
- `document\binary\mpack_read_cstr` — Прочитать строку без NUL внутри в указанный буфер и добавить завершающий NUL.
- `document\binary\mpack_read_native_straddle`
- `document\binary\mpack_read_tag` — Прочитать заголовок объекта MessagePack — тег MPack.
- `document\binary\mpack_read_utf8_cstr` — Прочитать строку UTF-8 без NUL внутри в указанный буфер и добавить завершающий NUL.
- `document\binary\mpack_reader_context`
- `document\binary\mpack_reader_destroy` — Освободить объект чтения MPack, проверив, что все составные элементы прочитаны полностью.
- `document\binary\mpack_reader_ensure_straddle`
- `document\binary\mpack_reader_set_context` — Задать пользовательский указатель для callback чтения, например заполнения буфера или завершения работы.
- `document\binary\mpack_reader_track_bytes`
- `document\binary\mpack_reader_track_str_bytes_all`
- `document\binary\mpack_should_read_bytes_inplace`
- `document\binary\mpack_skip_bytes` — Пропустить байты во входном потоке.
- `document\binary\pb_decode_tag`
- `document\binary\pb_istream_from_buffer`
- `document\binary\pb_make_string_substream`

### Состояние, буферы и завершение

- `document\binary\mpack_expect_timestamp`
- `document\binary\mpack_expect_timestamp_truncate` — Прочитать временную метку в секундах, отбросив наносекунды.
- `document\binary\mpack_expect_true` — Прочитать логическое значение; если оно не true, установить mpack_error_type.
- `document\binary\mpack_expect_utf8` — Прочитать строку в указанный буфер, проверить UTF-8 и вернуть размер в байтах.
- `document\binary\mpack_load_i16`
- `document\binary\mpack_load_i32`
- `document\binary\mpack_load_i64`
- `document\binary\mpack_load_i8`
- `document\binary\mpack_read_native`
- `document\binary\mpack_read_timestamp` — Прочитать временную метку из объекта ext заданного размера и завершить чтение этого объекта.
- `document\binary\mpack_read_utf8` — Прочитать байты строки в указанный буфер с проверкой UTF-8.
- `document\binary\mpack_read_utf8_inplace` — Прочитать байты строки непосредственно из буфера и проверить UTF-8.
- `document\binary\mpack_reader_ensure`
- `document\binary\mpack_reader_error` — Получить состояние ошибки средства чтения MPack.
- `document\binary\mpack_reader_flag_error` — Установить состояние ошибки для средства чтения и вызвать callback ошибки, если он задан.
- `document\binary\mpack_reader_flag_if_error` — Если ошибка отличается от mpack_ok, установить её для средства чтения; вернуть итоговое состояние ошибки.
- `document\binary\mpack_reader_init` — Инициализировать средство чтения MPack с указанным буфером.
- `document\binary\mpack_reader_init_data` — Инициализировать средство чтения MPack для заранее загруженного непрерывного блока данных.
- `document\binary\mpack_reader_init_error` — Инициализировать средство чтения MPack в состоянии ошибки.
- `document\binary\mpack_reader_init_file`
- `document\binary\mpack_reader_init_filename` — Инициализировать средство чтения MPack из файла.
- `document\binary\mpack_reader_init_stdfile` — Инициализировать средство чтения MPack через FILE.
- `document\binary\mpack_reader_remaining`
- `document\binary\mpack_reader_set_error_handler` — Задать обработчик ошибки чтения.
- `document\binary\mpack_reader_set_fill` — Задать функцию пополнения буфера после исчерпания данных.
- `document\binary\mpack_reader_set_skip` — Задать функцию пропуска байтов во входном потоке.
- `document\binary\mpack_reader_set_teardown` — Задать функцию завершения работы при уничтожении средства чтения.
- `document\binary\mpack_reader_track_element`
- `document\binary\mpack_reader_track_peek_element`
- `document\binary\pb_decode`
- `document\binary\pb_decode_ex`
- `document\binary\pb_decode_fixed32`
- `document\binary\pb_decode_fixed64`
- `document\binary\pb_read`
- `document\binary\pb_release`
- `document\binary\pb_skip_field`

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
