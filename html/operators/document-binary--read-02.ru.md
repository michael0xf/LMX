# Декодирование и чтение — 2

Декодирование и чтение — библиотеки MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_nanopb.lm3) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-read"></a>
## Декодирование и чтение

Декодирование продвигается по входным байтам и проверяет ожидаемый тип. В MPack expect-варианты также проверяют границы или точное значение; QCBOR позволяет входить в контейнер и выбирать поле map по метке.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `max_count`, `count`, `min_count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `substream` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4466) — Прочитать начало отображения и вернуть число элементов.
- [`document\binary\mpack_expect_map_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4478) — Прочитать начало отображения точно заданного размера.
- [`document\binary\mpack_expect_map_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4491) — Прочитать начало отображения не более чем из max_count элементов и вернуть их число.
- [`document\binary\mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4504) — Прочитать nil или начало отображения не более чем из max_count пар; вернуть признак отображения и число пар в count.
- [`document\binary\mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4518) — Прочитать nil или начало отображения; вернуть признак отображения и число пар ключ–значение в count.
- [`document\binary\mpack_expect_map_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4531) — Прочитать начало отображения с числом элементов в заданном диапазоне и вернуть их число.
- [`document\binary\pb_close_string_substream`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L360)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `max_value`, `min_value`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest`, `data`, `buffer`, `size`, `data_size`, `buffer_size` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\mpack_expect_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4385) — Прочитать знаковое целое int.
- [`document\binary\mpack_expect_int_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4397) — Прочитать знаковое целое и проверить точное совпадение с заданным значением.
- [`document\binary\mpack_expect_int_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4410) — Прочитать int в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_int_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4423) — Прочитать знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_key_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4452) — Прочитать беззнаковый ключ словаря от `0` до `count-1`, отметить его в массиве `bool` и вернуть ключ.
- [`document\binary\mpack_expect_raw_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4557) — Прочитать битовое представление double как uint64_t.
- [`document\binary\mpack_expect_raw_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4569) — Прочитать битовое представление float как uint32_t.
- [`document\binary\mpack_expect_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4696) — Прочитать 16-битное беззнаковое целое.
- [`document\binary\mpack_expect_u16_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4708) — Прочитать 16-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u16_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4721) — Прочитать 16-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4735) — Прочитать 32-битное беззнаковое целое.
- [`document\binary\mpack_expect_u32_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4747) — Прочитать 32-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u32_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4760) — Прочитать 32-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4774) — Прочитать 64-битное беззнаковое целое.
- [`document\binary\mpack_expect_u64_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4786) — Прочитать 64-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u64_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4799) — Прочитать 64-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4813) — Прочитать 8-битное беззнаковое целое.
- [`document\binary\mpack_expect_u8_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4825) — Прочитать 8-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u8_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4838) — Прочитать 8-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4852) — Прочитать беззнаковое целое unsigned int.
- [`document\binary\mpack_expect_uint_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4864) — Прочитать беззнаковое целое и проверить точное совпадение с заданным значением.
- [`document\binary\mpack_expect_uint_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4877) — Прочитать беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_uint_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4890) — Прочитать беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_load_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5018)
- [`document\binary\mpack_load_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5030)
- [`document\binary\mpack_load_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5090)
- [`document\binary\mpack_load_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5102)
- [`document\binary\mpack_load_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5114)
- [`document\binary\mpack_load_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5126)
- [`document\binary\mpack_print`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6111)
- [`document\binary\mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6151)
- [`document\binary\mpack_print_data_to_callback`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6166)
- [`document\binary\mpack_print_data_to_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6181)
- [`document\binary\mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6195)
- [`document\binary\mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6234)
- [`document\binary\pb_decode_bool`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L387)
- [`document\binary\pb_decode_double_as_float`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L400)
- [`document\binary\pb_decode_svarint`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L454)
- [`document\binary\pb_decode_varint`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L482)
- [`document\binary\pb_decode_varint32`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L495)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `buf`, `maxsize`, `byte_count`, `buffer_size`, `size`, `bufsize`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |
| `substream`, `wire_type`, `eof` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_key_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4437) — Прочитать строковый ключ словаря из заданного списка, отметить его в массиве `bool` и вернуть индекс.
- [`document\binary\mpack_expect_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4545) — Прочитать nil; для другого значения установить mpack_error_type.
- [`document\binary\mpack_expect_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4581) — Прочитать начало строки и вернуть размер в байтах.
- [`document\binary\mpack_expect_str_buf`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4593) — Прочитать строку не больше заданного размера в указанный буфер и вернуть размер в байтах.
- [`document\binary\mpack_expect_str_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4607) — Прочитать начало строки и проверить точное совпадение длины с заданным числом байтов без учёта завершающего NUL.
- [`document\binary\mpack_expect_str_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4620) — Прочитать строку и проверить точное совпадение с заданной строкой.
- [`document\binary\mpack_expect_str_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4634) — Прочитать начало строки и проверить, что длина не превышает заданного числа байтов без учёта завершающего NUL.
- [`document\binary\mpack_expect_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4647) — Прочитать заголовок объекта MessagePack и проверить точное совпадение с указанным тегом.
- [`document\binary\mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4918) — Прочитать строку в указанный буфер, проверить UTF-8 и отсутствие NUL внутри, затем добавить завершающий NUL.
- [`document\binary\mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4932) — Выделить память и прочитать строку UTF-8 без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- [`document\binary\mpack_peek_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6099) — Прочитать заголовок следующего объекта MessagePack, не сдвигая позицию чтения.
- [`document\binary\mpack_read_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6248) — Прочитать байты строки, двоичного блока или объекта расширенного типа в указанный буфер.
- [`document\binary\mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6262) — Выделить память для байтов строки, двоичного блока или объекта расширенного типа, прочитать их и вернуть указатель.
- [`document\binary\mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6275)
- [`document\binary\mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6289) — Прочитать байты строки, двоичного блока или объекта расширенного типа непосредственно из буфера.
- [`document\binary\mpack_read_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6302) — Прочитать строку без NUL внутри в указанный буфер и добавить завершающий NUL.
- [`document\binary\mpack_read_native_straddle`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6331)
- [`document\binary\mpack_read_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6345) — Прочитать заголовок объекта MessagePack — тег MPack.
- [`document\binary\mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6384) — Прочитать строку UTF-8 без NUL внутри в указанный буфер и добавить завершающий NUL.
- [`document\binary\mpack_reader_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6412)
- [`document\binary\mpack_reader_destroy`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6424) — Освободить объект чтения MPack, проверив, что все составные элементы прочитаны полностью.
- [`document\binary\mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6449)
- [`document\binary\mpack_reader_set_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6595) — Задать пользовательский указатель для callback чтения, например заполнения буфера или завершения работы.
- [`document\binary\mpack_reader_track_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6660)
- [`document\binary\mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6697)
- [`document\binary\mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6736)
- [`document\binary\mpack_skip_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6749) — Пропустить байты во входном потоке.
- [`document\binary\pb_decode_tag`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L467)
- [`document\binary\pb_istream_from_buffer`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L776)
- [`document\binary\pb_make_string_substream`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L789)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `buf`, `dest`, `data`, `size`, `buffer`, `bufsize`, `byte_count` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |
| `fields`, `dest_struct`, `error`, `wire_type`, `fill`, `skip`, `teardown`, `error_fn` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_timestamp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4660)
- [`document\binary\mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4672) — Прочитать временную метку в секундах, отбросив наносекунды.
- [`document\binary\mpack_expect_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4684) — Прочитать логическое значение; если оно не true, установить mpack_error_type.
- [`document\binary\mpack_expect_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4904) — Прочитать строку в указанный буфер, проверить UTF-8 и вернуть размер в байтах.
- [`document\binary\mpack_load_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5042)
- [`document\binary\mpack_load_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5054)
- [`document\binary\mpack_load_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5066)
- [`document\binary\mpack_load_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5078)
- [`document\binary\mpack_read_native`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6317)
- [`document\binary\mpack_read_timestamp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6357) — Прочитать временную метку из объекта ext заданного размера и завершить чтение этого объекта.
- [`document\binary\mpack_read_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6370) — Прочитать байты строки в указанный буфер с проверкой UTF-8.
- [`document\binary\mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6399) — Прочитать байты строки непосредственно из буфера и проверить UTF-8.
- [`document\binary\mpack_reader_ensure`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6436)
- [`document\binary\mpack_reader_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6462) — Получить состояние ошибки средства чтения MPack.
- [`document\binary\mpack_reader_flag_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6474) — Установить состояние ошибки для средства чтения и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6487) — Если ошибка отличается от mpack_ok, установить её для средства чтения; вернуть итоговое состояние ошибки.
- [`document\binary\mpack_reader_init`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6500) — Инициализировать средство чтения MPack с указанным буфером.
- [`document\binary\mpack_reader_init_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6515) — Инициализировать средство чтения MPack для заранее загруженного непрерывного блока данных.
- [`document\binary\mpack_reader_init_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6529) — Инициализировать средство чтения MPack в состоянии ошибки.
- [`document\binary\mpack_reader_init_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6542)
- [`document\binary\mpack_reader_init_filename`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6555) — Инициализировать средство чтения MPack из файла.
- [`document\binary\mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6568) — Инициализировать средство чтения MPack через FILE.
- [`document\binary\mpack_reader_remaining`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6582)
- [`document\binary\mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6608) — Задать обработчик ошибки чтения.
- [`document\binary\mpack_reader_set_fill`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6621) — Задать функцию пополнения буфера после исчерпания данных.
- [`document\binary\mpack_reader_set_skip`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6634) — Задать функцию пропуска байтов во входном потоке.
- [`document\binary\mpack_reader_set_teardown`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6647) — Задать функцию завершения работы при уничтожении средства чтения.
- [`document\binary\mpack_reader_track_element`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6673)
- [`document\binary\mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6685)
- [`document\binary\pb_decode`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L373)
- [`document\binary\pb_decode_ex`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L413)
- [`document\binary\pb_decode_fixed32`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L428)
- [`document\binary\pb_decode_fixed64`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L441)
- [`document\binary\pb_read`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L815)
- [`document\binary\pb_release`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L829)
- [`document\binary\pb_skip_field`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L842)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
