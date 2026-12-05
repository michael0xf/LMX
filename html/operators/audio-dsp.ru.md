# Обработка сигналов

Обработка сигналов — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md)

Группа: `audio\dsp`.

Потоковая обработка работает с последовательностью отсчётов. Объект фильтра, синхронизатора или генератора хранит состояние между вызовами; подготовка, обработка блоков, сброс и освобождение образуют его обычный цикл работы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- `audio\dsp\autocorr_cccf_create` — Создать автокоррелятор с заданными длиной окна и задержкой.
- `audio\dsp\autocorr_cccf_destroy` — Удалить автокоррелятор и освободить внутреннюю память.
- `audio\dsp\autocorr_cccf_execute` — Вычислить один отсчёт автокорреляции.
- `audio\dsp\autocorr_cccf_execute_block` — Вычислить автокорреляцию блока отсчётов; входной и выходной массивы могут совпадать.
- `audio\dsp\autocorr_cccf_get_energy`
- `audio\dsp\autocorr_cccf_print` — Вывести параметры автокоррелятора в `stdout`.
- `audio\dsp\autocorr_cccf_push` — Добавить отсчёт в автокоррелятор.
- `audio\dsp\autocorr_cccf_reset` — Сбросить внутреннее состояние автокоррелятора.
- `audio\dsp\autocorr_cccf_write` — Записать блок отсчётов в автокоррелятор.
- `audio\dsp\autocorr_rrrf_create` — Создать автокоррелятор с заданными длиной окна и задержкой.
- `audio\dsp\autocorr_rrrf_destroy` — Удалить автокоррелятор и освободить внутреннюю память.
- `audio\dsp\autocorr_rrrf_execute` — Вычислить один отсчёт автокорреляции.
- `audio\dsp\autocorr_rrrf_execute_block` — Вычислить автокорреляцию блока отсчётов; входной и выходной массивы могут совпадать.
- `audio\dsp\autocorr_rrrf_get_energy`
- `audio\dsp\autocorr_rrrf_print` — Вывести параметры автокоррелятора в `stdout`.
- `audio\dsp\autocorr_rrrf_push` — Добавить отсчёт в автокоррелятор.
- `audio\dsp\autocorr_rrrf_reset` — Сбросить внутреннее состояние автокоррелятора.
- `audio\dsp\autocorr_rrrf_write` — Записать блок отсчётов в автокоррелятор.
- `audio\dsp\bsequence_accumulate` — Подсчитать единицы в двоичной последовательности.
- `audio\dsp\bsequence_add` — Выполнить двоичное сложение двух битовых последовательностей.
- `audio\dsp\bsequence_circshift`
- `audio\dsp\bsequence_correlate` — Вычислить корреляцию двух двоичных последовательностей.
- `audio\dsp\bsequence_create` — Создать двоичную последовательность заданной длины в битах.
- `audio\dsp\bsequence_create_ccodes` — Создать две последовательности дополняющих кодов; длина должна быть степенью двойки не меньше `8`.
- `audio\dsp\bsequence_destroy` — Освободить память двоичной последовательности.
- `audio\dsp\bsequence_get_length` — Получить длину двоичной последовательности в битах.
- `audio\dsp\bsequence_index` — Получить значение бита двоичной последовательности по индексу.
- `audio\dsp\bsequence_init` — Инициализировать последовательность внешним массивом.
- `audio\dsp\bsequence_init_msequence` — Инициализировать двоичную последовательность по m-последовательности.
- `audio\dsp\bsequence_mul` — Выполнить двоичное умножение двух битовых последовательностей.
- `audio\dsp\bsequence_print` — Вывести последовательность на экран.
- `audio\dsp\bsequence_push` — Добавить бит в конец двоичной последовательности.
- `audio\dsp\bsequence_reset` — Обнулить двоичную последовательность.
- `audio\dsp\msequence_advance` — Продвинуть m-последовательность в сдвиговом регистре и вернуть выходной бит.
- `audio\dsp\msequence_copy` — Скопировать объект m-последовательности максимальной длины.
- `audio\dsp\msequence_create` — Создать m-последовательность максимальной длины со сдвиговым регистром на `_m` битов.
- `audio\dsp\msequence_create_default` — Создать последовательность максимальной длины с параметрами по умолчанию.
- `audio\dsp\msequence_create_genpoly` — Создать m-последовательность максимальной длины по порождающему полиному.
- `audio\dsp\msequence_destroy` — Удалить m-последовательность и освободить всю внутреннюю память.
- `audio\dsp\msequence_generate_symbol` — Продвинуть сдвиговый регистр на `_bps` битов и вернуть собранный из них псевдослучайный символ.
- `audio\dsp\msequence_genpoly_period` — Измерить период порождающего полинома.
- `audio\dsp\msequence_get_genpoly` — Получить порождающий полином `g`.
- `audio\dsp\msequence_get_genpoly_length` — Получить длину порождающего полинома `g` — `m`.
- `audio\dsp\msequence_get_length` — Получить длину последовательности `n = 2^m - 1`.
- `audio\dsp\msequence_get_state` — Получить внутреннее состояние последовательности.
- `audio\dsp\msequence_measure_period` — Измерить период сдвигового регистра; при подходящем полиноме он равен `2^m - 1`.
- `audio\dsp\msequence_print` — Вывести внутреннее состояние последовательности на экран.
- `audio\dsp\msequence_reset` — Вернуть сдвиговый регистр m-последовательности в исходное состояние, обычно `1`.
- `audio\dsp\msequence_set_state` — Задать внутреннее состояние последовательности.

<a id="purpose-windows"></a>
## Оконные функции

Оконная функция задаёт вес отсчёта внутри конечного блока. Перед спектральным анализом эти веса умножаются на отсчёты выбранного окна.

- `audio\dsp\blackmanharris`
- `audio\dsp\blackmanharris7`
- `audio\dsp\flattop`
- `audio\dsp\hann`
- `audio\dsp\kaiser`
- `audio\dsp\kaiser_beta_As`
- `audio\dsp\kbd`
- `audio\dsp\kbd_window`
- `audio\dsp\liquid_blackmanharris`
- `audio\dsp\liquid_blackmanharris7` — Окно Blackman–Harris седьмого порядка.
- `audio\dsp\liquid_flattop`
- `audio\dsp\liquid_hann`
- `audio\dsp\liquid_kaiser`
- `audio\dsp\liquid_kbd` — Вычислить один отсчёт производного окна Kaiser–Bessel.
- `audio\dsp\liquid_kbd_window` — Вычислить полное производное окно Kaiser–Bessel.
- `audio\dsp\liquid_rcostaper_window`
- `audio\dsp\liquid_rcostaper_windowf`
- `audio\dsp\liquid_windowf` — Вычислить оконную функцию заданного типа.
- `audio\dsp\windowcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\windowcf_create` — Создать оконный буфер фиксированной длины.
- `audio\dsp\windowcf_debug_print` — Вывести данные оконного буфера с дополнительными сведениями в `stdout`.
- `audio\dsp\windowcf_destroy` — Удалить оконный буфер и освободить всю внутреннюю память.
- `audio\dsp\windowcf_index` — Получить отсчёт окна по индексу и сохранить его в `_v`.
- `audio\dsp\windowcf_print` — Вывести данные оконного буфера в `stdout`.
- `audio\dsp\windowcf_push` — Добавить отсчёт справа в окно, вытеснив самый старый отсчёт слева.
- `audio\dsp\windowcf_read` — Получить указатель на выровненный внутренний массив окна.
- `audio\dsp\windowcf_recreate` — Пересоздать оконный буфер с новой длиной.
- `audio\dsp\windowcf_reset` — Обнулить оконный буфер.
- `audio\dsp\windowcf_write` — Записать массив отсчётов в окно, эквивалентно последовательному добавлению каждого отсчёта.
- `audio\dsp\windowf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\windowf_create` — Создать оконный буфер фиксированной длины.
- `audio\dsp\windowf_debug_print` — Вывести данные оконного буфера с дополнительными сведениями в `stdout`.
- `audio\dsp\windowf_destroy` — Удалить оконный буфер и освободить всю внутреннюю память.
- `audio\dsp\windowf_index` — Получить отсчёт окна по индексу и сохранить его в `_v`.
- `audio\dsp\windowf_print` — Вывести данные оконного буфера в `stdout`.
- `audio\dsp\windowf_push` — Добавить отсчёт справа в окно, вытеснив самый старый отсчёт слева.
- `audio\dsp\windowf_read` — Получить указатель на выровненный внутренний массив окна.
- `audio\dsp\windowf_recreate` — Пересоздать оконный буфер с новой длиной.
- `audio\dsp\windowf_reset` — Обнулить оконный буфер.
- `audio\dsp\windowf_write` — Записать массив отсчётов в окно, эквивалентно последовательному добавлению каждого отсчёта.

<a id="purpose-quantization"></a>
## Квантование и преобразование отсчётов

- `audio\dsp\cvsd_create` — Создать объект CVSD для кодирования и декодирования аудиосигнала.
- `audio\dsp\cvsd_decode` — Декодировать входной бит в один отсчёт и вернуть его значение.
- `audio\dsp\cvsd_decode8` — Декодировать восемь отсчётов за вызов.
- `audio\dsp\cvsd_destroy` — Удалить объект CVSD и освободить всю внутреннюю память.
- `audio\dsp\cvsd_encode` — Закодировать один отсчёт одним битом.
- `audio\dsp\cvsd_encode8` — Закодировать восемь отсчётов за вызов.
- `audio\dsp\cvsd_print` — Вывести параметры CVSD в `stdout`.
- `audio\dsp\quantize_adc` — Квантовать аналоговый сигнал в диапазоне `[-1,1]`.
- `audio\dsp\quantize_dac`
- `audio\dsp\quantizercf_create` — Создать квантователь, задав тип компандера, входной диапазон и разрядность результата.
- `audio\dsp\quantizercf_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\quantizercf_execute_adc` — Преобразовать входной отсчёт в цифровые биты квантователем АЦП.
- `audio\dsp\quantizercf_execute_dac` — Преобразовать входные биты в представление исходного отсчёта квантователем ЦАП.
- `audio\dsp\quantizercf_print` — Вывести свойства объекта, включая тип компандера и число битов на отсчёт, в `stdout`.
- `audio\dsp\quantizerf_create` — Создать квантователь, задав тип компандера, входной диапазон и разрядность результата.
- `audio\dsp\quantizerf_destroy` — Удалить объект и освободить всю внутреннюю память.
- `audio\dsp\quantizerf_execute_adc` — Преобразовать входной отсчёт в цифровые биты квантователем АЦП.
- `audio\dsp\quantizerf_execute_dac` — Преобразовать входные биты в представление исходного отсчёта квантователем ЦАП.
- `audio\dsp\quantizerf_print` — Вывести свойства объекта, включая тип компандера и число битов на отсчёт, в `stdout`.

<a id="purpose-utilities"></a>
## Параметры, память и диагностика

- `audio\dsp\liquid_aligned_alloc` — Выделить выровненную память переносимым способом.
- `audio\dsp\liquid_aligned_free`
- `audio\dsp\liquid_build_info_print`
- `audio\dsp\liquid_error_config_fl` — Сообщить об ошибке конфигурации объекта.
- `audio\dsp\liquid_error_fl`
- `audio\dsp\liquid_error_info`
- `audio\dsp\liquid_get_cpuinfo` — Определить поддерживаемые системой расширения набора инструкций.
- `audio\dsp\liquid_getopt_str2crc`
- `audio\dsp\liquid_getopt_str2fec`
- `audio\dsp\liquid_getopt_str2firfilt`
- `audio\dsp\liquid_getopt_str2mod`
- `audio\dsp\liquid_getopt_str2window`
- `audio\dsp\liquid_keywords_subset` — Проверить наличие всех запрошенных ключевых слов.
- `audio\dsp\liquid_libversion`
- `audio\dsp\liquid_libversion_number`
- `audio\dsp\liquid_malloc_copy` — Выделить память и скопировать данные из исходного участка.
- `audio\dsp\liquid_print_bitstring` — Вывести строку битов в `stdout`.
- `audio\dsp\liquid_print_crc_schemes` — Вывести краткий список доступных схем CRC.
- `audio\dsp\liquid_print_fec_schemes` — Вывести краткий список доступных схем FEC.
- `audio\dsp\liquid_print_modulation_schemes` — Вывести краткий список доступных схем модуляции.
- `audio\dsp\liquid_print_windows` — Вывести краткий список доступных оконных функций.
- `audio\dsp\liquid_runtime_detect` — Выбрать лучший доступный режим аппаратного ускорения во время работы.
- `audio\dsp\liquid_runtime_supported` — Определить поддерживаемые системой расширения набора инструкций.
- `audio\dsp\liquid_tic`
- `audio\dsp\liquid_timer_create` — Создать и запустить таймер.
- `audio\dsp\liquid_timer_destroy`
- `audio\dsp\liquid_timer_tic`
- `audio\dsp\liquid_timer_toc` — Получить время в секундах после последнего `tic`.
- `audio\dsp\liquid_toc`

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

[Пример на LMX](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx#L58)


[Все группы операторов](../operators.ru.md)
