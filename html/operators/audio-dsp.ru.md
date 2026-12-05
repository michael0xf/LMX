# Обработка сигналов

Обработка сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md)

Группа: `audio\dsp`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Осцилляторы и генерация сигналов](audio-dsp--oscillators.ru.md) | 145 |
| [Усиление и автоматическая регулировка](audio-dsp--gain.ru.md) | 81 |
| [Фильтры — 1](audio-dsp--filters-01.ru.md) | 300 |
| [Фильтры — 2](audio-dsp--filters-02.ru.md) | 220 |
| [Изменение частоты дискретизации](audio-dsp--resampling.ru.md) | 217 |
| [Спектральные преобразования](audio-dsp--transforms.ru.md) | 154 |
| [Векторные и матричные вычисления](audio-dsp--vector-math.ru.md) | 262 |
| [Числовые и специальные функции](audio-dsp--numeric.ru.md) | 51 |
| [Модуляция и демодуляция](audio-dsp--modulation.ru.md) | 178 |
| [Кадры и пакетная передача](audio-dsp--framing.ru.md) | 194 |
| [Кодирование и контроль ошибок](audio-dsp--coding.ru.md) | 62 |
| [Синхронизация и оценка канала](audio-dsp--synchronization.ru.md) | 255 |
| [Буферы и задержки](audio-dsp--buffers.ru.md) | 82 |
| [Поиск оптимума и генетические алгоритмы](audio-dsp--optimization.ru.md) | 52 |

## Содержание

- [Последовательности и корреляция](#purpose-sequences)
- [Оконные функции](#purpose-windows)
- [Квантование и преобразование отсчётов](#purpose-quantization)
- [Параметры, память и диагностика](#purpose-utilities)

<a id="purpose-sequences"></a>
## Последовательности и корреляция

- [`audio\dsp\autocorr_cccf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L530) — Создать автокоррелятор с заданными длиной окна и задержкой.
- [`audio\dsp\autocorr_cccf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L531) — Удалить автокоррелятор и освободить внутреннюю память.
- [`audio\dsp\autocorr_cccf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L532) — Вычислить один отсчёт автокорреляции.
- [`audio\dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L533) — Вычислить автокорреляцию блока отсчётов; входной и выходной массивы могут совпадать.
- [`audio\dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L534)
- [`audio\dsp\autocorr_cccf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L535) — Вывести параметры автокоррелятора в `stdout`.
- [`audio\dsp\autocorr_cccf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L536) — Добавить отсчёт в автокоррелятор.
- [`audio\dsp\autocorr_cccf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L537) — Сбросить внутреннее состояние автокоррелятора.
- [`audio\dsp\autocorr_cccf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L538) — Записать блок отсчётов в автокоррелятор.
- [`audio\dsp\autocorr_rrrf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L539) — Создать автокоррелятор с заданными длиной окна и задержкой.
- [`audio\dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L540) — Удалить автокоррелятор и освободить внутреннюю память.
- [`audio\dsp\autocorr_rrrf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L541) — Вычислить один отсчёт автокорреляции.
- [`audio\dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L542) — Вычислить автокорреляцию блока отсчётов; входной и выходной массивы могут совпадать.
- [`audio\dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L543)
- [`audio\dsp\autocorr_rrrf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L544) — Вывести параметры автокоррелятора в `stdout`.
- [`audio\dsp\autocorr_rrrf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L545) — Добавить отсчёт в автокоррелятор.
- [`audio\dsp\autocorr_rrrf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L546) — Сбросить внутреннее состояние автокоррелятора.
- [`audio\dsp\autocorr_rrrf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L547) — Записать блок отсчётов в автокоррелятор.
- [`audio\dsp\bsequence_accumulate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L575) — Подсчитать единицы в двоичной последовательности.
- [`audio\dsp\bsequence_add`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L576) — Выполнить двоичное сложение двух битовых последовательностей.
- [`audio\dsp\bsequence_circshift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L577)
- [`audio\dsp\bsequence_correlate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L578) — Вычислить корреляцию двух двоичных последовательностей.
- [`audio\dsp\bsequence_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L579) — Создать двоичную последовательность заданной длины в битах.
- [`audio\dsp\bsequence_create_ccodes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L580) — Создать две последовательности дополняющих кодов; длина должна быть степенью двойки не меньше `8`.
- [`audio\dsp\bsequence_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L581) — Освободить память двоичной последовательности.
- [`audio\dsp\bsequence_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L582) — Получить длину двоичной последовательности в битах.
- [`audio\dsp\bsequence_index`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L583) — Получить значение бита двоичной последовательности по индексу.
- [`audio\dsp\bsequence_init`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L584) — Инициализировать последовательность внешним массивом.
- [`audio\dsp\bsequence_init_msequence`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L585) — Инициализировать двоичную последовательность по m-последовательности.
- [`audio\dsp\bsequence_mul`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L586) — Выполнить двоичное умножение двух битовых последовательностей.
- [`audio\dsp\bsequence_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L587) — Вывести последовательность на экран.
- [`audio\dsp\bsequence_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L588) — Добавить бит в конец двоичной последовательности.
- [`audio\dsp\bsequence_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L589) — Обнулить двоичную последовательность.
- [`audio\dsp\msequence_advance`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1958) — Продвинуть m-последовательность в сдвиговом регистре и вернуть выходной бит.
- [`audio\dsp\msequence_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1959) — Скопировать объект m-последовательности максимальной длины.
- [`audio\dsp\msequence_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1960) — Создать m-последовательность максимальной длины со сдвиговым регистром на `_m` битов.
- [`audio\dsp\msequence_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1961) — Создать последовательность максимальной длины с параметрами по умолчанию.
- [`audio\dsp\msequence_create_genpoly`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1962) — Создать m-последовательность максимальной длины по порождающему полиному.
- [`audio\dsp\msequence_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1963) — Удалить m-последовательность и освободить всю внутреннюю память.
- [`audio\dsp\msequence_generate_symbol`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1964) — Продвинуть сдвиговый регистр на `_bps` битов и вернуть собранный из них псевдослучайный символ.
- [`audio\dsp\msequence_genpoly_period`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1965) — Измерить период порождающего полинома.
- [`audio\dsp\msequence_get_genpoly`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1966) — Получить порождающий полином `g`.
- [`audio\dsp\msequence_get_genpoly_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1967) — Получить длину порождающего полинома `g` — `m`.
- [`audio\dsp\msequence_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1968) — Получить длину последовательности `n = 2^m - 1`.
- [`audio\dsp\msequence_get_state`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1969) — Получить внутреннее состояние последовательности.
- [`audio\dsp\msequence_measure_period`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1970) — Измерить период сдвигового регистра; при подходящем полиноме он равен `2^m - 1`.
- [`audio\dsp\msequence_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1971) — Вывести внутреннее состояние последовательности на экран.
- [`audio\dsp\msequence_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1972) — Вернуть сдвиговый регистр m-последовательности в исходное состояние, обычно `1`.
- [`audio\dsp\msequence_set_state`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1973) — Задать внутреннее состояние последовательности.

<a id="purpose-windows"></a>
## Оконные функции

- [`audio\dsp\blackmanharris`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L552)
- [`audio\dsp\blackmanharris7`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L553)
- [`audio\dsp\flattop`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1257)
- [`audio\dsp\hann`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1416)
- [`audio\dsp\kaiser`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1599)
- [`audio\dsp\kaiser_beta_As`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1600)
- [`audio\dsp\kbd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1601)
- [`audio\dsp\kbd_window`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1602)
- [`audio\dsp\liquid_blackmanharris`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1616)
- [`audio\dsp\liquid_blackmanharris7`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1617) — Окно Blackman–Harris седьмого порядка.
- [`audio\dsp\liquid_flattop`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1660)
- [`audio\dsp\liquid_hann`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1673)
- [`audio\dsp\liquid_kaiser`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1677)
- [`audio\dsp\liquid_kbd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1678) — Вычислить один отсчёт производного окна Kaiser–Bessel.
- [`audio\dsp\liquid_kbd_window`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1679) — Вычислить полное производное окно Kaiser–Bessel.
- [`audio\dsp\liquid_rcostaper_window`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1749)
- [`audio\dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1750)
- [`audio\dsp\liquid_windowf`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1805) — Вычислить оконную функцию заданного типа.
- [`audio\dsp\windowcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2833) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\windowcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2834) — Создать оконный буфер фиксированной длины.
- [`audio\dsp\windowcf_debug_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2835) — Вывести данные оконного буфера с дополнительными сведениями в `stdout`.
- [`audio\dsp\windowcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2836) — Удалить оконный буфер и освободить всю внутреннюю память.
- [`audio\dsp\windowcf_index`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2837) — Получить отсчёт окна по индексу и сохранить его в `_v`.
- [`audio\dsp\windowcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2838) — Вывести данные оконного буфера в `stdout`.
- [`audio\dsp\windowcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2839) — Добавить отсчёт справа в окно, вытеснив самый старый отсчёт слева.
- [`audio\dsp\windowcf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2840) — Получить указатель на выровненный внутренний массив окна.
- [`audio\dsp\windowcf_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2841) — Пересоздать оконный буфер с новой длиной.
- [`audio\dsp\windowcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2842) — Обнулить оконный буфер.
- [`audio\dsp\windowcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2843) — Записать массив отсчётов в окно, эквивалентно последовательному добавлению каждого отсчёта.
- [`audio\dsp\windowf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2844) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\windowf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2845) — Создать оконный буфер фиксированной длины.
- [`audio\dsp\windowf_debug_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2846) — Вывести данные оконного буфера с дополнительными сведениями в `stdout`.
- [`audio\dsp\windowf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2847) — Удалить оконный буфер и освободить всю внутреннюю память.
- [`audio\dsp\windowf_index`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2848) — Получить отсчёт окна по индексу и сохранить его в `_v`.
- [`audio\dsp\windowf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2849) — Вывести данные оконного буфера в `stdout`.
- [`audio\dsp\windowf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2850) — Добавить отсчёт справа в окно, вытеснив самый старый отсчёт слева.
- [`audio\dsp\windowf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2851) — Получить указатель на выровненный внутренний массив окна.
- [`audio\dsp\windowf_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2852) — Пересоздать оконный буфер с новой длиной.
- [`audio\dsp\windowf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2853) — Обнулить оконный буфер.
- [`audio\dsp\windowf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2854) — Записать массив отсчётов в окно, эквивалентно последовательному добавлению каждого отсчёта.

<a id="purpose-quantization"></a>
## Квантование и преобразование отсчётов

- [`audio\dsp\cvsd_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L708) — Создать объект CVSD для кодирования и декодирования аудиосигнала.
- [`audio\dsp\cvsd_decode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L709) — Декодировать входной бит в один отсчёт и вернуть его значение.
- [`audio\dsp\cvsd_decode8`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L710) — Декодировать восемь отсчётов за вызов.
- [`audio\dsp\cvsd_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L711) — Удалить объект CVSD и освободить всю внутреннюю память.
- [`audio\dsp\cvsd_encode`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L712) — Закодировать один отсчёт одним битом.
- [`audio\dsp\cvsd_encode8`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L713) — Закодировать восемь отсчётов за вызов.
- [`audio\dsp\cvsd_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L714) — Вывести параметры CVSD в `stdout`.
- [`audio\dsp\quantize_adc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2339) — Квантовать аналоговый сигнал в диапазоне `[-1,1]`.
- [`audio\dsp\quantize_dac`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2340)
- [`audio\dsp\quantizercf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2341) — Создать квантователь, задав тип компандера, входной диапазон и разрядность результата.
- [`audio\dsp\quantizercf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2342) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\quantizercf_execute_adc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2343) — Преобразовать входной отсчёт в цифровые биты квантователем АЦП.
- [`audio\dsp\quantizercf_execute_dac`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2344) — Преобразовать входные биты в представление исходного отсчёта квантователем ЦАП.
- [`audio\dsp\quantizercf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2345) — Вывести свойства объекта, включая тип компандера и число битов на отсчёт, в `stdout`.
- [`audio\dsp\quantizerf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2346) — Создать квантователь, задав тип компандера, входной диапазон и разрядность результата.
- [`audio\dsp\quantizerf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2347) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\quantizerf_execute_adc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2348) — Преобразовать входной отсчёт в цифровые биты квантователем АЦП.
- [`audio\dsp\quantizerf_execute_dac`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2349) — Преобразовать входные биты в представление исходного отсчёта квантователем ЦАП.
- [`audio\dsp\quantizerf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2350) — Вывести свойства объекта, включая тип компандера и число битов на отсчёт, в `stdout`.

<a id="purpose-utilities"></a>
## Параметры, память и диагностика

- [`audio\dsp\liquid_aligned_alloc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1606) — Выделить выровненную память переносимым способом.
- [`audio\dsp\liquid_aligned_free`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1607)
- [`audio\dsp\liquid_build_info_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1618)
- [`audio\dsp\liquid_error_config_fl`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1630) — Сообщить об ошибке конфигурации объекта.
- [`audio\dsp\liquid_error_fl`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1631)
- [`audio\dsp\liquid_error_info`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1632)
- [`audio\dsp\liquid_get_cpuinfo`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1665) — Определить поддерживаемые системой расширения набора инструкций.
- [`audio\dsp\liquid_getopt_str2crc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1667)
- [`audio\dsp\liquid_getopt_str2fec`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1668)
- [`audio\dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1669)
- [`audio\dsp\liquid_getopt_str2mod`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1670)
- [`audio\dsp\liquid_getopt_str2window`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1671)
- [`audio\dsp\liquid_keywords_subset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1680) — Проверить наличие всех запрошенных ключевых слов.
- [`audio\dsp\liquid_libversion`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1685)
- [`audio\dsp\liquid_libversion_number`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1686)
- [`audio\dsp\liquid_malloc_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1725) — Выделить память и скопировать данные из исходного участка.
- [`audio\dsp\liquid_print_bitstring`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1741) — Вывести строку битов в `stdout`.
- [`audio\dsp\liquid_print_crc_schemes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1742) — Вывести краткий список доступных схем CRC.
- [`audio\dsp\liquid_print_fec_schemes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1743) — Вывести краткий список доступных схем FEC.
- [`audio\dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1744) — Вывести краткий список доступных схем модуляции.
- [`audio\dsp\liquid_print_windows`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1745) — Вывести краткий список доступных оконных функций.
- [`audio\dsp\liquid_runtime_detect`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1758) — Выбрать лучший доступный режим аппаратного ускорения во время работы.
- [`audio\dsp\liquid_runtime_supported`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1759) — Определить поддерживаемые системой расширения набора инструкций.
- [`audio\dsp\liquid_tic`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1764)
- [`audio\dsp\liquid_timer_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1765) — Создать и запустить таймер.
- [`audio\dsp\liquid_timer_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1766)
- [`audio\dsp\liquid_timer_tic`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1767)
- [`audio\dsp\liquid_timer_toc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1768) — Получить время в секундах после последнего `tic`.
- [`audio\dsp\liquid_toc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1769)

<a id="example-capi_39a0f53f6dcd0327"></a>
### Пример: `audio\dsp\liquid_libversion_number`

Чтение номера версии в формате major<<16 | minor<<8 | patch.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_acoustic_liquid_dsp\capi_39a0f53f6dcd0327(request := activeRequest)
```

В проверке примера ожидается: `67587`.

[Пример и проверка результата](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx)

[Все группы операторов](../operators.ru.md)
