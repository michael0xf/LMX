# Кодирование и контроль ошибок

Кодирование и контроль ошибок — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

CRC добавляет проверку целостности, FEC — избыточность для исправления ошибок, а interleaving переставляет данные перед передачей. Размеры закодированного и исходного блоков определяются выбранной схемой.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-coding"></a>
## Кодирование и контроль ошибок

Кодирование битовых последовательностей, контроль ошибок и их исправление.


<a id="family-dsp-bitops"></a>
### Биты, упаковка и код Gray

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_n`, `_src`, `_b` | Битовое слово либо массив байтов; в сдвигах `_n` задаёт длину массива, `_b` — число битов сдвига. |
| `_sym_in`, `_sym_out`, `_sym_in_len`, `_sym_out_len` | Исходные и результирующие символы и вместимость массивов при перепаковке. |
| `_sym_in_bps`, `_sym_out_bps`, `_bps`, `_num_written` | Разрядность символов до/после преобразования и место для фактически записанного числа символов. |
| `_soft_bits`, `_k` | Мягкие решения по отдельным битам и их количество. |

- [`audio\dsp\count_bit_errors`](../../docs/core_catalog/bindings/audio.lm2#L46283) — Подсчитать различающиеся биты двух символов.
- [`audio\dsp\count_bit_errors_array`](../../docs/core_catalog/bindings/audio.lm2#L46284) — Подсчитать различающиеся биты двух массивов символов.
- [`audio\dsp\gray_decode`](../../docs/core_catalog/bindings/audio.lm2#L47020) — Декодировать код Gray в обычное двоичное представление беззнакового целого числа.
- [`audio\dsp\gray_encode`](../../docs/core_catalog/bindings/audio.lm2#L47021) — Преобразовать беззнаковое целое число в код Gray: коды соседних значений различаются ровно одним битом.
- [`audio\dsp\liquid_count_leading_zeros`](../../docs/core_catalog/bindings/audio.lm2#L47228) — Подсчитать ведущие нулевые биты целого числа.
- [`audio\dsp\liquid_count_ones`](../../docs/core_catalog/bindings/audio.lm2#L47229) — Подсчитать единичные биты целого машинного размера.
- [`audio\dsp\liquid_count_ones_mod2`](../../docs/core_catalog/bindings/audio.lm2#L47230) — Подсчитать единичные биты целого машинного размера по модулю 2.
- [`audio\dsp\liquid_count_ones_mod2_uint16`](../../docs/core_catalog/bindings/audio.lm2#L47231) — Подсчитать единичные биты 16-битного целого числа по модулю 2.
- [`audio\dsp\liquid_count_ones_mod2_uint32`](../../docs/core_catalog/bindings/audio.lm2#L47232) — Подсчитать единичные биты 32-битного целого числа по модулю 2.
- [`audio\dsp\liquid_count_ones_uint16`](../../docs/core_catalog/bindings/audio.lm2#L47233) — Подсчитать единичные биты 16-битного целого числа.
- [`audio\dsp\liquid_count_ones_uint32`](../../docs/core_catalog/bindings/audio.lm2#L47234) — Подсчитать единичные биты 32-битного целого числа.
- [`audio\dsp\liquid_hamming`](../../docs/core_catalog/bindings/audio.lm2#L47277)
- [`audio\dsp\liquid_lbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L47286) — Циклически сдвинуть массив влево на `_b` битов.
- [`audio\dsp\liquid_lbshift`](../../docs/core_catalog/bindings/audio.lm2#L47287) — Сдвинуть массив влево на `_b` битов с заполнением нулями.
- [`audio\dsp\liquid_lcircshift`](../../docs/core_catalog/bindings/audio.lm2#L47288) — Циклически сдвинуть массив влево на `_b` байтов.
- [`audio\dsp\liquid_lshift`](../../docs/core_catalog/bindings/audio.lm2#L47321) — Сдвинуть массив влево на `_b` байтов с заполнением нулями.
- [`audio\dsp\liquid_msb_index`](../../docs/core_catalog/bindings/audio.lm2#L47329)
- [`audio\dsp\liquid_pack_array`](../../docs/core_catalog/bindings/audio.lm2#L47333) — Упаковать символы в двоичный массив.
- [`audio\dsp\liquid_pack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L47334) — Упаковать однобитные символы в байты.
- [`audio\dsp\liquid_pack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L47335) — Упаковать мягкие биты в символ.
- [`audio\dsp\liquid_rbcircshift`](../../docs/core_catalog/bindings/audio.lm2#L47343) — Циклически сдвинуть массив вправо на `_b` битов.
- [`audio\dsp\liquid_rbshift`](../../docs/core_catalog/bindings/audio.lm2#L47344) — Сдвинуть массив вправо на `_b` битов с заполнением нулями.
- [`audio\dsp\liquid_rcircshift`](../../docs/core_catalog/bindings/audio.lm2#L47345) — Циклически сдвинуть массив вправо на `_b` байтов.
- [`audio\dsp\liquid_repack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L47348) — Переупаковать байты с произвольными размерами символов.
- [`audio\dsp\liquid_reverse_byte`](../../docs/core_catalog/bindings/audio.lm2#L47349) — Обратить порядок битов байта, слова или другого значения.
- [`audio\dsp\liquid_reverse_uint16`](../../docs/core_catalog/bindings/audio.lm2#L47350)
- [`audio\dsp\liquid_reverse_uint24`](../../docs/core_catalog/bindings/audio.lm2#L47351)
- [`audio\dsp\liquid_reverse_uint32`](../../docs/core_catalog/bindings/audio.lm2#L47352)
- [`audio\dsp\liquid_rshift`](../../docs/core_catalog/bindings/audio.lm2#L47354) — Сдвинуть массив вправо на `_b` байтов с заполнением нулями.
- [`audio\dsp\liquid_sprintf_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L47358) — Записать строку битов в массив символов.
- [`audio\dsp\liquid_unpack_array`](../../docs/core_catalog/bindings/audio.lm2#L47370) — Распаковать символы из двоичного массива.
- [`audio\dsp\liquid_unpack_bytes`](../../docs/core_catalog/bindings/audio.lm2#L47371) — Распаковать байты в однобитные символы.
- [`audio\dsp\liquid_unpack_soft_bits`](../../docs/core_catalog/bindings/audio.lm2#L47372) — Распаковать мягкие биты в символ.


<a id="family-dsp-crc"></a>
### Проверка CRC

| Аргументы | Назначение и использование |
| --- | --- |
| `_scheme` | Выбранный алгоритм проверки CRC. |
| `_msg`, `_n` | Буфер сообщения и длина полезной части в байтах. Для append буфер также вмещает CRC. |
| `_key` | Вычисленное значение CRC для отдельной проверки. |

- [`audio\dsp\crc_append_key`](../../docs/core_catalog/bindings/audio.lm2#L46314) — Вычислить контрольное значение и добавить его в конец сообщения.
- [`audio\dsp\crc_check_key`](../../docs/core_catalog/bindings/audio.lm2#L46315) — Проверить сообщение по контрольному значению, добавленному в конец массива.
- [`audio\dsp\crc_generate_key`](../../docs/core_catalog/bindings/audio.lm2#L46316)
- [`audio\dsp\crc_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46317) — Получить длину CRC в байтах.
- [`audio\dsp\crc_sizeof_key`](../../docs/core_catalog/bindings/audio.lm2#L46318) — Получить размер контрольного значения в байтах.
- [`audio\dsp\crc_validate_message`](../../docs/core_catalog/bindings/audio.lm2#L46319) — Проверить сообщение по контрольному значению обнаружения ошибок.


<a id="family-dsp-fec"></a>
### Исправление ошибок

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_scheme`, `_opts` | Схема FEC и её параметры. |
| `_msg_dec`, `_dec_msg_len`, `_msg_enc` | Исходные/декодированные байты, их длина и кодированный буфер. Размер кодированного буфера получают через `fec_get_enc_msg_length`. |
| `_msg_len` | Длина сообщения для расчёта параметров выбранной схемы. |

- [`audio\dsp\fec_copy`](../../docs/core_catalog/bindings/audio.lm2#L46532) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fec_create`](../../docs/core_catalog/bindings/audio.lm2#L46533) — Создать объект коррекции ошибок FEC заданной схемы.
- [`audio\dsp\fec_decode`](../../docs/core_catalog/bindings/audio.lm2#L46534) — Декодировать блок данных по схеме FEC.
- [`audio\dsp\fec_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L46535) — Декодировать блок данных по схеме FEC с мягким решением.
- [`audio\dsp\fec_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46536) — Удалить объект FEC и освободить всю внутреннюю память.
- [`audio\dsp\fec_encode`](../../docs/core_catalog/bindings/audio.lm2#L46537) — Закодировать блок данных по схеме FEC.
- [`audio\dsp\fec_get_enc_msg_length`](../../docs/core_catalog/bindings/audio.lm2#L46538)
- [`audio\dsp\fec_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L46539) — Получить теоретическую скорость выбранного кода коррекции ошибок без создания объекта.
- [`audio\dsp\fec_print`](../../docs/core_catalog/bindings/audio.lm2#L46540) — Вывести внутренние данные FEC в `stdout`.
- [`audio\dsp\fec_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46541) — Пересоздать объект FEC для новой схемы, изменив выделение внутренней памяти при необходимости.
- [`audio\dsp\hamming`](../../docs/core_catalog/bindings/audio.lm2#L47022)


<a id="family-dsp-interleaver"></a>
### Перестановка данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_n`, `_depth` | Длина сообщения в байтах и глубина interleaver. |
| `_msg_dec`, `_msg_enc` | Исходная и переставленная последовательности; decode восстанавливает исходный порядок. |

- [`audio\dsp\interleaver_copy`](../../docs/core_catalog/bindings/audio.lm2#L47197) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\interleaver_create`](../../docs/core_catalog/bindings/audio.lm2#L47198) — Создать перемежитель для заданного числа входных байтов.
- [`audio\dsp\interleaver_decode`](../../docs/core_catalog/bindings/audio.lm2#L47199) — Выполнить обратное перемежение при декодировании.
- [`audio\dsp\interleaver_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L47200) — Выполнить обратное перемежение мягких битов.
- [`audio\dsp\interleaver_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47201)
- [`audio\dsp\interleaver_encode`](../../docs/core_catalog/bindings/audio.lm2#L47202) — Выполнить прямое перемежение при кодировании.
- [`audio\dsp\interleaver_encode_soft`](../../docs/core_catalog/bindings/audio.lm2#L47203) — Выполнить прямое перемежение мягких битов.
- [`audio\dsp\interleaver_print`](../../docs/core_catalog/bindings/audio.lm2#L47204) — Вывести внутренние данные перемежителя.
- [`audio\dsp\interleaver_set_depth`](../../docs/core_catalog/bindings/audio.lm2#L47205) — Задать глубину — число внутренних итераций.


<a id="family-dsp-scramble"></a>
### Скремблирование

**Аргументы:** `_x`, `_len` — Массив и его длина в байтах; scramble/unscramble меняют его на месте. Для soft-формы массив содержит по восемь мягких битов на байт.

- [`audio\dsp\scramble_data`](../../docs/core_catalog/bindings/audio.lm2#L48115) — Скремблировать последовательность данных для выравнивания её спектра.
- [`audio\dsp\unscramble_data`](../../docs/core_catalog/bindings/audio.lm2#L48401)
- [`audio\dsp\unscramble_data_soft`](../../docs/core_catalog/bindings/audio.lm2#L48402)


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
