# Модуляция и демодуляция

Модуляция и демодуляция — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Модулятор переводит символы в отсчёты сигнала, демодулятор оценивает символы по принятым отсчётам. Выберите схему и её параметры при создании объекта; отдельные методы возвращают жёсткое решение или мягкую информацию для декодера.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-modulation"></a>
## Модуляция и демодуляция

Преобразование символов в сигнал и восстановление символов из принятого сигнала.


<a id="family-dsp-amp"></a>
### Амплитудная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_mod_index`, `_type`, `_suppressed_carrier` | Глубина и вид AM, признак подавленной несущей. |
| `_x`, `_y`, `_m`, `_r`, `_s`, `_n` | Вещественное сообщение и комплексный радиосигнал; modulate преобразует сообщение в сигнал, demodulate — обратно. Блочная форма обрабатывает `_n` отсчётов. |

- [`audio\dsp\ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L5111)
- [`audio\dsp\ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L7676) — Демодулировать один отсчёт.
- [`audio\dsp\ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L9420) — Демодулировать блок отсчётов.
- [`audio\dsp\ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15484)
- [`audio\dsp\ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L15489) — Получить задержку демодуляции.
- [`audio\dsp\ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L15494) — Получить задержку модуляции.
- [`audio\dsp\ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L6950) — Модулировать один отсчёт.
- [`audio\dsp\ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L8791) — Модулировать блок отсчётов.
- [`audio\dsp\ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L15499) — Вывести внутренние данные амплитудного модема.
- [`audio\dsp\ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L15504) — Сбросить состояние амплитудного модема.


<a id="family-dsp-cpfsk"></a>
### Частотная модуляция с непрерывной фазой

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_bps`, `_h`, `_k`, `_m`, `_beta`, `_type`, `_BT` | Битов на символ, индекс CPFSK, отсчётов на символ, задержка фильтра в символах, roll-off/форма импульса; `_BT` — bandwidth–time для MSK. |
| `_s`, `_y` | Номер символа и буфер из `_k` отсчётов: модулятор записывает буфер, демодулятор читает его. |

- [`audio\dsp\cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L15799) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L13790)
- [`audio\dsp\cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L14339) — Создать демодулятор гауссовской манипуляции с минимальным сдвигом GMSK.
- [`audio\dsp\cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L20592) — Создать демодулятор манипуляции с минимальным сдвигом MSK.
- [`audio\dsp\cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9179) — Демодулировать массив отсчётов при точной временной синхронизации.
- [`audio\dsp\cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15804) — Удалить демодулятор и освободить всю внутреннюю память.
- [`audio\dsp\cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L15809) — Получить параметр ширины полосы демодулятора.
- [`audio\dsp\cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L15814) — Получить число битов на символ демодулятора.
- [`audio\dsp\cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L15819) — Получить задержку передачи демодулятора в символах.
- [`audio\dsp\cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L15824) — Получить индекс модуляции демодулятора.
- [`audio\dsp\cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L15829) — Получить число отсчётов на символ демодулятора.
- [`audio\dsp\cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L15834) — Получить тип фильтра демодулятора.
- [`audio\dsp\cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L15839) — Вывести внутренние данные демодулятора.
- [`audio\dsp\cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L15844) — Сбросить внутреннее состояние объекта.
- [`audio\dsp\cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L15849) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L13795) — Создать частотный модулятор CPFSK.
- [`audio\dsp\cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L14344) — Создать модулятор гауссовской манипуляции с минимальным сдвигом GMSK.
- [`audio\dsp\cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L20597) — Создать модулятор манипуляции с минимальным сдвигом MSK.
- [`audio\dsp\cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15854) — Удалить модулятор и освободить всю выделенную память.
- [`audio\dsp\cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L15859) — Получить параметр ширины полосы модулятора.
- [`audio\dsp\cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L15864) — Получить число битов на символ модулятора.
- [`audio\dsp\cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L15869) — Получить задержку фильтра модулятора в символах.
- [`audio\dsp\cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L15874) — Получить индекс модуляции модулятора.
- [`audio\dsp\cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L15879) — Получить число отсчётов на символ модулятора.
- [`audio\dsp\cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L15884) — Получить тип фильтра модулятора.
- [`audio\dsp\cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10636) — Модулировать символ в последовательность отсчётов с учётом текущего состояния внутреннего фильтра.
- [`audio\dsp\cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L15889) — Вывести состояние модулятора в `stdout`.
- [`audio\dsp\cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L15894) — Сбросить внутреннее состояние модулятора.


<a id="family-dsp-freq"></a>
### Частотная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_kf` | Коэффициент частотной девиации FM. |
| `_m`, `_s`, `_r`, `_n` | Вещественное сообщение и комплексный сигнал; направление зависит от modulate/demodulate, блок содержит `_n` отсчётов. |

- [`audio\dsp\freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L4733) — Создать частотный демодулятор `freqdem`.
- [`audio\dsp\freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L7608) — Демодулировать комплексный входной отсчёт в вещественный.
- [`audio\dsp\freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L9425) — Демодулировать блок отсчётов.
- [`audio\dsp\freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17034)
- [`audio\dsp\freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L17039) — Вывести внутренние данные частотного демодулятора.
- [`audio\dsp\freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L17044) — Сбросить внутреннее состояние объекта.
- [`audio\dsp\freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L4738) — Создать частотный модулятор с заданным коэффициентом модуляции.
- [`audio\dsp\freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17049) — Удалить частотный модулятор и освободить всю внутреннюю память.
- [`audio\dsp\freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L6938) — Модулировать один отсчёт в один комплексный базовый отсчёт.
- [`audio\dsp\freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L8796) — Модулировать блок отсчётов.
- [`audio\dsp\freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L17054) — Вывести внутренние данные частотного модулятора в `stdout`.
- [`audio\dsp\freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L17059) — Сбросить внутреннее состояние объекта.


<a id="family-dsp-fsk"></a>
### Частотная манипуляция FSK

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_k`, `_bandwidth` | Битов на FSK-символ, отсчётов на символ и полоса относительно частоты дискретизации. |
| `_s`, `_buf`, `_buf_len` | Номер символа, буфер отсчётов и его длина; модуляция записывает сигнал, демодуляция читает его. |
| `_header`, `_payload`, `_payload_len` | Байты заголовка, полезные данные и их длина в байтах для кадра. |
| `_callback`, `_userdata` | Callback приёма кадра и пользовательские данные. |

- [`audio\dsp\fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L17064) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L14371) — Создать частотный демодулятор FSK.
- [`audio\dsp\fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9001) — Демодулировать символ при точной символьной синхронизации.
- [`audio\dsp\fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17069)
- [`audio\dsp\fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L17074) — Получить частотную ошибку демодулятора.
- [`audio\dsp\fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L10766) — Получить энергию выбранного символа в заданном диапазоне.
- [`audio\dsp\fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L17079) — Вывести внутренние данные FSK-демодулятора.
- [`audio\dsp\fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L17084) — Сбросить внутреннее состояние объекта.
- [`audio\dsp\fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8320) — Собрать полезные данные кадра FSK.
- [`audio\dsp\fskframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L14842) — Создать генератор кадров M-FSK.
- [`audio\dsp\fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17089) — Удалить генератор кадров FSK и освободить всю внутреннюю память.
- [`audio\dsp\fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L17094) — Получить длину собранного кадра в отсчётах.
- [`audio\dsp\fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L17099) — Вывести внутренние данные генератора кадров FSK в `stdout`.
- [`audio\dsp\fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L17104) — Сбросить генератор кадров FSK.
- [`audio\dsp\fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9776) — Записать блок отсчётов в выходной буфер.
- [`audio\dsp\fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L5596) — Создать синхронизатор кадров M-FSK.
- [`audio\dsp\fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L17109) — Отключить отладку синхронизатора кадров.
- [`audio\dsp\fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L17114) — Включить отладку синхронизатора кадров.
- [`audio\dsp\fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L7816) — Выгрузить отладочные данные синхронизатора кадров в файл.
- [`audio\dsp\fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17119) — Удалить синхронизатор кадров и освободить всю внутреннюю память.
- [`audio\dsp\fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19878) — Применить синхронизатор кадров к одному отсчёту.
- [`audio\dsp\fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9781) — Применить синхронизатор кадров к блоку отсчётов.
- [`audio\dsp\fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L17124) — Вывести сведения о синхронизаторе кадров в `stdout`.
- [`audio\dsp\fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L17129) — Сбросить синхронизатор кадров FSK.
- [`audio\dsp\fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L17134) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L14376) — Создать частотный модулятор FSK.
- [`audio\dsp\fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17139)
- [`audio\dsp\fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10612) — Модулировать один входной отсчёт в выходной буфер.
- [`audio\dsp\fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L17144) — Вывести внутренние данные FSK-модулятора в `stdout`.
- [`audio\dsp\fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L17149) — Сбросить внутреннее состояние объекта.


<a id="family-dsp-gmsk"></a>
### Модуляция GMSK

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_k`, `_m`, `_BT` | Отсчётов на символ, задержка фильтра в символах и bandwidth–time Gaussian-фильтра. |
| `_sym`, `_y`, `_buf`, `_len`, `_buf_len`, `_x` | Символ/отсчёты и длина обрабатываемого блока; передающая сторона записывает сигнал, принимающая читает его. |
| `_header`, `_payload`, `_payload_len`, `_check`, `_fec0`, `_fec1` | Заголовок, полезные байты, их длина, проверка целостности и два уровня FEC. |
| `_callback`, `_userdata` | Callback принятого кадра и пользовательские данные. |

- [`audio\dsp\gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L17169) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L14349)
- [`audio\dsp\gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9557) — Демодулировать символ при точной символьной синхронизации.
- [`audio\dsp\gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17174) — Удалить демодулятор и освободить всю внутреннюю память.
- [`audio\dsp\gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L17179) — Вывести данные демодулятора в `stdout`.
- [`audio\dsp\gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L17184) — Сбросить внутреннее состояние демодулятора.
- [`audio\dsp\gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L5720) — Задать ширину полосы эквализации демодулятора.
- [`audio\dsp\gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8355)
- [`audio\dsp\gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L10274) — Собрать стандартный кадр с заданным размером полезных данных.
- [`audio\dsp\gmskframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L14847) — Создать генератор кадров GMSK с параметрами `k = 2`, `m = 3`, `BT = 0.5`.
- [`audio\dsp\gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L14354) — Создать генератор кадров GMSK с заданными параметрами.
- [`audio\dsp\gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17189)
- [`audio\dsp\gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L17194)
- [`audio\dsp\gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L17199)
- [`audio\dsp\gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L17204)
- [`audio\dsp\gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L17209)
- [`audio\dsp\gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10186)
- [`audio\dsp\gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L9786) — Записать отсчёты собранного кадра.
- [`audio\dsp\gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9006)
- [`audio\dsp\gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L5601) — Создать синхронизатор кадров GMSK с параметрами `k = 2`, `m = 3`, `BT = 0.5`.
- [`audio\dsp\gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L14521) — Создать синхронизатор кадров GMSK.
- [`audio\dsp\gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L17214)
- [`audio\dsp\gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L17219)
- [`audio\dsp\gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7821)
- [`audio\dsp\gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17224)
- [`audio\dsp\gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9961)
- [`audio\dsp\gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L17229)
- [`audio\dsp\gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L17234)
- [`audio\dsp\gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L17239)
- [`audio\dsp\gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L17244)
- [`audio\dsp\gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L17249)
- [`audio\dsp\gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10191)
- [`audio\dsp\gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L17254) — Рекурсивно скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L14359)
- [`audio\dsp\gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17259) — Удалить модулятор и освободить всю внутреннюю память.
- [`audio\dsp\gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10658) — Модулировать один отсчёт в выходной буфер.
- [`audio\dsp\gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L17264) — Вывести данные модулятора в `stdout`.
- [`audio\dsp\gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L17269) — Сбросить внутреннее состояние модулятора.


<a id="family-dsp-modem"></a>
### Символьная модуляция

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_ms`, `_scheme`, `_table`, `_M` | Схема модуляции либо таблица из `_M` комплексных точек созвездия. |
| `_s`, `_x`, `_y` | Целочисленный номер символа и комплексный отсчёт: modulate создаёт отсчёт, demodulate восстанавливает номер. |
| `_soft_bits`, `_x_hat` | Мягкие решения по битам и оценка ближайшей точки созвездия. |

- [`audio\dsp\liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L15158)
- [`audio\dsp\liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L15163)
- [`audio\dsp\liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L15168)
- [`audio\dsp\liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L15173) — Определить базовый тип модуляции.
- [`audio\dsp\liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L15178)
- [`audio\dsp\modem_copy`](../../docs/core_catalog/bindings/audio.lm2#L17619) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\modem_create`](../../docs/core_catalog/bindings/audio.lm2#L19943) — Создать линейный модулятор-демодулятор.
- [`audio\dsp\modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L12687) — Создать линейный цифровой модем с произвольным созвездием из внешней таблицы символов.
- [`audio\dsp\modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L7632) — Демодулировать отсчёт и оценить породивший его символ по максимуму правдоподобия.
- [`audio\dsp\modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L7469) — Демодулировать отсчёт и вернуть приближённое логарифмическое отношение правдоподобия LLR.
- [`audio\dsp\modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17624) — Удалить модем и освободить всю выделенную память.
- [`audio\dsp\modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L17634) — Получить число битов на символ модема.
- [`audio\dsp\modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L17639) — Получить модуль вектора ошибки демодулятора.
- [`audio\dsp\modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L17644) — Получить фазовую ошибку демодулятора.
- [`audio\dsp\modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L9163) — Получить оценку переданного отсчёта демодулятором.
- [`audio\dsp\modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L17649) — Получить схему модуляции модема.
- [`audio\dsp\modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10641) — Модулировать входной символ из битов в комплексный отсчёт.
- [`audio\dsp\modem_print`](../../docs/core_catalog/bindings/audio.lm2#L17654) — Вывести состояние модема в `stdout`.
- [`audio\dsp\modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19754) — Пересоздать схему модуляции, перевыделив память при необходимости.
- [`audio\dsp\modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L17659) — Сбросить внутреннее состояние модема; это влияет на схемы с сохраняемым состоянием, например `LIQUID_MODEM_DPSK4`.
- [`audio\dsp\modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17664) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19948) — Создать линейный модулятор-демодулятор.
- [`audio\dsp\modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L12692) — Создать линейный цифровой модем с произвольным созвездием из внешней таблицы символов.
- [`audio\dsp\modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L7637) — Демодулировать отсчёт и оценить породивший его символ по максимуму правдоподобия.
- [`audio\dsp\modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L7474) — Демодулировать отсчёт и вернуть приближённое логарифмическое отношение правдоподобия LLR.
- [`audio\dsp\modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17669) — Удалить модем и освободить всю выделенную память.
- [`audio\dsp\modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L17679) — Получить число битов на символ модема.
- [`audio\dsp\modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L17684) — Получить модуль вектора ошибки демодулятора.
- [`audio\dsp\modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L17689) — Получить фазовую ошибку демодулятора.
- [`audio\dsp\modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L9168) — Получить оценку переданного отсчёта демодулятором.
- [`audio\dsp\modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L17694) — Получить схему модуляции модема.
- [`audio\dsp\modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10646) — Модулировать входной символ из битов в комплексный отсчёт.
- [`audio\dsp\modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L17699) — Вывести состояние модема в `stdout`.
- [`audio\dsp\modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19759) — Пересоздать схему модуляции, перевыделив память при необходимости.
- [`audio\dsp\modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17704) — Сбросить внутреннее состояние модема; это влияет на схемы с сохраняемым состоянием, например `LIQUID_MODEM_DPSK4`.


<a id="family-dsp-detector"></a>
### Обнаружение и синхронизация последовательности

| Аргументы | Назначение и использование |
| --- | --- |
| `_sequence`, `_sequence_len`, `_seq`, `_seq_len` | Известная последовательность символов/отсчётов и её длина. |
| `_k`, `_m`, `_beta`, `_bps`, `_h`, `_type`, `_ftype`, `_cpfsk_type` | Параметры формирования эталона: отсчёты на символ, задержка, roll-off, разрядность и тип модуляции. |
| `_callback`, `_context` | Callback обнаружения и пользовательские данные. |

- [`audio\dsp\qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L12060) — Создать детектор по последовательности CP-FSK с одним битом на символ.
- [`audio\dsp\qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L12296) — Создать детектор по последовательности символов GMSK.
- [`audio\dsp\qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L11536) — Создать детектор по последовательности символов CP-FSK.


<a id="family-dsp-packet"></a>
### Пакеты и кодирование полезных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload`, `_payload_len` | Полезные данные и размер в байтах; encode читает их, decode восстанавливает. |
| `_frame`, `_syms`, `_bits`, `_symbol` | Кодированный кадр, массив символов или биты для выбранного этапа обработки. |
| `_check`, `_fec0`, `_fec1`, `_ms` | Проверка целостности, внутреннее/внешнее FEC и схема модуляции. |

- [`audio\dsp\qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L10392) — Настроить объект заданными параметрами.
- [`audio\dsp\qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L18299) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\qpacketmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L14937)
- [`audio\dsp\qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L9523)
- [`audio\dsp\qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L8465) — Декодировать пакет из демодулированных битов кадра с мягким решением.
- [`audio\dsp\qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L9528)
- [`audio\dsp\qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L7883) — Декодировать пакет целиком после получения всего кадра.
- [`audio\dsp\qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L19791) — Декодировать символ по модулированным отсчётам кадра и вернуть признак получения всех символов.
- [`audio\dsp\qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L8581) — Декодировать пакет из индексов символов кадра с жёстким решением.
- [`audio\dsp\qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18304) — Удалить объект и освободить всю выделенную память.
- [`audio\dsp\qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L8279) — Закодировать и модулировать пакет в отсчёты кадра.
- [`audio\dsp\qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L8557) — Закодировать пакет в немодулированные индексы символов кадра.
- [`audio\dsp\qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L18309) — Получить схему проверки целостности, например `LIQUID_CRC_32`.
- [`audio\dsp\qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L18314) — Получить модуль вектора ошибки демодулятора после приёма кадра.
- [`audio\dsp\qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L18319) — Получить мгновенную фазовую ошибку демодулятора в радианах.
- [`audio\dsp\qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L18324) — Получить внутреннюю схему коррекции ошибок, например `LIQUID_GOLAY_2412`.
- [`audio\dsp\qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L18329) — Получить внешнюю схему коррекции ошибок, например `LIQUID_GOLAY_2412`.
- [`audio\dsp\qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L18334) — Получить длину закодированного кадра в символах.
- [`audio\dsp\qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L18339) — Получить схему модуляции, например `LIQUID_MODEM_QPSK`.
- [`audio\dsp\qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L18344) — Получить длину исходных или декодированных полезных данных в байтах.
- [`audio\dsp\qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L18349) — Вывести состояние модема в `stdout`.
- [`audio\dsp\qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L18354) — Сбросить внутреннее состояние модема.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
