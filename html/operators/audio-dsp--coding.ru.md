# Кодирование и контроль ошибок

Кодирование и контроль ошибок — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

CRC добавляет проверку целостности, FEC — избыточность для исправления ошибок, а interleaving переставляет данные перед передачей. Размеры закодированного и исходного блоков определяются выбранной схемой.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-coding"></a>
## Кодирование и контроль ошибок

Кодирование битовых последовательностей, контроль ошибок и их исправление.


<a id="family-dsp-bitops"></a>
### Биты, упаковка и код Gray

- `audio\dsp\count_bit_errors` — Подсчитать различающиеся биты двух символов.
- `audio\dsp\count_bit_errors_array` — Подсчитать различающиеся биты двух массивов символов.
- `audio\dsp\gray_decode` — Декодировать код Gray в обычное двоичное представление беззнакового целого числа.
- `audio\dsp\gray_encode` — Преобразовать беззнаковое целое число в код Gray: коды соседних значений различаются ровно одним битом.
- `audio\dsp\liquid_count_leading_zeros` — Подсчитать ведущие нулевые биты целого числа.
- `audio\dsp\liquid_count_ones` — Подсчитать единичные биты целого машинного размера.
- `audio\dsp\liquid_count_ones_mod2` — Подсчитать единичные биты целого машинного размера по модулю 2.
- `audio\dsp\liquid_count_ones_mod2_uint16` — Подсчитать единичные биты 16-битного целого числа по модулю 2.
- `audio\dsp\liquid_count_ones_mod2_uint32` — Подсчитать единичные биты 32-битного целого числа по модулю 2.
- `audio\dsp\liquid_count_ones_uint16` — Подсчитать единичные биты 16-битного целого числа.
- `audio\dsp\liquid_count_ones_uint32` — Подсчитать единичные биты 32-битного целого числа.
- `audio\dsp\liquid_hamming`
- `audio\dsp\liquid_lbcircshift` — Циклически сдвинуть массив влево на `_b` битов.
- `audio\dsp\liquid_lbshift` — Сдвинуть массив влево на `_b` битов с заполнением нулями.
- `audio\dsp\liquid_lcircshift` — Циклически сдвинуть массив влево на `_b` байтов.
- `audio\dsp\liquid_lshift` — Сдвинуть массив влево на `_b` байтов с заполнением нулями.
- `audio\dsp\liquid_msb_index`
- `audio\dsp\liquid_pack_array` — Упаковать символы в двоичный массив.
- `audio\dsp\liquid_pack_bytes` — Упаковать однобитные символы в байты.
- `audio\dsp\liquid_pack_soft_bits` — Упаковать мягкие биты в символ.
- `audio\dsp\liquid_rbcircshift` — Циклически сдвинуть массив вправо на `_b` битов.
- `audio\dsp\liquid_rbshift` — Сдвинуть массив вправо на `_b` битов с заполнением нулями.
- `audio\dsp\liquid_rcircshift` — Циклически сдвинуть массив вправо на `_b` байтов.
- `audio\dsp\liquid_repack_bytes` — Переупаковать байты с произвольными размерами символов.
- `audio\dsp\liquid_reverse_byte` — Обратить порядок битов байта, слова или другого значения.
- `audio\dsp\liquid_reverse_uint16`
- `audio\dsp\liquid_reverse_uint24`
- `audio\dsp\liquid_reverse_uint32`
- `audio\dsp\liquid_rshift` — Сдвинуть массив вправо на `_b` байтов с заполнением нулями.
- `audio\dsp\liquid_sprintf_bitstring` — Записать строку битов в массив символов.
- `audio\dsp\liquid_unpack_array` — Распаковать символы из двоичного массива.
- `audio\dsp\liquid_unpack_bytes` — Распаковать байты в однобитные символы.
- `audio\dsp\liquid_unpack_soft_bits` — Распаковать мягкие биты в символ.


<a id="family-dsp-crc"></a>
### Проверка CRC

- `audio\dsp\crc_append_key` — Вычислить контрольное значение и добавить его в конец сообщения.
- `audio\dsp\crc_check_key` — Проверить сообщение по контрольному значению, добавленному в конец массива.
- `audio\dsp\crc_generate_key`
- `audio\dsp\crc_get_length` — Получить длину CRC в байтах.
- `audio\dsp\crc_sizeof_key` — Получить размер контрольного значения в байтах.
- `audio\dsp\crc_validate_message` — Проверить сообщение по контрольному значению обнаружения ошибок.


<a id="family-dsp-fec"></a>
### Исправление ошибок

- `audio\dsp\fec_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\fec_create` — Создать объект коррекции ошибок FEC заданной схемы.
- `audio\dsp\fec_decode` — Декодировать блок данных по схеме FEC.
- `audio\dsp\fec_decode_soft` — Декодировать блок данных по схеме FEC с мягким решением.
- `audio\dsp\fec_destroy` — Удалить объект FEC и освободить всю внутреннюю память.
- `audio\dsp\fec_encode` — Закодировать блок данных по схеме FEC.
- `audio\dsp\fec_get_enc_msg_length`
- `audio\dsp\fec_get_rate` — Получить теоретическую скорость выбранного кода коррекции ошибок без создания объекта.
- `audio\dsp\fec_print` — Вывести внутренние данные FEC в `stdout`.
- `audio\dsp\fec_recreate` — Пересоздать объект FEC для новой схемы, изменив выделение внутренней памяти при необходимости.
- `audio\dsp\hamming`


<a id="family-dsp-interleaver"></a>
### Перестановка данных

- `audio\dsp\interleaver_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\interleaver_create` — Создать перемежитель для заданного числа входных байтов.
- `audio\dsp\interleaver_decode` — Выполнить обратное перемежение при декодировании.
- `audio\dsp\interleaver_decode_soft` — Выполнить обратное перемежение мягких битов.
- `audio\dsp\interleaver_destroy`
- `audio\dsp\interleaver_encode` — Выполнить прямое перемежение при кодировании.
- `audio\dsp\interleaver_encode_soft` — Выполнить прямое перемежение мягких битов.
- `audio\dsp\interleaver_print` — Вывести внутренние данные перемежителя.
- `audio\dsp\interleaver_set_depth` — Задать глубину — число внутренних итераций.


<a id="family-dsp-scramble"></a>
### Скремблирование

- `audio\dsp\scramble_data` — Скремблировать последовательность данных для выравнивания её спектра.
- `audio\dsp\unscramble_data`
- `audio\dsp\unscramble_data_soft`


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
