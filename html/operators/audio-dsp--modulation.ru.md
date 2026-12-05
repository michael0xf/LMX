# Модуляция и демодуляция

Модуляция и демодуляция — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

Модулятор переводит символы в отсчёты сигнала, демодулятор оценивает символы по принятым отсчётам. Выберите схему и её параметры при создании объекта; отдельные методы возвращают жёсткое решение или мягкую информацию для декодера.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-modulation"></a>
## Модуляция и демодуляция

Преобразование символов в сигнал и восстановление символов из принятого сигнала.


<a id="family-dsp-amp"></a>
### Амплитудная модуляция

- `audio\dsp\ampmodem_create`
- `audio\dsp\ampmodem_demodulate` — Демодулировать один отсчёт.
- `audio\dsp\ampmodem_demodulate_block` — Демодулировать блок отсчётов.
- `audio\dsp\ampmodem_destroy`
- `audio\dsp\ampmodem_get_delay_demod` — Получить задержку демодуляции.
- `audio\dsp\ampmodem_get_delay_mod` — Получить задержку модуляции.
- `audio\dsp\ampmodem_modulate` — Модулировать один отсчёт.
- `audio\dsp\ampmodem_modulate_block` — Модулировать блок отсчётов.
- `audio\dsp\ampmodem_print` — Вывести внутренние данные амплитудного модема.
- `audio\dsp\ampmodem_reset` — Сбросить состояние амплитудного модема.


<a id="family-dsp-cpfsk"></a>
### Частотная модуляция с непрерывной фазой

- `audio\dsp\cpfskdem_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\cpfskdem_create`
- `audio\dsp\cpfskdem_create_gmsk` — Создать демодулятор гауссовской манипуляции с минимальным сдвигом GMSK.
- `audio\dsp\cpfskdem_create_msk` — Создать демодулятор манипуляции с минимальным сдвигом MSK.
- `audio\dsp\cpfskdem_demodulate` — Демодулировать массив отсчётов при точной временной синхронизации.
- `audio\dsp\cpfskdem_destroy` — Удалить демодулятор и освободить всю внутреннюю память.
- `audio\dsp\cpfskdem_get_beta` — Получить параметр ширины полосы демодулятора.
- `audio\dsp\cpfskdem_get_bits_per_symbol` — Получить число битов на символ демодулятора.
- `audio\dsp\cpfskdem_get_delay` — Получить задержку передачи демодулятора в символах.
- `audio\dsp\cpfskdem_get_modulation_index` — Получить индекс модуляции демодулятора.
- `audio\dsp\cpfskdem_get_samples_per_symbol` — Получить число отсчётов на символ демодулятора.
- `audio\dsp\cpfskdem_get_type` — Получить тип фильтра демодулятора.
- `audio\dsp\cpfskdem_print` — Вывести внутренние данные демодулятора.
- `audio\dsp\cpfskdem_reset` — Сбросить внутреннее состояние объекта.
- `audio\dsp\cpfskmod_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\cpfskmod_create` — Создать частотный модулятор CPFSK.
- `audio\dsp\cpfskmod_create_gmsk` — Создать модулятор гауссовской манипуляции с минимальным сдвигом GMSK.
- `audio\dsp\cpfskmod_create_msk` — Создать модулятор манипуляции с минимальным сдвигом MSK.
- `audio\dsp\cpfskmod_destroy` — Удалить модулятор и освободить всю выделенную память.
- `audio\dsp\cpfskmod_get_beta` — Получить параметр ширины полосы модулятора.
- `audio\dsp\cpfskmod_get_bits_per_symbol` — Получить число битов на символ модулятора.
- `audio\dsp\cpfskmod_get_delay` — Получить задержку фильтра модулятора в символах.
- `audio\dsp\cpfskmod_get_modulation_index` — Получить индекс модуляции модулятора.
- `audio\dsp\cpfskmod_get_samples_per_symbol` — Получить число отсчётов на символ модулятора.
- `audio\dsp\cpfskmod_get_type` — Получить тип фильтра модулятора.
- `audio\dsp\cpfskmod_modulate` — Модулировать символ в последовательность отсчётов с учётом текущего состояния внутреннего фильтра.
- `audio\dsp\cpfskmod_print` — Вывести состояние модулятора в `stdout`.
- `audio\dsp\cpfskmod_reset` — Сбросить внутреннее состояние модулятора.


<a id="family-dsp-freq"></a>
### Частотная модуляция

- `audio\dsp\freqdem_create` — Создать частотный демодулятор `freqdem`.
- `audio\dsp\freqdem_demodulate` — Демодулировать комплексный входной отсчёт в вещественный.
- `audio\dsp\freqdem_demodulate_block` — Демодулировать блок отсчётов.
- `audio\dsp\freqdem_destroy`
- `audio\dsp\freqdem_print` — Вывести внутренние данные частотного демодулятора.
- `audio\dsp\freqdem_reset` — Сбросить внутреннее состояние объекта.
- `audio\dsp\freqmod_create` — Создать частотный модулятор с заданным коэффициентом модуляции.
- `audio\dsp\freqmod_destroy` — Удалить частотный модулятор и освободить всю внутреннюю память.
- `audio\dsp\freqmod_modulate` — Модулировать один отсчёт в один комплексный базовый отсчёт.
- `audio\dsp\freqmod_modulate_block` — Модулировать блок отсчётов.
- `audio\dsp\freqmod_print` — Вывести внутренние данные частотного модулятора в `stdout`.
- `audio\dsp\freqmod_reset` — Сбросить внутреннее состояние объекта.


<a id="family-dsp-fsk"></a>
### Частотная манипуляция FSK

- `audio\dsp\fskdem_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\fskdem_create` — Создать частотный демодулятор FSK.
- `audio\dsp\fskdem_demodulate` — Демодулировать символ при точной символьной синхронизации.
- `audio\dsp\fskdem_destroy`
- `audio\dsp\fskdem_get_frequency_error` — Получить частотную ошибку демодулятора.
- `audio\dsp\fskdem_get_symbol_energy` — Получить энергию выбранного символа в заданном диапазоне.
- `audio\dsp\fskdem_print` — Вывести внутренние данные FSK-демодулятора.
- `audio\dsp\fskdem_reset` — Сбросить внутреннее состояние объекта.
- `audio\dsp\fskframegen_assemble` — Собрать полезные данные кадра FSK.
- `audio\dsp\fskframegen_create` — Создать генератор кадров M-FSK.
- `audio\dsp\fskframegen_destroy` — Удалить генератор кадров FSK и освободить всю внутреннюю память.
- `audio\dsp\fskframegen_getframelen` — Получить длину собранного кадра в отсчётах.
- `audio\dsp\fskframegen_print` — Вывести внутренние данные генератора кадров FSK в `stdout`.
- `audio\dsp\fskframegen_reset` — Сбросить генератор кадров FSK.
- `audio\dsp\fskframegen_write_samples` — Записать блок отсчётов в выходной буфер.
- `audio\dsp\fskframesync_create` — Создать синхронизатор кадров M-FSK.
- `audio\dsp\fskframesync_debug_disable` — Отключить отладку синхронизатора кадров.
- `audio\dsp\fskframesync_debug_enable` — Включить отладку синхронизатора кадров.
- `audio\dsp\fskframesync_debug_export` — Выгрузить отладочные данные синхронизатора кадров в файл.
- `audio\dsp\fskframesync_destroy` — Удалить синхронизатор кадров и освободить всю внутреннюю память.
- `audio\dsp\fskframesync_execute` — Применить синхронизатор кадров к одному отсчёту.
- `audio\dsp\fskframesync_execute_block` — Применить синхронизатор кадров к блоку отсчётов.
- `audio\dsp\fskframesync_print` — Вывести сведения о синхронизаторе кадров в `stdout`.
- `audio\dsp\fskframesync_reset` — Сбросить синхронизатор кадров FSK.
- `audio\dsp\fskmod_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\fskmod_create` — Создать частотный модулятор FSK.
- `audio\dsp\fskmod_destroy`
- `audio\dsp\fskmod_modulate` — Модулировать один входной отсчёт в выходной буфер.
- `audio\dsp\fskmod_print` — Вывести внутренние данные FSK-модулятора в `stdout`.
- `audio\dsp\fskmod_reset` — Сбросить внутреннее состояние объекта.


<a id="family-dsp-gmsk"></a>
### Модуляция GMSK

- `audio\dsp\gmskdem_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\gmskdem_create`
- `audio\dsp\gmskdem_demodulate` — Демодулировать символ при точной символьной синхронизации.
- `audio\dsp\gmskdem_destroy` — Удалить демодулятор и освободить всю внутреннюю память.
- `audio\dsp\gmskdem_print` — Вывести данные демодулятора в `stdout`.
- `audio\dsp\gmskdem_reset` — Сбросить внутреннее состояние демодулятора.
- `audio\dsp\gmskdem_set_eq_bw` — Задать ширину полосы эквализации демодулятора.
- `audio\dsp\gmskframegen_assemble`
- `audio\dsp\gmskframegen_assemble_default` — Собрать стандартный кадр с заданным размером полезных данных.
- `audio\dsp\gmskframegen_create` — Создать генератор кадров GMSK с параметрами `k = 2`, `m = 3`, `BT = 0.5`.
- `audio\dsp\gmskframegen_create_set` — Создать генератор кадров GMSK с заданными параметрами.
- `audio\dsp\gmskframegen_destroy`
- `audio\dsp\gmskframegen_getframelen`
- `audio\dsp\gmskframegen_is_assembled`
- `audio\dsp\gmskframegen_print`
- `audio\dsp\gmskframegen_reset`
- `audio\dsp\gmskframegen_set_header_len`
- `audio\dsp\gmskframegen_write` — Записать отсчёты собранного кадра.
- `audio\dsp\gmskframegen_write_samples`
- `audio\dsp\gmskframesync_create` — Создать синхронизатор кадров GMSK с параметрами `k = 2`, `m = 3`, `BT = 0.5`.
- `audio\dsp\gmskframesync_create_set` — Создать синхронизатор кадров GMSK.
- `audio\dsp\gmskframesync_debug_disable`
- `audio\dsp\gmskframesync_debug_enable`
- `audio\dsp\gmskframesync_debug_print`
- `audio\dsp\gmskframesync_destroy`
- `audio\dsp\gmskframesync_execute`
- `audio\dsp\gmskframesync_get_framedatastats`
- `audio\dsp\gmskframesync_is_frame_open`
- `audio\dsp\gmskframesync_print`
- `audio\dsp\gmskframesync_reset`
- `audio\dsp\gmskframesync_reset_framedatastats`
- `audio\dsp\gmskframesync_set_header_len`
- `audio\dsp\gmskmod_copy` — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\gmskmod_create`
- `audio\dsp\gmskmod_destroy` — Удалить модулятор и освободить всю внутреннюю память.
- `audio\dsp\gmskmod_modulate` — Модулировать один отсчёт в выходной буфер.
- `audio\dsp\gmskmod_print` — Вывести данные модулятора в `stdout`.
- `audio\dsp\gmskmod_reset` — Сбросить внутреннее состояние модулятора.


<a id="family-dsp-modem"></a>
### Символьная модуляция

- `audio\dsp\liquid_modem_is_apsk`
- `audio\dsp\liquid_modem_is_ask`
- `audio\dsp\liquid_modem_is_dpsk`
- `audio\dsp\liquid_modem_is_psk` — Определить базовый тип модуляции.
- `audio\dsp\liquid_modem_is_qam`
- `audio\dsp\modem_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\modem_create` — Создать линейный модулятор-демодулятор.
- `audio\dsp\modem_create_arbitrary` — Создать линейный цифровой модем с произвольным созвездием из внешней таблицы символов.
- `audio\dsp\modem_demodulate` — Демодулировать отсчёт и оценить породивший его символ по максимуму правдоподобия.
- `audio\dsp\modem_demodulate_soft` — Демодулировать отсчёт и вернуть приближённое логарифмическое отношение правдоподобия LLR.
- `audio\dsp\modem_destroy` — Удалить модем и освободить всю выделенную память.
- `audio\dsp\modem_get_bps` — Получить число битов на символ модема.
- `audio\dsp\modem_get_demodulator_evm` — Получить модуль вектора ошибки демодулятора.
- `audio\dsp\modem_get_demodulator_phase_error` — Получить фазовую ошибку демодулятора.
- `audio\dsp\modem_get_demodulator_sample` — Получить оценку переданного отсчёта демодулятором.
- `audio\dsp\modem_get_scheme` — Получить схему модуляции модема.
- `audio\dsp\modem_modulate` — Модулировать входной символ из битов в комплексный отсчёт.
- `audio\dsp\modem_print` — Вывести состояние модема в `stdout`.
- `audio\dsp\modem_recreate` — Пересоздать схему модуляции, перевыделив память при необходимости.
- `audio\dsp\modem_reset` — Сбросить внутреннее состояние модема; это влияет на схемы с сохраняемым состоянием, например `LIQUID_MODEM_DPSK4`.
- `audio\dsp\modemcf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\modemcf_create` — Создать линейный модулятор-демодулятор.
- `audio\dsp\modemcf_create_arbitrary` — Создать линейный цифровой модем с произвольным созвездием из внешней таблицы символов.
- `audio\dsp\modemcf_demodulate` — Демодулировать отсчёт и оценить породивший его символ по максимуму правдоподобия.
- `audio\dsp\modemcf_demodulate_soft` — Демодулировать отсчёт и вернуть приближённое логарифмическое отношение правдоподобия LLR.
- `audio\dsp\modemcf_destroy` — Удалить модем и освободить всю выделенную память.
- `audio\dsp\modemcf_get_bps` — Получить число битов на символ модема.
- `audio\dsp\modemcf_get_demodulator_evm` — Получить модуль вектора ошибки демодулятора.
- `audio\dsp\modemcf_get_demodulator_phase_error` — Получить фазовую ошибку демодулятора.
- `audio\dsp\modemcf_get_demodulator_sample` — Получить оценку переданного отсчёта демодулятором.
- `audio\dsp\modemcf_get_scheme` — Получить схему модуляции модема.
- `audio\dsp\modemcf_modulate` — Модулировать входной символ из битов в комплексный отсчёт.
- `audio\dsp\modemcf_print` — Вывести состояние модема в `stdout`.
- `audio\dsp\modemcf_recreate` — Пересоздать схему модуляции, перевыделив память при необходимости.
- `audio\dsp\modemcf_reset` — Сбросить внутреннее состояние модема; это влияет на схемы с сохраняемым состоянием, например `LIQUID_MODEM_DPSK4`.


<a id="family-dsp-detector"></a>
### Обнаружение и синхронизация последовательности

- `audio\dsp\qdetector_cccf_create_cpfsk` — Создать детектор по последовательности CP-FSK с одним битом на символ.
- `audio\dsp\qdetector_cccf_create_gmsk` — Создать детектор по последовательности символов GMSK.
- `audio\dsp\qdsync_cccf_create_cpfsk` — Создать детектор по последовательности символов CP-FSK.


<a id="family-dsp-packet"></a>
### Пакеты и кодирование полезных данных

- `audio\dsp\qpacketmodem_configure` — Настроить объект заданными параметрами.
- `audio\dsp\qpacketmodem_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\qpacketmodem_create`
- `audio\dsp\qpacketmodem_decode`
- `audio\dsp\qpacketmodem_decode_bits` — Декодировать пакет из демодулированных битов кадра с мягким решением.
- `audio\dsp\qpacketmodem_decode_soft`
- `audio\dsp\qpacketmodem_decode_soft_payload` — Декодировать пакет целиком после получения всего кадра.
- `audio\dsp\qpacketmodem_decode_soft_sym` — Декодировать символ по модулированным отсчётам кадра и вернуть признак получения всех символов.
- `audio\dsp\qpacketmodem_decode_syms` — Декодировать пакет из индексов символов кадра с жёстким решением.
- `audio\dsp\qpacketmodem_destroy` — Удалить объект и освободить всю выделенную память.
- `audio\dsp\qpacketmodem_encode` — Закодировать и модулировать пакет в отсчёты кадра.
- `audio\dsp\qpacketmodem_encode_syms` — Закодировать пакет в немодулированные индексы символов кадра.
- `audio\dsp\qpacketmodem_get_crc` — Получить схему проверки целостности, например `LIQUID_CRC_32`.
- `audio\dsp\qpacketmodem_get_demodulator_evm` — Получить модуль вектора ошибки демодулятора после приёма кадра.
- `audio\dsp\qpacketmodem_get_demodulator_phase_error` — Получить мгновенную фазовую ошибку демодулятора в радианах.
- `audio\dsp\qpacketmodem_get_fec0` — Получить внутреннюю схему коррекции ошибок, например `LIQUID_GOLAY_2412`.
- `audio\dsp\qpacketmodem_get_fec1` — Получить внешнюю схему коррекции ошибок, например `LIQUID_GOLAY_2412`.
- `audio\dsp\qpacketmodem_get_frame_len` — Получить длину закодированного кадра в символах.
- `audio\dsp\qpacketmodem_get_modscheme` — Получить схему модуляции, например `LIQUID_MODEM_QPSK`.
- `audio\dsp\qpacketmodem_get_payload_len` — Получить длину исходных или декодированных полезных данных в байтах.
- `audio\dsp\qpacketmodem_print` — Вывести состояние модема в `stdout`.
- `audio\dsp\qpacketmodem_reset` — Сбросить внутреннее состояние модема.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
