# Декодирование и чтение — 2

Декодирование и чтение — библиотеки MPack и Nanopb.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L3146) | Чтение и запись MessagePack, теги и деревья. |
| Nanopb | [Справка](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L9791) | Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. |

<a id="purpose-read"></a>
## Декодирование и чтение

Декодирование продвигается по входным байтам и проверяет ожидаемый тип. В MPack expect-варианты также проверяют границы или точное значение; QCBOR позволяет входить в контейнер и выбирать поле map по метке.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `max_count`, `count`, `min_count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `substream` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_map`](../../docs/core_catalog/bindings/document.lm2#L5805) — Прочитать начало отображения и вернуть число элементов.
- [`document\binary\mpack_expect_map_match`](../../docs/core_catalog/bindings/document.lm2#L5020) — Прочитать начало отображения точно заданного размера.
- [`document\binary\mpack_expect_map_max`](../../docs/core_catalog/bindings/document.lm2#L5041) — Прочитать начало отображения не более чем из max_count элементов и вернуть их число.
- [`document\binary\mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5134) — Прочитать nil или начало отображения не более чем из max_count пар; вернуть признак отображения и число пар в count.
- [`document\binary\mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/document.lm2#L5927) — Прочитать nil или начало отображения; вернуть признак отображения и число пар ключ–значение в count.
- [`document\binary\mpack_expect_map_range`](../../docs/core_catalog/bindings/document.lm2#L5152) — Прочитать начало отображения с числом элементов в заданном диапазоне и вернуть их число.
- [`document\binary\pb_close_string_substream`](../../docs/core_catalog/bindings/document.lm2#L10125)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `max_value`, `min_value`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest`, `data`, `buffer`, `size`, `data_size`, `buffer_size` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\mpack_expect_int`](../../docs/core_catalog/bindings/document.lm2#L5800) — Прочитать знаковое целое int.
- [`document\binary\mpack_expect_int_match`](../../docs/core_catalog/bindings/document.lm2#L3777) — Прочитать знаковое целое и проверить точное совпадение с заданным значением.
- [`document\binary\mpack_expect_int_max`](../../docs/core_catalog/bindings/document.lm2#L3921) — Прочитать int в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_int_range`](../../docs/core_catalog/bindings/document.lm2#L3934) — Прочитать знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_key_uint`](../../docs/core_catalog/bindings/document.lm2#L4102) — Прочитать беззнаковый ключ словаря от `0` до `count-1`, отметить его в массиве `bool` и вернуть ключ.
- [`document\binary\mpack_expect_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5815) — Прочитать битовое представление double как uint64_t.
- [`document\binary\mpack_expect_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5820) — Прочитать битовое представление float как uint32_t.
- [`document\binary\mpack_expect_u16`](../../docs/core_catalog/bindings/document.lm2#L5845) — Прочитать 16-битное беззнаковое целое.
- [`document\binary\mpack_expect_u16_max`](../../docs/core_catalog/bindings/document.lm2#L4963) — Прочитать 16-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u16_range`](../../docs/core_catalog/bindings/document.lm2#L4987) — Прочитать 16-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u32`](../../docs/core_catalog/bindings/document.lm2#L5850) — Прочитать 32-битное беззнаковое целое.
- [`document\binary\mpack_expect_u32_max`](../../docs/core_catalog/bindings/document.lm2#L5052) — Прочитать 32-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u32_range`](../../docs/core_catalog/bindings/document.lm2#L5164) — Прочитать 32-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u64`](../../docs/core_catalog/bindings/document.lm2#L5855) — Прочитать 64-битное беззнаковое целое.
- [`document\binary\mpack_expect_u64_max`](../../docs/core_catalog/bindings/document.lm2#L5187) — Прочитать 64-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u64_range`](../../docs/core_catalog/bindings/document.lm2#L5238) — Прочитать 64-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_u8`](../../docs/core_catalog/bindings/document.lm2#L5860) — Прочитать 8-битное беззнаковое целое.
- [`document\binary\mpack_expect_u8_max`](../../docs/core_catalog/bindings/document.lm2#L5261) — Прочитать 8-битное беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_u8_range`](../../docs/core_catalog/bindings/document.lm2#L5285) — Прочитать 8-битное беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_uint`](../../docs/core_catalog/bindings/document.lm2#L5865) — Прочитать беззнаковое целое unsigned int.
- [`document\binary\mpack_expect_uint_match`](../../docs/core_catalog/bindings/document.lm2#L5198) — Прочитать беззнаковое целое и проверить точное совпадение с заданным значением.
- [`document\binary\mpack_expect_uint_max`](../../docs/core_catalog/bindings/document.lm2#L5297) — Прочитать беззнаковое целое не больше max_value.
- [`document\binary\mpack_expect_uint_range`](../../docs/core_catalog/bindings/document.lm2#L5310) — Прочитать беззнаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_load_double`](../../docs/core_catalog/bindings/document.lm2#L5634)
- [`document\binary\mpack_load_float`](../../docs/core_catalog/bindings/document.lm2#L5639)
- [`document\binary\mpack_load_u16`](../../docs/core_catalog/bindings/document.lm2#L5664)
- [`document\binary\mpack_load_u32`](../../docs/core_catalog/bindings/document.lm2#L5669)
- [`document\binary\mpack_load_u64`](../../docs/core_catalog/bindings/document.lm2#L5674)
- [`document\binary\mpack_load_u8`](../../docs/core_catalog/bindings/document.lm2#L5679)
- [`document\binary\mpack_print`](../../docs/core_catalog/bindings/document.lm2#L4719)
- [`document\binary\mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L4900)
- [`document\binary\mpack_print_data_to_callback`](../../docs/core_catalog/bindings/document.lm2#L4861)
- [`document\binary\mpack_print_data_to_file`](../../docs/core_catalog/bindings/document.lm2#L4874)
- [`document\binary\mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L4724)
- [`document\binary\mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/document.lm2#L4075)
- [`document\binary\pb_decode_bool`](../../docs/core_catalog/bindings/document.lm2#L10044)
- [`document\binary\pb_decode_double_as_float`](../../docs/core_catalog/bindings/document.lm2#L10049)
- [`document\binary\pb_decode_svarint`](../../docs/core_catalog/bindings/document.lm2#L10064)
- [`document\binary\pb_decode_varint`](../../docs/core_catalog/bindings/document.lm2#L10069)
- [`document\binary\pb_decode_varint32`](../../docs/core_catalog/bindings/document.lm2#L10074)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `buf`, `maxsize`, `byte_count`, `buffer_size`, `size`, `bufsize`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |
| `substream`, `wire_type`, `eof` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_key_cstr`](../../docs/core_catalog/bindings/document.lm2#L4089) — Прочитать строковый ключ словаря из заданного списка, отметить его в массиве `bool` и вернуть индекс.
- [`document\binary\mpack_expect_nil`](../../docs/core_catalog/bindings/document.lm2#L5810) — Прочитать nil; для другого значения установить mpack_error_type.
- [`document\binary\mpack_expect_str`](../../docs/core_catalog/bindings/document.lm2#L5825) — Прочитать начало строки и вернуть размер в байтах.
- [`document\binary\mpack_expect_str_buf`](../../docs/core_catalog/bindings/document.lm2#L4389) — Прочитать строку не больше заданного размера в указанный буфер и вернуть размер в байтах.
- [`document\binary\mpack_expect_str_length`](../../docs/core_catalog/bindings/document.lm2#L5025) — Прочитать начало строки и проверить точное совпадение длины с заданным числом байтов без учёта завершающего NUL.
- [`document\binary\mpack_expect_str_match`](../../docs/core_catalog/bindings/document.lm2#L4474) — Прочитать строку и проверить точное совпадение с заданной строкой.
- [`document\binary\mpack_expect_str_max`](../../docs/core_catalog/bindings/document.lm2#L5068) — Прочитать начало строки и проверить, что длина не превышает заданного числа байтов без учёта завершающего NUL.
- [`document\binary\mpack_expect_tag`](../../docs/core_catalog/bindings/document.lm2#L4152) — Прочитать заголовок объекта MessagePack и проверить точное совпадение с указанным тегом.
- [`document\binary\mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4416) — Прочитать строку в указанный буфер, проверить UTF-8 и отсутствие NUL внутри, затем добавить завершающий NUL.
- [`document\binary\mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4791) — Выделить память и прочитать строку UTF-8 без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- [`document\binary\mpack_peek_tag`](../../docs/core_catalog/bindings/document.lm2#L5870) — Прочитать заголовок следующего объекта MessagePack, не сдвигая позицию чтения.
- [`document\binary\mpack_read_bytes`](../../docs/core_catalog/bindings/document.lm2#L4452) — Прочитать байты строки, двоичного блока или объекта расширенного типа в указанный буфер.
- [`document\binary\mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/document.lm2#L4735) — Выделить память для байтов строки, двоичного блока или объекта расширенного типа, прочитать их и вернуть указатель.
- [`document\binary\mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4847)
- [`document\binary\mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4740) — Прочитать байты строки, двоичного блока или объекта расширенного типа непосредственно из буфера.
- [`document\binary\mpack_read_cstr`](../../docs/core_catalog/bindings/document.lm2#L4623) — Прочитать строку без NUL внутри в указанный буфер и добавить завершающий NUL.
- [`document\binary\mpack_read_native_straddle`](../../docs/core_catalog/bindings/document.lm2#L4462)
- [`document\binary\mpack_read_tag`](../../docs/core_catalog/bindings/document.lm2#L5875) — Прочитать заголовок объекта MessagePack — тег MPack.
- [`document\binary\mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4628) — Прочитать строку UTF-8 без NUL внутри в указанный буфер и добавить завершающий NUL.
- [`document\binary\mpack_reader_context`](../../docs/core_catalog/bindings/document.lm2#L5880)
- [`document\binary\mpack_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L5885) — Освободить объект чтения MPack, проверив, что все составные элементы прочитаны полностью.
- [`document\binary\mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/document.lm2#L4755)
- [`document\binary\mpack_reader_set_context`](../../docs/core_catalog/bindings/document.lm2#L5911) — Задать пользовательский указатель для callback чтения, например заполнения буфера или завершения работы.
- [`document\binary\mpack_reader_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4760)
- [`document\binary\mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4765)
- [`document\binary\mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4770)
- [`document\binary\mpack_skip_bytes`](../../docs/core_catalog/bindings/document.lm2#L4775) — Пропустить байты во входном потоке.
- [`document\binary\pb_decode_tag`](../../docs/core_catalog/bindings/document.lm2#L10159)
- [`document\binary\pb_istream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L9915)
- [`document\binary\pb_make_string_substream`](../../docs/core_catalog/bindings/document.lm2#L10130)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `stream` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `buf`, `dest`, `data`, `size`, `buffer`, `bufsize`, `byte_count` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |
| `fields`, `dest_struct`, `error`, `wire_type`, `fill`, `skip`, `teardown`, `error_fn` | Nanopb получает описание полей и объект назначения; substream ограничивает вложенное поле, wire_type выбирает способ чтения. Callbacks обслуживают поступление байтов и ошибки. |

- [`document\binary\mpack_expect_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5830)
- [`document\binary\mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/document.lm2#L5835) — Прочитать временную метку в секундах, отбросив наносекунды.
- [`document\binary\mpack_expect_true`](../../docs/core_catalog/bindings/document.lm2#L5840) — Прочитать логическое значение; если оно не true, установить mpack_error_type.
- [`document\binary\mpack_expect_utf8`](../../docs/core_catalog/bindings/document.lm2#L4394) — Прочитать строку в указанный буфер, проверить UTF-8 и вернуть размер в байтах.
- [`document\binary\mpack_load_i16`](../../docs/core_catalog/bindings/document.lm2#L5644)
- [`document\binary\mpack_load_i32`](../../docs/core_catalog/bindings/document.lm2#L5649)
- [`document\binary\mpack_load_i64`](../../docs/core_catalog/bindings/document.lm2#L5654)
- [`document\binary\mpack_load_i8`](../../docs/core_catalog/bindings/document.lm2#L5659)
- [`document\binary\mpack_read_native`](../../docs/core_catalog/bindings/document.lm2#L4457)
- [`document\binary\mpack_read_timestamp`](../../docs/core_catalog/bindings/document.lm2#L4802) — Прочитать временную метку из объекта ext заданного размера и завершить чтение этого объекта.
- [`document\binary\mpack_read_utf8`](../../docs/core_catalog/bindings/document.lm2#L4440) — Прочитать байты строки в указанный буфер с проверкой UTF-8.
- [`document\binary\mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/document.lm2#L4745) — Прочитать байты строки непосредственно из буфера и проверить UTF-8.
- [`document\binary\mpack_reader_ensure`](../../docs/core_catalog/bindings/document.lm2#L4750)
- [`document\binary\mpack_reader_error`](../../docs/core_catalog/bindings/document.lm2#L5890) — Получить состояние ошибки средства чтения MPack.
- [`document\binary\mpack_reader_flag_error`](../../docs/core_catalog/bindings/document.lm2#L4131) — Установить состояние ошибки для средства чтения и вызвать callback ошибки, если он задан.
- [`document\binary\mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/document.lm2#L4136) — Если ошибка отличается от mpack_ok, установить её для средства чтения; вернуть итоговое состояние ошибки.
- [`document\binary\mpack_reader_init`](../../docs/core_catalog/bindings/document.lm2#L4641) — Инициализировать средство чтения MPack с указанным буфером.
- [`document\binary\mpack_reader_init_data`](../../docs/core_catalog/bindings/document.lm2#L4428) — Инициализировать средство чтения MPack для заранее загруженного непрерывного блока данных.
- [`document\binary\mpack_reader_init_error`](../../docs/core_catalog/bindings/document.lm2#L4141) — Инициализировать средство чтения MPack в состоянии ошибки.
- [`document\binary\mpack_reader_init_file`](../../docs/core_catalog/bindings/document.lm2#L5960)
- [`document\binary\mpack_reader_init_filename`](../../docs/core_catalog/bindings/document.lm2#L5965) — Инициализировать средство чтения MPack из файла.
- [`document\binary\mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L4313) — Инициализировать средство чтения MPack через FILE.
- [`document\binary\mpack_reader_remaining`](../../docs/core_catalog/bindings/document.lm2#L5949)
- [`document\binary\mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L3959) — Задать обработчик ошибки чтения.
- [`document\binary\mpack_reader_set_fill`](../../docs/core_catalog/bindings/document.lm2#L3970) — Задать функцию пополнения буфера после исчерпания данных.
- [`document\binary\mpack_reader_set_skip`](../../docs/core_catalog/bindings/document.lm2#L3981) — Задать функцию пропуска байтов во входном потоке.
- [`document\binary\mpack_reader_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L3992) — Задать функцию завершения работы при уничтожении средства чтения.
- [`document\binary\mpack_reader_track_element`](../../docs/core_catalog/bindings/document.lm2#L5895)
- [`document\binary\mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L5900)
- [`document\binary\pb_decode`](../../docs/core_catalog/bindings/document.lm2#L10097)
- [`document\binary\pb_decode_ex`](../../docs/core_catalog/bindings/document.lm2#L9849)
- [`document\binary\pb_decode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L10054)
- [`document\binary\pb_decode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L10059)
- [`document\binary\pb_read`](../../docs/core_catalog/bindings/document.lm2#L9875)
- [`document\binary\pb_release`](../../docs/core_catalog/bindings/document.lm2#L9951)
- [`document\binary\pb_skip_field`](../../docs/core_catalog/bindings/document.lm2#L9822)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
