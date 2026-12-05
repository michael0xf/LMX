# Кадры и пакетная передача

Кадры и пакетная передача — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Генератор кадра объединяет заголовок, полезные данные и параметры защиты в сигнал. Синхронизатор принимает поток отсчётов, обнаруживает кадр и передаёт декодированные данные вместе с результатами проверки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\bpacketgen_create`](../../docs/core_catalog/bindings/audio.lm2#L46167)
- [`audio\dsp\bpacketgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46168) — Удалить генератор двоичных пакетов и освободить всю внутреннюю память.
- [`audio\dsp\bpacketgen_encode`](../../docs/core_catalog/bindings/audio.lm2#L46169) — Закодировать исходное сообщение в пакет для передачи.
- [`audio\dsp\bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/audio.lm2#L46170)
- [`audio\dsp\bpacketgen_print`](../../docs/core_catalog/bindings/audio.lm2#L46171) — Вывести внутренние данные генератора двоичных пакетов в `stdout`.
- [`audio\dsp\bpacketgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46172) — Пересоздать генератор двоичных пакетов на основе существующего объекта.
- [`audio\dsp\bpacketsync_create`](../../docs/core_catalog/bindings/audio.lm2#L46173) — Создать `bpacketsync` для восстановления данных генератора `bpacketgen`.
- [`audio\dsp\bpacketsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46174) — Удалить синхронизатор двоичных пакетов и освободить всю внутреннюю память.
- [`audio\dsp\bpacketsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46175) — Синхронизировать массив входных байтов.
- [`audio\dsp\bpacketsync_execute_bit`](../../docs/core_catalog/bindings/audio.lm2#L46176) — Обрабатывать по одному биту.
- [`audio\dsp\bpacketsync_execute_byte`](../../docs/core_catalog/bindings/audio.lm2#L46177) — Синхронизировать один входной байт.
- [`audio\dsp\bpacketsync_execute_sym`](../../docs/core_catalog/bindings/audio.lm2#L46178) — Синхронизировать один входной символ.
- [`audio\dsp\bpacketsync_print`](../../docs/core_catalog/bindings/audio.lm2#L46179) — Вывести внутренние данные синхронизатора двоичных пакетов в `stdout`.
- [`audio\dsp\bpacketsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46180) — Сбросить внутреннее состояние синхронизатора двоичных пакетов.
- [`audio\dsp\packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L47741) — Вычислить число декодированных байтов перед формированием пакета.
- [`audio\dsp\packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L47742) — Вычислить число закодированных байтов после формирования пакета.
- [`audio\dsp\packetizer_copy`](../../docs/core_catalog/bindings/audio.lm2#L47743) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\packetizer_create`](../../docs/core_catalog/bindings/audio.lm2#L47744)
- [`audio\dsp\packetizer_decode`](../../docs/core_catalog/bindings/audio.lm2#L47745) — Декодировать входное сообщение пакетизатором и вернуть результат проверки данных.
- [`audio\dsp\packetizer_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L47746) — Декодировать входное сообщение пакетизатором и вернуть результат проверки данных.
- [`audio\dsp\packetizer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47747)
- [`audio\dsp\packetizer_encode`](../../docs/core_catalog/bindings/audio.lm2#L47748) — Закодировать входное сообщение пакетизатором.
- [`audio\dsp\packetizer_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L47749) — Получить выбранную схему проверки целостности.
- [`audio\dsp\packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L47750) — Получить длину декодированного сообщения.
- [`audio\dsp\packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L47751) — Получить длину закодированного сообщения.
- [`audio\dsp\packetizer_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L47752) — Получить выбранную внутреннюю схему коррекции ошибок.
- [`audio\dsp\packetizer_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L47753) — Получить выбранную внешнюю схему коррекции ошибок.
- [`audio\dsp\packetizer_print`](../../docs/core_catalog/bindings/audio.lm2#L47754) — Вывести внутренние данные пакетизатора.
- [`audio\dsp\packetizer_recreate`](../../docs/core_catalog/bindings/audio.lm2#L47755)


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

- [`audio\dsp\dsssframe64gen_copy`](../../docs/core_catalog/bindings/audio.lm2#L46377)
- [`audio\dsp\dsssframe64gen_create`](../../docs/core_catalog/bindings/audio.lm2#L46378)
- [`audio\dsp\dsssframe64gen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46379)
- [`audio\dsp\dsssframe64gen_execute`](../../docs/core_catalog/bindings/audio.lm2#L46380)
- [`audio\dsp\dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L46381) — Получить длину собранного кадра в отсчётах.
- [`audio\dsp\dsssframe64gen_print`](../../docs/core_catalog/bindings/audio.lm2#L46382) — Вывести внутренние данные генератора кадров DSSS.
- [`audio\dsp\dsssframe64sync_copy`](../../docs/core_catalog/bindings/audio.lm2#L46383)
- [`audio\dsp\dsssframe64sync_create`](../../docs/core_catalog/bindings/audio.lm2#L46384)
- [`audio\dsp\dsssframe64sync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46385)
- [`audio\dsp\dsssframe64sync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46386)
- [`audio\dsp\dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46387) — Получить статистику данных кадров.
- [`audio\dsp\dsssframe64sync_get_range`](../../docs/core_catalog/bindings/audio.lm2#L46388) — Получить диапазон поиска смещения несущей в радианах на отсчёт.
- [`audio\dsp\dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L46389)
- [`audio\dsp\dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L46390)
- [`audio\dsp\dsssframe64sync_print`](../../docs/core_catalog/bindings/audio.lm2#L46391)
- [`audio\dsp\dsssframe64sync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46392)
- [`audio\dsp\dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46393) — Сбросить статистику данных кадров.
- [`audio\dsp\dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L46394)
- [`audio\dsp\dsssframe64sync_set_context`](../../docs/core_catalog/bindings/audio.lm2#L46395)
- [`audio\dsp\dsssframe64sync_set_range`](../../docs/core_catalog/bindings/audio.lm2#L46396) — Задать диапазон поиска смещения несущей.
- [`audio\dsp\dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L46397)
- [`audio\dsp\dsssframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L46398) — Собрать кадр из массива данных.
- [`audio\dsp\dsssframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L46399)
- [`audio\dsp\dsssframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46400)
- [`audio\dsp\dsssframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L46401)
- [`audio\dsp\dsssframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L46402)
- [`audio\dsp\dsssframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L46403)
- [`audio\dsp\dsssframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L46404)
- [`audio\dsp\dsssframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46405)
- [`audio\dsp\dsssframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L46406)
- [`audio\dsp\dsssframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L46407)
- [`audio\dsp\dsssframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L46408)
- [`audio\dsp\dsssframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L46409)
- [`audio\dsp\dsssframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L46410)
- [`audio\dsp\dsssframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L46411)
- [`audio\dsp\dsssframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L46412)
- [`audio\dsp\dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L46413)
- [`audio\dsp\dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L46414)
- [`audio\dsp\dsssframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46415)
- [`audio\dsp\dsssframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46416)
- [`audio\dsp\dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46417)
- [`audio\dsp\dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L46418)
- [`audio\dsp\dsssframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L46419)
- [`audio\dsp\dsssframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46420)
- [`audio\dsp\dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46421)
- [`audio\dsp\dsssframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46422)
- [`audio\dsp\dsssframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L46423)
- [`audio\dsp\flexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L46869) — Собрать кадр из массива данных.
- [`audio\dsp\flexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L46870)
- [`audio\dsp\flexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46871)
- [`audio\dsp\flexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L46872) — Получить длину собранного кадра в отсчётах.
- [`audio\dsp\flexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L46873)
- [`audio\dsp\flexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L46874)
- [`audio\dsp\flexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L46875) — Вывести внутренние данные генератора гибких кадров.
- [`audio\dsp\flexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L46876) — Сбросить внутреннее состояние генератора гибких кадров.
- [`audio\dsp\flexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46877) — Задать длину пользовательской части заголовка.
- [`audio\dsp\flexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L46878) — Задать свойства раздела заголовка.
- [`audio\dsp\flexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L46879)
- [`audio\dsp\flexframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L46880) — Записывать кадр по два отсчёта; вернуть `1` при завершении кадра, иначе `0`.
- [`audio\dsp\flexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L46881)
- [`audio\dsp\flexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L46882)
- [`audio\dsp\flexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L46883)
- [`audio\dsp\flexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L46884)
- [`audio\dsp\flexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L46885) — Выгрузить отладочные данные в указанный файл.
- [`audio\dsp\flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L46886) — Включить или выключить мягкое декодирование заголовка.
- [`audio\dsp\flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L46887) — Включить или выключить мягкое декодирование полезных данных.
- [`audio\dsp\flexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46888)
- [`audio\dsp\flexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46889) — Пропустить отсчёты через синхронизатор кадров.
- [`audio\dsp\flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46890) — Получить статистику данных кадров.
- [`audio\dsp\flexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L46891) — Проверить, обнаружен ли кадр.
- [`audio\dsp\flexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L46892) — Вывести внутренние свойства синхронизатора кадров.
- [`audio\dsp\flexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46893) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46894) — Сбросить статистику данных кадров.
- [`audio\dsp\flexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46895) — Изменить длину пользовательской области заголовка.
- [`audio\dsp\flexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L46896) — Задать свойства раздела заголовка.
- [`audio\dsp\framedatastats_print`](../../docs/core_catalog/bindings/audio.lm2#L46897)
- [`audio\dsp\framedatastats_reset`](../../docs/core_catalog/bindings/audio.lm2#L46898)
- [`audio\dsp\framegen64_copy`](../../docs/core_catalog/bindings/audio.lm2#L46899) — Скопировать генератор кадров.
- [`audio\dsp\framegen64_create`](../../docs/core_catalog/bindings/audio.lm2#L46900)
- [`audio\dsp\framegen64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46901) — Удалить генератор кадров и освободить всю внутреннюю память.
- [`audio\dsp\framegen64_execute`](../../docs/core_catalog/bindings/audio.lm2#L46902) — Сформировать кадр из заданных заголовка и полезных данных.
- [`audio\dsp\framegen64_print`](../../docs/core_catalog/bindings/audio.lm2#L46903) — Вывести внутренние свойства генератора кадров.
- [`audio\dsp\framesync64_copy`](../../docs/core_catalog/bindings/audio.lm2#L46904) — Скопировать синхронизатор кадров.
- [`audio\dsp\framesync64_create`](../../docs/core_catalog/bindings/audio.lm2#L46905)
- [`audio\dsp\framesync64_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L46906)
- [`audio\dsp\framesync64_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L46907)
- [`audio\dsp\framesync64_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L46908)
- [`audio\dsp\framesync64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46909) — Удалить синхронизатор кадров и освободить всю внутреннюю память.
- [`audio\dsp\framesync64_execute`](../../docs/core_catalog/bindings/audio.lm2#L46910) — Пропустить отсчёты через синхронизатор кадров.
- [`audio\dsp\framesync64_get_filename`](../../docs/core_catalog/bindings/audio.lm2#L46911) — Получить имя последнего записанного файла.
- [`audio\dsp\framesync64_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46912) — Получить статистику данных кадров.
- [`audio\dsp\framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/audio.lm2#L46913) — Получить число выгруженных файлов.
- [`audio\dsp\framesync64_get_prefix`](../../docs/core_catalog/bindings/audio.lm2#L46914) — Получить префикс имён отладочных файлов.
- [`audio\dsp\framesync64_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L46915) — Получить порог обнаружения кадра.
- [`audio\dsp\framesync64_print`](../../docs/core_catalog/bindings/audio.lm2#L46916) — Вывести внутренние свойства синхронизатора кадров.
- [`audio\dsp\framesync64_reset`](../../docs/core_catalog/bindings/audio.lm2#L46917) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46918) — Сбросить статистику данных кадров.
- [`audio\dsp\framesync64_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L46919) — Задать callback.
- [`audio\dsp\framesync64_set_prefix`](../../docs/core_catalog/bindings/audio.lm2#L46920) — Задать префикс отладочных файлов; по умолчанию `framesync64`.
- [`audio\dsp\framesync64_set_range`](../../docs/core_catalog/bindings/audio.lm2#L46921) — Задать диапазон обнаружения смещения частоты несущей.
- [`audio\dsp\framesync64_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L46922) — Задать порог обнаружения кадра.
- [`audio\dsp\framesync64_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L46923) — Задать поле пользовательских данных.
- [`audio\dsp\framesyncstats_init_default`](../../docs/core_catalog/bindings/audio.lm2#L46924) — Инициализировать статистику синхронизации кадров значениями по умолчанию.
- [`audio\dsp\framesyncstats_print`](../../docs/core_catalog/bindings/audio.lm2#L46925)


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

- [`audio\dsp\ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L47670) — Собрать кадр из массива данных; вместо `NULL` использовать случайные данные.
- [`audio\dsp\ofdmflexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L47671) — Создать генератор кадров OFDM с гибким форматом.
- [`audio\dsp\ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47672)
- [`audio\dsp\ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L47673) — Получить длину кадра в символах.
- [`audio\dsp\ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L47674) — Получить свойства генератора кадров.
- [`audio\dsp\ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L47675)
- [`audio\dsp\ofdmflexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L47676) — Вывести параметры и свойства объекта.
- [`audio\dsp\ofdmflexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L47677) — Сбросить внутреннее состояние генератора гибких кадров OFDM.
- [`audio\dsp\ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L47678) — Задать пользовательскую длину заголовка.
- [`audio\dsp\ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L47679) — Задать пользовательские свойства заголовка.
- [`audio\dsp\ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L47680) — Задать свойства генератора кадров.
- [`audio\dsp\ofdmflexframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L47681) — Записать отсчёты собранного кадра.
- [`audio\dsp\ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47682)
- [`audio\dsp\ofdmflexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L47683) — Создать синхронизатор гибких кадров OFDM.
- [`audio\dsp\ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L47684) — Отключить отладку синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L47685) — Включить отладку синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L47686) — Выгрузить отладочные данные в файл.
- [`audio\dsp\ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L47687) — Декодировать заголовок с мягким решением.
- [`audio\dsp\ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L47688) — Декодировать полезные данные с мягким решением.
- [`audio\dsp\ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47689)
- [`audio\dsp\ofdmflexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L47690) — Пропустить блок отсчётов через синхронизатор кадров.
- [`audio\dsp\ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L47691) — Получить оценку смещения несущей принятого сигнала.
- [`audio\dsp\ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L47692) — Получить статистику данных кадров.
- [`audio\dsp\ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L47693) — Получить показатель мощности принятого сигнала.
- [`audio\dsp\ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L47694)
- [`audio\dsp\ofdmflexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L47695) — Вывести параметры и свойства объекта.
- [`audio\dsp\ofdmflexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L47696) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L47697) — Сбросить статистику данных кадров.
- [`audio\dsp\ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L47698) — Задать пользовательский callback.
- [`audio\dsp\ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L47699) — Задать оценку смещения несущей принятого сигнала.
- [`audio\dsp\ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L47700) — Задать пользовательскую длину заголовка.
- [`audio\dsp\ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L47701) — Задать пользовательские свойства заголовка.
- [`audio\dsp\ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L47702) — Задать поле пользовательских данных.
- [`audio\dsp\ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/audio.lm2#L47703) — Инициализировать распределение поднесущих по умолчанию.
- [`audio\dsp\ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/audio.lm2#L47704) — Инициализировать распределение поднесущих по умолчанию.
- [`audio\dsp\ofdmframe_print_sctype`](../../docs/core_catalog/bindings/audio.lm2#L47705) — Вывести распределение поднесущих на экран.
- [`audio\dsp\ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/audio.lm2#L47706) — Проверить распределение поднесущих, подсчитав нулевые, пилотные и информационные поднесущие.
- [`audio\dsp\ofdmframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L47707) — Создать генератор кадров OFDM.
- [`audio\dsp\ofdmframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47708) — Удалить генератор кадров OFDM.
- [`audio\dsp\ofdmframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L47709) — Вывести данные генератора кадров OFDM в `stdout`.
- [`audio\dsp\ofdmframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L47710)
- [`audio\dsp\ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/audio.lm2#L47711) — Записать первый символ S0.
- [`audio\dsp\ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/audio.lm2#L47712) — Записать второй символ S0 в выходной буфер.
- [`audio\dsp\ofdmframegen_write_S1`](../../docs/core_catalog/bindings/audio.lm2#L47713) — Записать символ S1 в выходной буфер.
- [`audio\dsp\ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/audio.lm2#L47714) — Записать символ данных в выходной буфер.
- [`audio\dsp\ofdmframegen_writetail`](../../docs/core_catalog/bindings/audio.lm2#L47715) — Записать завершающую часть в выходной буфер.
- [`audio\dsp\ofdmframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L47716) — Создать синхронизатор кадров OFDM.
- [`audio\dsp\ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L47717)
- [`audio\dsp\ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L47718)
- [`audio\dsp\ofdmframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L47719) — Выгрузить отладочные данные в указанный файл.
- [`audio\dsp\ofdmframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47720) — Удалить синхронизатор кадров OFDM и освободить всю внутреннюю память.
- [`audio\dsp\ofdmframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L47721) — Обработать отсчёт буфера: обнаружить преамбулу, выполнить синхронизацию и связанные действия.
- [`audio\dsp\ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L47722) — Получить текущую оценку смещения несущей.
- [`audio\dsp\ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L47723) — Получить показатель мощности принятого сигнала RSSI.
- [`audio\dsp\ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L47724)
- [`audio\dsp\ofdmframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L47725) — Вывести данные синхронизатора кадров OFDM в `stdout`.
- [`audio\dsp\ofdmframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L47726) — Сбросить синхронизатор кадров OFDM.
- [`audio\dsp\ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L47727) — Задать оценку смещения несущей.


<a id="family-dsp-pilot"></a>
### Пилотные символы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload_len`, `_pilot_spacing` | Число полезных символов и расстояние между вставляемыми pilot-символами. |

- [`audio\dsp\qpilot_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L47891) — Получить длину кадра по длине полезных данных и интервалу пилотных символов.
- [`audio\dsp\qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L47897) — Получить длину кадра в символах, включая пилотные символы.
- [`audio\dsp\qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L47907) — Получить длину кадра в символах, включая пилотные символы.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
