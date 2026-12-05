# Обработка сигналов

Обработка сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Потоковая обработка работает с последовательностью отсчётов. Объект фильтра, синхронизатора или генератора хранит состояние между вызовами; подготовка, обработка блоков, сброс и освобождение образуют его обычный цикл работы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Осцилляторы и генерация сигналов](audio-dsp--oscillators.ru.md) | 145 |
| [Усиление и автоматическая регулировка](audio-dsp--gain.ru.md) | 81 |
| [Фильтры — 1](audio-dsp--filters-01.ru.md) | 300 |
| [Фильтры — 2](audio-dsp--filters-02.ru.md) | 215 |
| [Изменение частоты дискретизации](audio-dsp--resampling.ru.md) | 217 |
| [Спектральные преобразования](audio-dsp--transforms.ru.md) | 154 |
| [Векторные и матричные вычисления](audio-dsp--vector-math.ru.md) | 260 |
| [Числовые и специальные функции](audio-dsp--numeric.ru.md) | 56 |
| [Модуляция и демодуляция](audio-dsp--modulation.ru.md) | 178 |
| [Кадры и пакетная передача](audio-dsp--framing.ru.md) | 194 |
| [Кодирование и контроль ошибок](audio-dsp--coding.ru.md) | 62 |
| [Синхронизация и оценка канала](audio-dsp--synchronization.ru.md) | 255 |
| [Буферы и задержки](audio-dsp--buffers.ru.md) | 82 |
| [Поиск оптимума и генетические алгоритмы](audio-dsp--optimization.ru.md) | 54 |

## Содержание

- [Последовательности и корреляция](#purpose-sequences)
- [Оконные функции](#purpose-windows)
- [Квантование и преобразование отсчётов](#purpose-quantization)
- [Параметры, память и диагностика](#purpose-utilities)

<a id="purpose-sequences"></a>
## Последовательности и корреляция

Известные последовательности используют как тестовый сигнал или опорный шаблон. Корреляция оценивает сходство и сдвиг между последовательностями.

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_bs`, `_bs1`, `_bs2`, `_bs3`, `_ms` | Битовые последовательности и генератор m-последовательности; операции сравнения читают обе последовательности. |
| `_m`, `_g`, `_a` | Разрядность регистра, порождающий полином и его начальное состояние. |
| `_x`, `_n`, `_window_size`, `_delay` | Входные отсчёты/их число, размер окна корреляции и задержка в отсчётах. |
| `_rxx` | Место для вычисленного значения автокорреляции. |
| `_i`, `_v`, `_bit`, `num_bits` | Индекс бита, записываемое значение либо число битов, генерируемых за шаг. |

- [`audio\dsp\autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20937) — Создать автокоррелятор с заданными длиной окна и задержкой.
- [`audio\dsp\autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15569) — Удалить автокоррелятор и освободить внутреннюю память.
- [`audio\dsp\autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9038) — Вычислить один отсчёт автокорреляции.
- [`audio\dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9263) — Вычислить автокорреляцию блока отсчётов; входной и выходной массивы могут совпадать.
- [`audio\dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L15574)
- [`audio\dsp\autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L15579) — Вывести параметры автокоррелятора в `stdout`.
- [`audio\dsp\autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19828) — Добавить отсчёт в автокоррелятор.
- [`audio\dsp\autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15584) — Сбросить внутреннее состояние автокоррелятора.
- [`audio\dsp\autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L9911) — Записать блок отсчётов в автокоррелятор.
- [`audio\dsp\autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20942) — Создать автокоррелятор с заданными длиной окна и задержкой.
- [`audio\dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15589) — Удалить автокоррелятор и освободить внутреннюю память.
- [`audio\dsp\autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L7997) — Вычислить один отсчёт автокорреляции.
- [`audio\dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8667) — Вычислить автокорреляцию блока отсчётов; входной и выходной массивы могут совпадать.
- [`audio\dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L15594)
- [`audio\dsp\autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L15599) — Вывести параметры автокоррелятора в `stdout`.
- [`audio\dsp\autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6479) — Добавить отсчёт в автокоррелятор.
- [`audio\dsp\autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15604) — Сбросить внутреннее состояние автокоррелятора.
- [`audio\dsp\autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L8918) — Записать блок отсчётов в автокоррелятор.
- [`audio\dsp\bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L14989) — Подсчитать единицы в двоичной последовательности.
- [`audio\dsp\bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L15037) — Выполнить двоичное сложение двух битовых последовательностей.
- [`audio\dsp\bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L14994)
- [`audio\dsp\bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L15025) — Вычислить корреляцию двух двоичных последовательностей.
- [`audio\dsp\bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L21019) — Создать двоичную последовательность заданной длины в битах.
- [`audio\dsp\bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L14979) — Создать две последовательности дополняющих кодов; длина должна быть степенью двойки не меньше `8`.
- [`audio\dsp\bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L14999) — Освободить память двоичной последовательности.
- [`audio\dsp\bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L15004) — Получить длину двоичной последовательности в битах.
- [`audio\dsp\bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L10058) — Получить значение бита двоичной последовательности по индексу.
- [`audio\dsp\bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L7688) — Инициализировать последовательность внешним массивом.
- [`audio\dsp\bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L15053) — Инициализировать двоичную последовательность по m-последовательности.
- [`audio\dsp\bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L15042) — Выполнить двоичное умножение двух битовых последовательностей.
- [`audio\dsp\bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L15009) — Вывести последовательность на экран.
- [`audio\dsp\bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L10047) — Добавить бит в конец двоичной последовательности.
- [`audio\dsp\bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L15014) — Обнулить двоичную последовательность.
- [`audio\dsp\msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L15183) — Продвинуть m-последовательность в сдвиговом регистре и вернуть выходной бит.
- [`audio\dsp\msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L20055) — Скопировать объект m-последовательности максимальной длины.
- [`audio\dsp\msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L20624) — Создать m-последовательность максимальной длины со сдвиговым регистром на `_m` битов.
- [`audio\dsp\msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20607) — Создать последовательность максимальной длины с параметрами по умолчанию.
- [`audio\dsp\msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L20404) — Создать m-последовательность максимальной длины по порождающему полиному.
- [`audio\dsp\msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15143) — Удалить m-последовательность и освободить всю внутреннюю память.
- [`audio\dsp\msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L10101) — Продвинуть сдвиговый регистр на `_bps` битов и вернуть собранный из них псевдослучайный символ.
- [`audio\dsp\msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L20409) — Измерить период порождающего полинома.
- [`audio\dsp\msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L15188) — Получить порождающий полином `g`.
- [`audio\dsp\msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L15193) — Получить длину порождающего полинома `g` — `m`.
- [`audio\dsp\msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L15198) — Получить длину последовательности `n = 2^m - 1`.
- [`audio\dsp\msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L15203) — Получить внутреннее состояние последовательности.
- [`audio\dsp\msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L15208) — Измерить период сдвигового регистра; при подходящем полиноме он равен `2^m - 1`.
- [`audio\dsp\msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L15148) — Вывести внутреннее состояние последовательности на экран.
- [`audio\dsp\msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L15213) — Вернуть сдвиговый регистр m-последовательности в исходное состояние, обычно `1`.
- [`audio\dsp\msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L10090) — Задать внутреннее состояние последовательности.

<a id="purpose-windows"></a>
## Оконные функции

Оконная функция задаёт вес отсчёта внутри конечного блока. Перед спектральным анализом эти веса умножаются на отсчёты выбранного окна.

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_i`, `_wlen` | Индекс отсчёта окна и полная длина окна в отсчётах. |
| `_beta`, `_as`, `_t`, `_dt`, `_arg`, `_type` | Параметры выбранного окна: форма, подавление в dB или дробное смещение; `_type` выбирает семейство окна. |
| `_v`, `_n` | Для объекта `window` — добавляемые отсчёты и их число; чтение возвращает текущий непрерывный участок окна. |

- [`audio\dsp\blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L20441)
- [`audio\dsp\blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L20446)
- [`audio\dsp\flattop`](../../docs/core_catalog/bindings/audio.lm2#L20451)
- [`audio\dsp\hann`](../../docs/core_catalog/bindings/audio.lm2#L20461)
- [`audio\dsp\kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14408)
- [`audio\dsp\kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L4712)
- [`audio\dsp\kbd`](../../docs/core_catalog/bindings/audio.lm2#L14295)
- [`audio\dsp\kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L13740)
- [`audio\dsp\liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L20466)
- [`audio\dsp\liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L20471) — Окно Blackman–Harris седьмого порядка.
- [`audio\dsp\liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L20476)
- [`audio\dsp\liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L20486)
- [`audio\dsp\liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L14300)
- [`audio\dsp\liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L14305) — Вычислить один отсчёт производного окна Kaiser–Bessel.
- [`audio\dsp\liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L13745) — Вычислить полное производное окно Kaiser–Bessel.
- [`audio\dsp\liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L20515)
- [`audio\dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L20520)
- [`audio\dsp\liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L10815) — Вычислить оконную функцию заданного типа.
- [`audio\dsp\windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19614) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20741) — Создать оконный буфер фиксированной длины.
- [`audio\dsp\windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L19619) — Вывести данные оконного буфера с дополнительными сведениями в `stdout`.
- [`audio\dsp\windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19624) — Удалить оконный буфер и освободить всю внутреннюю память.
- [`audio\dsp\windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L10583) — Получить отсчёт окна по индексу и сохранить его в `_v`.
- [`audio\dsp\windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L19629) — Вывести данные оконного буфера в `stdout`.
- [`audio\dsp\windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19812) — Добавить отсчёт справа в окно, вытеснив самый старый отсчёт слева.
- [`audio\dsp\windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L9115) — Получить указатель на выровненный внутренний массив окна.
- [`audio\dsp\windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10222) — Пересоздать оконный буфер с новой длиной.
- [`audio\dsp\windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19634) — Обнулить оконный буфер.
- [`audio\dsp\windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9889) — Записать массив отсчётов в окно, эквивалентно последовательному добавлению каждого отсчёта.
- [`audio\dsp\windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19639) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L20746) — Создать оконный буфер фиксированной длины.
- [`audio\dsp\windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L19644) — Вывести данные оконного буфера с дополнительными сведениями в `stdout`.
- [`audio\dsp\windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19649) — Удалить оконный буфер и освободить всю внутреннюю память.
- [`audio\dsp\windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L10479) — Получить отсчёт окна по индексу и сохранить его в `_v`.
- [`audio\dsp\windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L19654) — Вывести данные оконного буфера в `stdout`.
- [`audio\dsp\windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L6452) — Добавить отсчёт справа в окно, вытеснив самый старый отсчёт слева.
- [`audio\dsp\windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L8130) — Получить указатель на выровненный внутренний массив окна.
- [`audio\dsp\windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10227) — Пересоздать оконный буфер с новой длиной.
- [`audio\dsp\windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19659) — Обнулить оконный буфер.
- [`audio\dsp\windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L8896) — Записать массив отсчётов в окно, эквивалентно последовательному добавлению каждого отсчёта.

<a id="purpose-quantization"></a>
## Квантование и преобразование отсчётов

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ctype`, `_num_bits` | Вид compander и число битов одного квантованного отсчёта. |
| `_x`, `_s` | В `execute_adc` `_x` — входной отсчёт, `_s` — выходной код; в `execute_dac` направление обратное. |
| `_data`, `_audio`, `_audio_sample`, `_bit` | Данные/аудиоотсчёт или бит для указанного преобразования квантованного сигнала. |

- [`audio\dsp\cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L13589) — Создать объект CVSD для кодирования и декодирования аудиосигнала.
- [`audio\dsp\cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L9998) — Декодировать входной бит в один отсчёт и вернуть его значение.
- [`audio\dsp\cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L10022) — Декодировать восемь отсчётов за вызов.
- [`audio\dsp\cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15899) — Удалить объект CVSD и освободить всю внутреннюю память.
- [`audio\dsp\cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L5672) — Закодировать один отсчёт одним битом.
- [`audio\dsp\cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L8436) — Закодировать восемь отсчётов за вызов.
- [`audio\dsp\cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L15904) — Вывести параметры CVSD в `stdout`.
- [`audio\dsp\quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L5171) — Квантовать аналоговый сигнал в диапазоне `[-1,1]`.
- [`audio\dsp\quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L20926)
- [`audio\dsp\quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L6997) — Создать квантователь, задав тип компандера, входной диапазон и разрядность результата.
- [`audio\dsp\quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18474) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L7642) — Преобразовать входной отсчёт в цифровые биты квантователем АЦП.
- [`audio\dsp\quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L10624) — Преобразовать входные биты в представление исходного отсчёта квантователем ЦАП.
- [`audio\dsp\quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L18479) — Вывести свойства объекта, включая тип компандера и число битов на отсчёт, в `stdout`.
- [`audio\dsp\quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L7002) — Создать квантователь, задав тип компандера, входной диапазон и разрядность результата.
- [`audio\dsp\quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18484) — Удалить объект и освободить всю внутреннюю память.
- [`audio\dsp\quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L6761) — Преобразовать входной отсчёт в цифровые биты квантователем АЦП.
- [`audio\dsp\quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L10503) — Преобразовать входные биты в представление исходного отсчёта квантователем ЦАП.
- [`audio\dsp\quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L18489) — Вывести свойства объекта, включая тип компандера и число битов на отсчёт, в `stdout`.

<a id="purpose-utilities"></a>
## Параметры, память и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_str`, `_type`, `_impl` | Текстовое имя для выбора типа или реализации операции. |
| `_size`, `_alignment`, `_p` | Размер выделяемой памяти в байтах, выравнивание и освобождаемый указатель. |
| `_code`, `_file`, `_line`, `_format`, `varargs` | Код диагностики, исходная позиция и формат сообщения с аргументами. |

- [`audio\dsp\liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L20253) — Выделить выровненную память переносимым способом.
- [`audio\dsp\liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L20124)
- [`audio\dsp\liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L14882)
- [`audio\dsp\liquid_error_config_fl`](../../docs/core_catalog/bindings/audio.lm2#L10911) — Сообщить об ошибке конфигурации объекта.
- [`audio\dsp\liquid_error_fl`](../../docs/core_catalog/bindings/audio.lm2#L5239)
- [`audio\dsp\liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L15098)
- [`audio\dsp\liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L15108) — Определить поддерживаемые системой расширения набора инструкций.
- [`audio\dsp\liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L20179)
- [`audio\dsp\liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L20184)
- [`audio\dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L20189)
- [`audio\dsp\liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L20194)
- [`audio\dsp\liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L20199)
- [`audio\dsp\liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L20094) — Проверить наличие всех запрошенных ключевых слов.
- [`audio\dsp\liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L14892)
- [`audio\dsp\liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L14897)
- [`audio\dsp\liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L11874) — Выделить память и скопировать данные из исходного участка.
- [`audio\dsp\liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L20998) — Вывести строку битов в `stdout`.
- [`audio\dsp\liquid_print_crc_schemes`](../../docs/core_catalog/bindings/audio.lm2#L14907) — Вывести краткий список доступных схем CRC.
- [`audio\dsp\liquid_print_fec_schemes`](../../docs/core_catalog/bindings/audio.lm2#L14912) — Вывести краткий список доступных схем FEC.
- [`audio\dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/bindings/audio.lm2#L14917) — Вывести краткий список доступных схем модуляции.
- [`audio\dsp\liquid_print_windows`](../../docs/core_catalog/bindings/audio.lm2#L14922) — Вывести краткий список доступных оконных функций.
- [`audio\dsp\liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L20114) — Выбрать лучший доступный режим аппаратного ускорения во время работы.
- [`audio\dsp\liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L17594) — Определить поддерживаемые системой расширения набора инструкций.
- [`audio\dsp\liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L14927)
- [`audio\dsp\liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L5065) — Создать и запустить таймер.
- [`audio\dsp\liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17599)
- [`audio\dsp\liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L17604)
- [`audio\dsp\liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L17609) — Получить время в секундах после последнего `tic`.
- [`audio\dsp\liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L17614)

<a id="example-capi_39a0f53f6dcd0327"></a>
### Пример: `audio\dsp\liquid_libversion_number`

Чтение номера версии в формате major<<16 | minor<<8 | patch.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\dsp\liquid_dsp\prepared\liquid_libversion_number(request := activeRequest)
```

В проверке примера ожидается: `67587`.

[Пример на LMX](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx#L59)


[Все группы операторов](../operators.ru.md)
