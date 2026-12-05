# Кодирование и контроль ошибок

Кодирование и контроль ошибок — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-coding"></a>
## Кодирование и контроль ошибок

Кодирование битовых последовательностей, контроль ошибок и их исправление.

- [`audio\dsp\count_bit_errors`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L671) — Подсчитать различающиеся биты двух символов.
- [`audio\dsp\count_bit_errors_array`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L672) — Подсчитать различающиеся биты двух массивов символов.
- [`audio\dsp\crc_append_key`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L702) — Вычислить контрольное значение и добавить его в конец сообщения.
- [`audio\dsp\crc_check_key`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L703) — Проверить сообщение по контрольному значению, добавленному в конец массива.
- [`audio\dsp\crc_generate_key`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L704)
- [`audio\dsp\crc_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L705) — Получить длину CRC в байтах.
- [`audio\dsp\crc_sizeof_key`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L706) — Получить размер контрольного значения в байтах.
- [`audio\dsp\crc_validate_message`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L707) — Проверить сообщение по контрольному значению обнаружения ошибок.
- [`audio\dsp\fec_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L920) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fec_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L921) — Создать объект коррекции ошибок FEC заданной схемы.
- [`audio\dsp\fec_decode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L922) — Декодировать блок данных по схеме FEC.
- [`audio\dsp\fec_decode_soft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L923) — Декодировать блок данных по схеме FEC с мягким решением.
- [`audio\dsp\fec_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L924) — Удалить объект FEC и освободить всю внутреннюю память.
- [`audio\dsp\fec_encode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L925) — Закодировать блок данных по схеме FEC.
- [`audio\dsp\fec_get_enc_msg_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L926)
- [`audio\dsp\fec_get_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L927) — Получить теоретическую скорость выбранного кода коррекции ошибок без создания объекта.
- [`audio\dsp\fec_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L928) — Вывести внутренние данные FEC в `stdout`.
- [`audio\dsp\fec_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L929) — Пересоздать объект FEC для новой схемы, изменив выделение внутренней памяти при необходимости.
- [`audio\dsp\gray_decode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1413) — Декодировать код Gray в обычное двоичное представление беззнакового целого числа.
- [`audio\dsp\gray_encode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1414) — Преобразовать беззнаковое целое число в код Gray: коды соседних значений различаются ровно одним битом.
- [`audio\dsp\hamming`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1415)
- [`audio\dsp\interleaver_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1590) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\interleaver_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1591) — Создать перемежитель для заданного числа входных байтов.
- [`audio\dsp\interleaver_decode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1592) — Выполнить обратное перемежение при декодировании.
- [`audio\dsp\interleaver_decode_soft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1593) — Выполнить обратное перемежение мягких битов.
- [`audio\dsp\interleaver_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1594)
- [`audio\dsp\interleaver_encode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1595) — Выполнить прямое перемежение при кодировании.
- [`audio\dsp\interleaver_encode_soft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1596) — Выполнить прямое перемежение мягких битов.
- [`audio\dsp\interleaver_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1597) — Вывести внутренние данные перемежителя.
- [`audio\dsp\interleaver_set_depth`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1598) — Задать глубину — число внутренних итераций.
- [`audio\dsp\liquid_count_leading_zeros`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1621) — Подсчитать ведущие нулевые биты целого числа.
- [`audio\dsp\liquid_count_ones`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1622) — Подсчитать единичные биты целого машинного размера.
- [`audio\dsp\liquid_count_ones_mod2`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1623) — Подсчитать единичные биты целого машинного размера по модулю 2.
- [`audio\dsp\liquid_count_ones_mod2_uint16`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1624) — Подсчитать единичные биты 16-битного целого числа по модулю 2.
- [`audio\dsp\liquid_count_ones_mod2_uint32`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1625) — Подсчитать единичные биты 32-битного целого числа по модулю 2.
- [`audio\dsp\liquid_count_ones_uint16`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1626) — Подсчитать единичные биты 16-битного целого числа.
- [`audio\dsp\liquid_count_ones_uint32`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1627) — Подсчитать единичные биты 32-битного целого числа.
- [`audio\dsp\liquid_hamming`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1672)
- [`audio\dsp\liquid_lbcircshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1681) — Циклически сдвинуть массив влево на `_b` битов.
- [`audio\dsp\liquid_lbshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1682) — Сдвинуть массив влево на `_b` битов с заполнением нулями.
- [`audio\dsp\liquid_lcircshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1683) — Циклически сдвинуть массив влево на `_b` байтов.
- [`audio\dsp\liquid_lshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1724) — Сдвинуть массив влево на `_b` байтов с заполнением нулями.
- [`audio\dsp\liquid_msb_index`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1732)
- [`audio\dsp\liquid_pack_array`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1736) — Упаковать символы в двоичный массив.
- [`audio\dsp\liquid_pack_bytes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1737) — Упаковать однобитные символы в байты.
- [`audio\dsp\liquid_pack_soft_bits`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1738) — Упаковать мягкие биты в символ.
- [`audio\dsp\liquid_rbcircshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1746) — Циклически сдвинуть массив вправо на `_b` битов.
- [`audio\dsp\liquid_rbshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1747) — Сдвинуть массив вправо на `_b` битов с заполнением нулями.
- [`audio\dsp\liquid_rcircshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1748) — Циклически сдвинуть массив вправо на `_b` байтов.
- [`audio\dsp\liquid_repack_bytes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1751) — Переупаковать байты с произвольными размерами символов.
- [`audio\dsp\liquid_reverse_byte`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1752) — Обратить порядок битов байта, слова или другого значения.
- [`audio\dsp\liquid_reverse_uint16`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1753)
- [`audio\dsp\liquid_reverse_uint24`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1754)
- [`audio\dsp\liquid_reverse_uint32`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1755)
- [`audio\dsp\liquid_rshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1757) — Сдвинуть массив вправо на `_b` байтов с заполнением нулями.
- [`audio\dsp\liquid_sprintf_bitstring`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1761) — Записать строку битов в массив символов.
- [`audio\dsp\liquid_unpack_array`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1773) — Распаковать символы из двоичного массива.
- [`audio\dsp\liquid_unpack_bytes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1774) — Распаковать байты в однобитные символы.
- [`audio\dsp\liquid_unpack_soft_bits`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1775) — Распаковать мягкие биты в символ.
- [`audio\dsp\scramble_data`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2528) — Скремблировать последовательность данных для выравнивания её спектра.
- [`audio\dsp\unscramble_data`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2814)
- [`audio\dsp\unscramble_data_soft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2815)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
