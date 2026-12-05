# Кадры и пакетная передача

Кадры и пакетная передача — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Генератор кадра объединяет заголовок, полезные данные и параметры защиты в сигнал. Синхронизатор принимает поток отсчётов, обнаруживает кадр и передаёт декодированные данные вместе с результатами проверки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4636) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-framing"></a>
## Кадры и пакетная передача

Построение и распознавание кадров и пакетов передачи.


<a id="family-dsp-packet"></a>
### Пакеты и кодирование полезных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_p`, `_pkt`, `_packet`, `_msg`, `_msg_dec`, `_dec_msg_len` | Packetizer, кодированный пакет и исходные/декодированные байты; `_dec_msg_len` — длина полезных данных. |
| `_crc`, `_fec0`, `_fec1` | Вид CRC и два уровня кодирования с исправлением ошибок. |
| `_callback`, `_userdata` | Callback завершённого кадра и пользовательские данные. |
| `_bps`, `_k`, `_m` | Битов на символ, отсчётов на символ и задержка фильтра в символах. |

- [`audio\dsp\bpacketgen_create`](../../docs/core_catalog/bindings/audio.lm2#L14555)
- [`audio\dsp\bpacketgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15609) — Удалить генератор двоичных пакетов и освободить всю внутреннюю память.
- [`audio\dsp\bpacketgen_encode`](../../docs/core_catalog/bindings/audio.lm2#L8516) — Закодировать исходное сообщение в пакет для передачи.
- [`audio\dsp\bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/audio.lm2#L15614)
- [`audio\dsp\bpacketgen_print`](../../docs/core_catalog/bindings/audio.lm2#L15619) — Вывести внутренние данные генератора двоичных пакетов в `stdout`.
- [`audio\dsp\bpacketgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10847) — Пересоздать генератор двоичных пакетов на основе существующего объекта.
- [`audio\dsp\bpacketsync_create`](../../docs/core_catalog/bindings/audio.lm2#L13887) — Создать `bpacketsync` для восстановления данных генератора `bpacketgen`.
- [`audio\dsp\bpacketsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15624) — Удалить синхронизатор двоичных пакетов и освободить всю внутреннюю память.
- [`audio\dsp\bpacketsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L8832) — Синхронизировать массив входных байтов.
- [`audio\dsp\bpacketsync_execute_bit`](../../docs/core_catalog/bindings/audio.lm2#L9993) — Обрабатывать по одному биту.
- [`audio\dsp\bpacketsync_execute_byte`](../../docs/core_catalog/bindings/audio.lm2#L10009) — Синхронизировать один входной байт.
- [`audio\dsp\bpacketsync_execute_sym`](../../docs/core_catalog/bindings/audio.lm2#L10035) — Синхронизировать один входной символ.
- [`audio\dsp\bpacketsync_print`](../../docs/core_catalog/bindings/audio.lm2#L15629) — Вывести внутренние данные синхронизатора двоичных пакетов в `stdout`.
- [`audio\dsp\bpacketsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L15634) — Сбросить внутреннее состояние синхронизатора двоичных пакетов.
- [`audio\dsp\packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L13822) — Вычислить число декодированных байтов перед формированием пакета.
- [`audio\dsp\packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L13835) — Вычислить число закодированных байтов после формирования пакета.
- [`audio\dsp\packetizer_copy`](../../docs/core_catalog/bindings/audio.lm2#L15238) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\packetizer_create`](../../docs/core_catalog/bindings/audio.lm2#L13809)
- [`audio\dsp\packetizer_decode`](../../docs/core_catalog/bindings/audio.lm2#L8419) — Декодировать входное сообщение пакетизатором и вернуть результат проверки данных.
- [`audio\dsp\packetizer_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L8424) — Декодировать входное сообщение пакетизатором и вернуть результат проверки данных.
- [`audio\dsp\packetizer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15243)
- [`audio\dsp\packetizer_encode`](../../docs/core_catalog/bindings/audio.lm2#L8407) — Закодировать входное сообщение пакетизатором.
- [`audio\dsp\packetizer_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L15248) — Получить выбранную схему проверки целостности.
- [`audio\dsp\packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L15253) — Получить длину декодированного сообщения.
- [`audio\dsp\packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L15258) — Получить длину закодированного сообщения.
- [`audio\dsp\packetizer_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L15263) — Получить выбранную внутреннюю схему коррекции ошибок.
- [`audio\dsp\packetizer_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L15268) — Получить выбранную внешнюю схему коррекции ошибок.
- [`audio\dsp\packetizer_print`](../../docs/core_catalog/bindings/audio.lm2#L15273) — Вывести внутренние данные пакетизатора.
- [`audio\dsp\packetizer_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10376)


<a id="family-dsp-frame"></a>
### Формирование и приём кадров

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_header`, `_payload`, `_payload_len` | Заголовок, полезные байты и их длина при сборке кадра. |
| `_props`, `_soft`, `_threshold` | Настройки формата кадра, режим мягких решений и порог обнаружения. |
| `_x`, `_buf`, `_buffer`, `_n`, `_len`, `_buf_len`, `_buffer_len` | Входные/выходные отсчёты и длина блока; генератор пишет кадр в сигнал, синхронизатор читает сигнал. |
| `_callback`, `_userdata`, `_context` | Callback обнаруженного кадра и передаваемые ему пользовательские данные. |
| `_stats`, `_filename` | Статистика декодирования и имя файла для диагностического вывода. |

- [`audio\dsp\dsssframe64gen_copy`](../../docs/core_catalog/bindings/audio.lm2#L20045)
- [`audio\dsp\dsssframe64gen_create`](../../docs/core_catalog/bindings/audio.lm2#L14832)
- [`audio\dsp\dsssframe64gen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16004)
- [`audio\dsp\dsssframe64gen_execute`](../../docs/core_catalog/bindings/audio.lm2#L8253)
- [`audio\dsp\dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L16009) — Получить длину собранного кадра в отсчётах.
- [`audio\dsp\dsssframe64gen_print`](../../docs/core_catalog/bindings/audio.lm2#L16014) — Вывести внутренние данные генератора кадров DSSS.
- [`audio\dsp\dsssframe64sync_copy`](../../docs/core_catalog/bindings/audio.lm2#L20050)
- [`audio\dsp\dsssframe64sync_create`](../../docs/core_catalog/bindings/audio.lm2#L5576)
- [`audio\dsp\dsssframe64sync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16019)
- [`audio\dsp\dsssframe64sync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9771)
- [`audio\dsp\dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16024) — Получить статистику данных кадров.
- [`audio\dsp\dsssframe64sync_get_range`](../../docs/core_catalog/bindings/audio.lm2#L16029) — Получить диапазон поиска смещения несущей в радианах на отсчёт.
- [`audio\dsp\dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L16034)
- [`audio\dsp\dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L16039)
- [`audio\dsp\dsssframe64sync_print`](../../docs/core_catalog/bindings/audio.lm2#L16044)
- [`audio\dsp\dsssframe64sync_reset`](../../docs/core_catalog/bindings/audio.lm2#L16049)
- [`audio\dsp\dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16054) — Сбросить статистику данных кадров.
- [`audio\dsp\dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L7238)
- [`audio\dsp\dsssframe64sync_set_context`](../../docs/core_catalog/bindings/audio.lm2#L7774)
- [`audio\dsp\dsssframe64sync_set_range`](../../docs/core_catalog/bindings/audio.lm2#L5883) — Задать диапазон поиска смещения несущей.
- [`audio\dsp\dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6416)
- [`audio\dsp\dsssframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8310) — Собрать кадр из массива данных.
- [`audio\dsp\dsssframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L20134)
- [`audio\dsp\dsssframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16059)
- [`audio\dsp\dsssframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L16064)
- [`audio\dsp\dsssframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L7905)
- [`audio\dsp\dsssframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L16069)
- [`audio\dsp\dsssframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L16074)
- [`audio\dsp\dsssframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10166)
- [`audio\dsp\dsssframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7910)
- [`audio\dsp\dsssframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L7915)
- [`audio\dsp\dsssframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9823)
- [`audio\dsp\dsssframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L5581)
- [`audio\dsp\dsssframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L16079)
- [`audio\dsp\dsssframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L16084)
- [`audio\dsp\dsssframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7801)
- [`audio\dsp\dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L7072)
- [`audio\dsp\dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L7077)
- [`audio\dsp\dsssframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16089)
- [`audio\dsp\dsssframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9916)
- [`audio\dsp\dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16094)
- [`audio\dsp\dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L16099)
- [`audio\dsp\dsssframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L16104)
- [`audio\dsp\dsssframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L16109)
- [`audio\dsp\dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16114)
- [`audio\dsp\dsssframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10171)
- [`audio\dsp\dsssframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7920)
- [`audio\dsp\flexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8315) — Собрать кадр из массива данных.
- [`audio\dsp\flexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L20139)
- [`audio\dsp\flexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16894)
- [`audio\dsp\flexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L16899) — Получить длину собранного кадра в отсчётах.
- [`audio\dsp\flexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L7925)
- [`audio\dsp\flexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L16904)
- [`audio\dsp\flexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L16909) — Вывести внутренние данные генератора гибких кадров.
- [`audio\dsp\flexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L16914) — Сбросить внутреннее состояние генератора гибких кадров.
- [`audio\dsp\flexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10176) — Задать длину пользовательской части заголовка.
- [`audio\dsp\flexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7930) — Задать свойства раздела заголовка.
- [`audio\dsp\flexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L7935)
- [`audio\dsp\flexframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9828) — Записывать кадр по два отсчёта; вернуть `1` при завершении кадра, иначе `0`.
- [`audio\dsp\flexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L20104)
- [`audio\dsp\flexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L5586)
- [`audio\dsp\flexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L16919)
- [`audio\dsp\flexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L16924)
- [`audio\dsp\flexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7806) — Выгрузить отладочные данные в указанный файл.
- [`audio\dsp\flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L7082) — Включить или выключить мягкое декодирование заголовка.
- [`audio\dsp\flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L7087) — Включить или выключить мягкое декодирование полезных данных.
- [`audio\dsp\flexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16929)
- [`audio\dsp\flexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9951) — Пропустить отсчёты через синхронизатор кадров.
- [`audio\dsp\flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16934) — Получить статистику данных кадров.
- [`audio\dsp\flexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L16939) — Проверить, обнаружен ли кадр.
- [`audio\dsp\flexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L16944) — Вывести внутренние свойства синхронизатора кадров.
- [`audio\dsp\flexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L16949) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16954) — Сбросить статистику данных кадров.
- [`audio\dsp\flexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10181) — Изменить длину пользовательской области заголовка.
- [`audio\dsp\flexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7940) — Задать свойства раздела заголовка.
- [`audio\dsp\framedatastats_print`](../../docs/core_catalog/bindings/audio.lm2#L20154)
- [`audio\dsp\framedatastats_reset`](../../docs/core_catalog/bindings/audio.lm2#L20159)
- [`audio\dsp\framegen64_copy`](../../docs/core_catalog/bindings/audio.lm2#L16959) — Скопировать генератор кадров.
- [`audio\dsp\framegen64_create`](../../docs/core_catalog/bindings/audio.lm2#L14837)
- [`audio\dsp\framegen64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16964) — Удалить генератор кадров и освободить всю внутреннюю память.
- [`audio\dsp\framegen64_execute`](../../docs/core_catalog/bindings/audio.lm2#L8266) — Сформировать кадр из заданных заголовка и полезных данных.
- [`audio\dsp\framegen64_print`](../../docs/core_catalog/bindings/audio.lm2#L16969) — Вывести внутренние свойства генератора кадров.
- [`audio\dsp\framesync64_copy`](../../docs/core_catalog/bindings/audio.lm2#L16974) — Скопировать синхронизатор кадров.
- [`audio\dsp\framesync64_create`](../../docs/core_catalog/bindings/audio.lm2#L5591)
- [`audio\dsp\framesync64_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L16979)
- [`audio\dsp\framesync64_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L16984)
- [`audio\dsp\framesync64_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7811)
- [`audio\dsp\framesync64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16989) — Удалить синхронизатор кадров и освободить всю внутреннюю память.
- [`audio\dsp\framesync64_execute`](../../docs/core_catalog/bindings/audio.lm2#L9956) — Пропустить отсчёты через синхронизатор кадров.
- [`audio\dsp\framesync64_get_filename`](../../docs/core_catalog/bindings/audio.lm2#L16994) — Получить имя последнего записанного файла.
- [`audio\dsp\framesync64_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16999) — Получить статистику данных кадров.
- [`audio\dsp\framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/audio.lm2#L17004) — Получить число выгруженных файлов.
- [`audio\dsp\framesync64_get_prefix`](../../docs/core_catalog/bindings/audio.lm2#L17009) — Получить префикс имён отладочных файлов.
- [`audio\dsp\framesync64_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17014) — Получить порог обнаружения кадра.
- [`audio\dsp\framesync64_print`](../../docs/core_catalog/bindings/audio.lm2#L17019) — Вывести внутренние свойства синхронизатора кадров.
- [`audio\dsp\framesync64_reset`](../../docs/core_catalog/bindings/audio.lm2#L17024) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L17029) — Сбросить статистику данных кадров.
- [`audio\dsp\framesync64_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L7243) — Задать callback.
- [`audio\dsp\framesync64_set_prefix`](../../docs/core_catalog/bindings/audio.lm2#L7894) — Задать префикс отладочных файлов; по умолчанию `framesync64`.
- [`audio\dsp\framesync64_set_range`](../../docs/core_catalog/bindings/audio.lm2#L6184) — Задать диапазон обнаружения смещения частоты несущей.
- [`audio\dsp\framesync64_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6421) — Задать порог обнаружения кадра.
- [`audio\dsp\framesync64_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L8104) — Задать поле пользовательских данных.
- [`audio\dsp\framesyncstats_init_default`](../../docs/core_catalog/bindings/audio.lm2#L20164) — Инициализировать статистику синхронизации кадров значениями по умолчанию.
- [`audio\dsp\framesyncstats_print`](../../docs/core_catalog/bindings/audio.lm2#L20169)


<a id="family-dsp-ofdm"></a>
### Кадры OFDM

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_M`, `_p` | Число поднесущих OFDM и массив из `_M` назначений поднесущих: null, pilot или data. |
| `_cp_len`, `_taper_len` | Длина циклического префикса и сглаживаемого края в отсчётах. |
| `_header`, `_payload`, `_payload_len`, `_props`, `_fgprops` | Заголовок, полезные байты и их длина, настройки кодирования/формата кадра. |
| `_x`, `_y`, `_buf`, `_n`, `_len` | Буферы комплексных отсчётов; длина одного символа учитывает `_M + _cp_len`. |
| `_callback`, `_userdata`, `_cfo` | Callback приёма с пользовательскими данными; `_cfo` задаёт поправку несущей. |

- [`audio\dsp\ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8325) — Собрать кадр из массива данных; вместо `NULL` использовать случайные данные.
- [`audio\dsp\ofdmflexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L14793) — Создать генератор кадров OFDM с гибким форматом.
- [`audio\dsp\ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17989)
- [`audio\dsp\ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L17994) — Получить длину кадра в символах.
- [`audio\dsp\ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L7945) — Получить свойства генератора кадров.
- [`audio\dsp\ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L17999)
- [`audio\dsp\ofdmflexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L18004) — Вывести параметры и свойства объекта.
- [`audio\dsp\ofdmflexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L18009) — Сбросить внутреннее состояние генератора гибких кадров OFDM.
- [`audio\dsp\ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10196) — Задать пользовательскую длину заголовка.
- [`audio\dsp\ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7950) — Задать пользовательские свойства заголовка.
- [`audio\dsp\ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L7955) — Задать свойства генератора кадров.
- [`audio\dsp\ofdmflexframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L9796) — Записать отсчёты собранного кадра.
- [`audio\dsp\ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L20144)
- [`audio\dsp\ofdmflexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14773) — Создать синхронизатор гибких кадров OFDM.
- [`audio\dsp\ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L18014) — Отключить отладку синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L18019) — Включить отладку синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7826) — Выгрузить отладочные данные в файл.
- [`audio\dsp\ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L7092) — Декодировать заголовок с мягким решением.
- [`audio\dsp\ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L7097) — Декодировать полезные данные с мягким решением.
- [`audio\dsp\ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18024)
- [`audio\dsp\ofdmflexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9966) — Пропустить блок отсчётов через синхронизатор кадров.
- [`audio\dsp\ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L18029) — Получить оценку смещения несущей принятого сигнала.
- [`audio\dsp\ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L18034) — Получить статистику данных кадров.
- [`audio\dsp\ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L18039) — Получить показатель мощности принятого сигнала.
- [`audio\dsp\ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L18044)
- [`audio\dsp\ofdmflexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L18049) — Вывести параметры и свойства объекта.
- [`audio\dsp\ofdmflexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L18054) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L18059) — Сбросить статистику данных кадров.
- [`audio\dsp\ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L7248) — Задать пользовательский callback.
- [`audio\dsp\ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L5746) — Задать оценку смещения несущей принятого сигнала.
- [`audio\dsp\ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10201) — Задать пользовательскую длину заголовка.
- [`audio\dsp\ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7960) — Задать пользовательские свойства заголовка.
- [`audio\dsp\ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L8109) — Задать поле пользовательских данных.
- [`audio\dsp\ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/audio.lm2#L13943) — Инициализировать распределение поднесущих по умолчанию.
- [`audio\dsp\ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/audio.lm2#L13674) — Инициализировать распределение поднесущих по умолчанию.
- [`audio\dsp\ofdmframe_print_sctype`](../../docs/core_catalog/bindings/audio.lm2#L11311) — Вывести распределение поднесущих на экран.
- [`audio\dsp\ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/audio.lm2#L11685) — Проверить распределение поднесущих, подсчитав нулевые, пилотные и информационные поднесущие.
- [`audio\dsp\ofdmframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L14726) — Создать генератор кадров OFDM.
- [`audio\dsp\ofdmframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18064) — Удалить генератор кадров OFDM.
- [`audio\dsp\ofdmframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L18069) — Вывести данные генератора кадров OFDM в `stdout`.
- [`audio\dsp\ofdmframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L18074)
- [`audio\dsp\ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/audio.lm2#L9234) — Записать первый символ S0.
- [`audio\dsp\ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/audio.lm2#L9239) — Записать второй символ S0 в выходной буфер.
- [`audio\dsp\ofdmframegen_write_S1`](../../docs/core_catalog/bindings/audio.lm2#L9244) — Записать символ S1 в выходной буфер.
- [`audio\dsp\ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/audio.lm2#L9686) — Записать символ данных в выходной буфер.
- [`audio\dsp\ofdmframegen_writetail`](../../docs/core_catalog/bindings/audio.lm2#L9152) — Записать завершающую часть в выходной буфер.
- [`audio\dsp\ofdmframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14778) — Создать синхронизатор кадров OFDM.
- [`audio\dsp\ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L18079)
- [`audio\dsp\ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L18084)
- [`audio\dsp\ofdmframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7831) — Выгрузить отладочные данные в указанный файл.
- [`audio\dsp\ofdmframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18089) — Удалить синхронизатор кадров OFDM и освободить всю внутреннюю память.
- [`audio\dsp\ofdmframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9971) — Обработать отсчёт буфера: обнаружить преамбулу, выполнить синхронизацию и связанные действия.
- [`audio\dsp\ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L18094) — Получить текущую оценку смещения несущей.
- [`audio\dsp\ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L18099) — Получить показатель мощности принятого сигнала RSSI.
- [`audio\dsp\ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L18104)
- [`audio\dsp\ofdmframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L18109) — Вывести данные синхронизатора кадров OFDM в `stdout`.
- [`audio\dsp\ofdmframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L18114) — Сбросить синхронизатор кадров OFDM.
- [`audio\dsp\ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L5751) — Задать оценку смещения несущей.


<a id="family-dsp-pilot"></a>
### Пилотные символы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload_len`, `_pilot_spacing` | Число полезных символов и расстояние между вставляемыми pilot-символами. |

- [`audio\dsp\qpilot_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L20889) — Получить длину кадра по длине полезных данных и интервалу пилотных символов.
- [`audio\dsp\qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L18369) — Получить длину кадра в символах, включая пилотные символы.
- [`audio\dsp\qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L18404) — Получить длину кадра в символах, включая пилотные символы.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
