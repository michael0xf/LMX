# Кадры и пакетная передача

Кадры и пакетная передача — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

Генератор кадра объединяет заголовок, полезные данные и параметры защиты в сигнал. Синхронизатор принимает поток отсчётов, обнаруживает кадр и передаёт декодированные данные вместе с результатами проверки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-framing"></a>
## Кадры и пакетная передача

Построение и распознавание кадров и пакетов передачи.


<a id="family-dsp-packet"></a>
### Пакеты и кодирование полезных данных

- `audio\dsp\bpacketgen_create`
- `audio\dsp\bpacketgen_destroy` — Удалить генератор двоичных пакетов и освободить всю внутреннюю память.
- `audio\dsp\bpacketgen_encode` — Закодировать исходное сообщение в пакет для передачи.
- `audio\dsp\bpacketgen_get_packet_len`
- `audio\dsp\bpacketgen_print` — Вывести внутренние данные генератора двоичных пакетов в `stdout`.
- `audio\dsp\bpacketgen_recreate` — Пересоздать генератор двоичных пакетов на основе существующего объекта.
- `audio\dsp\bpacketsync_create` — Создать `bpacketsync` для восстановления данных генератора `bpacketgen`.
- `audio\dsp\bpacketsync_destroy` — Удалить синхронизатор двоичных пакетов и освободить всю внутреннюю память.
- `audio\dsp\bpacketsync_execute` — Синхронизировать массив входных байтов.
- `audio\dsp\bpacketsync_execute_bit` — Обрабатывать по одному биту.
- `audio\dsp\bpacketsync_execute_byte` — Синхронизировать один входной байт.
- `audio\dsp\bpacketsync_execute_sym` — Синхронизировать один входной символ.
- `audio\dsp\bpacketsync_print` — Вывести внутренние данные синхронизатора двоичных пакетов в `stdout`.
- `audio\dsp\bpacketsync_reset` — Сбросить внутреннее состояние синхронизатора двоичных пакетов.
- `audio\dsp\packetizer_compute_dec_msg_len` — Вычислить число декодированных байтов перед формированием пакета.
- `audio\dsp\packetizer_compute_enc_msg_len` — Вычислить число закодированных байтов после формирования пакета.
- `audio\dsp\packetizer_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\packetizer_create`
- `audio\dsp\packetizer_decode` — Декодировать входное сообщение пакетизатором и вернуть результат проверки данных.
- `audio\dsp\packetizer_decode_soft` — Декодировать входное сообщение пакетизатором и вернуть результат проверки данных.
- `audio\dsp\packetizer_destroy`
- `audio\dsp\packetizer_encode` — Закодировать входное сообщение пакетизатором.
- `audio\dsp\packetizer_get_crc` — Получить выбранную схему проверки целостности.
- `audio\dsp\packetizer_get_dec_msg_len` — Получить длину декодированного сообщения.
- `audio\dsp\packetizer_get_enc_msg_len` — Получить длину закодированного сообщения.
- `audio\dsp\packetizer_get_fec0` — Получить выбранную внутреннюю схему коррекции ошибок.
- `audio\dsp\packetizer_get_fec1` — Получить выбранную внешнюю схему коррекции ошибок.
- `audio\dsp\packetizer_print` — Вывести внутренние данные пакетизатора.
- `audio\dsp\packetizer_recreate`


<a id="family-dsp-frame"></a>
### Формирование и приём кадров

- `audio\dsp\dsssframe64gen_copy`
- `audio\dsp\dsssframe64gen_create`
- `audio\dsp\dsssframe64gen_destroy`
- `audio\dsp\dsssframe64gen_execute`
- `audio\dsp\dsssframe64gen_get_frame_len` — Получить длину собранного кадра в отсчётах.
- `audio\dsp\dsssframe64gen_print` — Вывести внутренние данные генератора кадров DSSS.
- `audio\dsp\dsssframe64sync_copy`
- `audio\dsp\dsssframe64sync_create`
- `audio\dsp\dsssframe64sync_destroy`
- `audio\dsp\dsssframe64sync_execute`
- `audio\dsp\dsssframe64sync_get_framedatastats` — Получить статистику данных кадров.
- `audio\dsp\dsssframe64sync_get_range` — Получить диапазон поиска смещения несущей в радианах на отсчёт.
- `audio\dsp\dsssframe64sync_get_threshold`
- `audio\dsp\dsssframe64sync_is_frame_open`
- `audio\dsp\dsssframe64sync_print`
- `audio\dsp\dsssframe64sync_reset`
- `audio\dsp\dsssframe64sync_reset_framedatastats` — Сбросить статистику данных кадров.
- `audio\dsp\dsssframe64sync_set_callback`
- `audio\dsp\dsssframe64sync_set_context`
- `audio\dsp\dsssframe64sync_set_range` — Задать диапазон поиска смещения несущей.
- `audio\dsp\dsssframe64sync_set_threshold`
- `audio\dsp\dsssframegen_assemble` — Собрать кадр из массива данных.
- `audio\dsp\dsssframegen_create`
- `audio\dsp\dsssframegen_destroy`
- `audio\dsp\dsssframegen_getframelen`
- `audio\dsp\dsssframegen_getprops`
- `audio\dsp\dsssframegen_is_assembled`
- `audio\dsp\dsssframegen_reset`
- `audio\dsp\dsssframegen_set_header_len`
- `audio\dsp\dsssframegen_set_header_props`
- `audio\dsp\dsssframegen_setprops`
- `audio\dsp\dsssframegen_write_samples`
- `audio\dsp\dsssframesync_create`
- `audio\dsp\dsssframesync_debug_disable`
- `audio\dsp\dsssframesync_debug_enable`
- `audio\dsp\dsssframesync_debug_print`
- `audio\dsp\dsssframesync_decode_header_soft`
- `audio\dsp\dsssframesync_decode_payload_soft`
- `audio\dsp\dsssframesync_destroy`
- `audio\dsp\dsssframesync_execute`
- `audio\dsp\dsssframesync_get_framedatastats`
- `audio\dsp\dsssframesync_is_frame_open`
- `audio\dsp\dsssframesync_print`
- `audio\dsp\dsssframesync_reset`
- `audio\dsp\dsssframesync_reset_framedatastats`
- `audio\dsp\dsssframesync_set_header_len`
- `audio\dsp\dsssframesync_set_header_props`
- `audio\dsp\flexframegen_assemble` — Собрать кадр из массива данных.
- `audio\dsp\flexframegen_create`
- `audio\dsp\flexframegen_destroy`
- `audio\dsp\flexframegen_getframelen` — Получить длину собранного кадра в отсчётах.
- `audio\dsp\flexframegen_getprops`
- `audio\dsp\flexframegen_is_assembled`
- `audio\dsp\flexframegen_print` — Вывести внутренние данные генератора гибких кадров.
- `audio\dsp\flexframegen_reset` — Сбросить внутреннее состояние генератора гибких кадров.
- `audio\dsp\flexframegen_set_header_len` — Задать длину пользовательской части заголовка.
- `audio\dsp\flexframegen_set_header_props` — Задать свойства раздела заголовка.
- `audio\dsp\flexframegen_setprops`
- `audio\dsp\flexframegen_write_samples` — Записывать кадр по два отсчёта; вернуть `1` при завершении кадра, иначе `0`.
- `audio\dsp\flexframegenprops_init_default`
- `audio\dsp\flexframesync_create`
- `audio\dsp\flexframesync_debug_disable`
- `audio\dsp\flexframesync_debug_enable`
- `audio\dsp\flexframesync_debug_print` — Выгрузить отладочные данные в указанный файл.
- `audio\dsp\flexframesync_decode_header_soft` — Включить или выключить мягкое декодирование заголовка.
- `audio\dsp\flexframesync_decode_payload_soft` — Включить или выключить мягкое декодирование полезных данных.
- `audio\dsp\flexframesync_destroy`
- `audio\dsp\flexframesync_execute` — Пропустить отсчёты через синхронизатор кадров.
- `audio\dsp\flexframesync_get_framedatastats` — Получить статистику данных кадров.
- `audio\dsp\flexframesync_is_frame_open` — Проверить, обнаружен ли кадр.
- `audio\dsp\flexframesync_print` — Вывести внутренние свойства синхронизатора кадров.
- `audio\dsp\flexframesync_reset` — Сбросить внутреннее состояние синхронизатора кадров.
- `audio\dsp\flexframesync_reset_framedatastats` — Сбросить статистику данных кадров.
- `audio\dsp\flexframesync_set_header_len` — Изменить длину пользовательской области заголовка.
- `audio\dsp\flexframesync_set_header_props` — Задать свойства раздела заголовка.
- `audio\dsp\framedatastats_print`
- `audio\dsp\framedatastats_reset`
- `audio\dsp\framegen64_copy` — Скопировать генератор кадров.
- `audio\dsp\framegen64_create`
- `audio\dsp\framegen64_destroy` — Удалить генератор кадров и освободить всю внутреннюю память.
- `audio\dsp\framegen64_execute` — Сформировать кадр из заданных заголовка и полезных данных.
- `audio\dsp\framegen64_print` — Вывести внутренние свойства генератора кадров.
- `audio\dsp\framesync64_copy` — Скопировать синхронизатор кадров.
- `audio\dsp\framesync64_create`
- `audio\dsp\framesync64_debug_disable`
- `audio\dsp\framesync64_debug_enable`
- `audio\dsp\framesync64_debug_print`
- `audio\dsp\framesync64_destroy` — Удалить синхронизатор кадров и освободить всю внутреннюю память.
- `audio\dsp\framesync64_execute` — Пропустить отсчёты через синхронизатор кадров.
- `audio\dsp\framesync64_get_filename` — Получить имя последнего записанного файла.
- `audio\dsp\framesync64_get_framedatastats` — Получить статистику данных кадров.
- `audio\dsp\framesync64_get_num_files_exported` — Получить число выгруженных файлов.
- `audio\dsp\framesync64_get_prefix` — Получить префикс имён отладочных файлов.
- `audio\dsp\framesync64_get_threshold` — Получить порог обнаружения кадра.
- `audio\dsp\framesync64_print` — Вывести внутренние свойства синхронизатора кадров.
- `audio\dsp\framesync64_reset` — Сбросить внутреннее состояние синхронизатора кадров.
- `audio\dsp\framesync64_reset_framedatastats` — Сбросить статистику данных кадров.
- `audio\dsp\framesync64_set_callback` — Задать callback.
- `audio\dsp\framesync64_set_prefix` — Задать префикс отладочных файлов; по умолчанию `framesync64`.
- `audio\dsp\framesync64_set_range` — Задать диапазон обнаружения смещения частоты несущей.
- `audio\dsp\framesync64_set_threshold` — Задать порог обнаружения кадра.
- `audio\dsp\framesync64_set_userdata` — Задать поле пользовательских данных.
- `audio\dsp\framesyncstats_init_default` — Инициализировать статистику синхронизации кадров значениями по умолчанию.
- `audio\dsp\framesyncstats_print`


<a id="family-dsp-ofdm"></a>
### Кадры OFDM

- `audio\dsp\ofdmflexframegen_assemble` — Собрать кадр из массива данных; вместо `NULL` использовать случайные данные.
- `audio\dsp\ofdmflexframegen_create` — Создать генератор кадров OFDM с гибким форматом.
- `audio\dsp\ofdmflexframegen_destroy`
- `audio\dsp\ofdmflexframegen_getframelen` — Получить длину кадра в символах.
- `audio\dsp\ofdmflexframegen_getprops` — Получить свойства генератора кадров.
- `audio\dsp\ofdmflexframegen_is_assembled`
- `audio\dsp\ofdmflexframegen_print` — Вывести параметры и свойства объекта.
- `audio\dsp\ofdmflexframegen_reset` — Сбросить внутреннее состояние генератора гибких кадров OFDM.
- `audio\dsp\ofdmflexframegen_set_header_len` — Задать пользовательскую длину заголовка.
- `audio\dsp\ofdmflexframegen_set_header_props` — Задать пользовательские свойства заголовка.
- `audio\dsp\ofdmflexframegen_setprops` — Задать свойства генератора кадров.
- `audio\dsp\ofdmflexframegen_write` — Записать отсчёты собранного кадра.
- `audio\dsp\ofdmflexframegenprops_init_default`
- `audio\dsp\ofdmflexframesync_create` — Создать синхронизатор гибких кадров OFDM.
- `audio\dsp\ofdmflexframesync_debug_disable` — Отключить отладку синхронизатора кадров.
- `audio\dsp\ofdmflexframesync_debug_enable` — Включить отладку синхронизатора кадров.
- `audio\dsp\ofdmflexframesync_debug_print` — Выгрузить отладочные данные в файл.
- `audio\dsp\ofdmflexframesync_decode_header_soft` — Декодировать заголовок с мягким решением.
- `audio\dsp\ofdmflexframesync_decode_payload_soft` — Декодировать полезные данные с мягким решением.
- `audio\dsp\ofdmflexframesync_destroy`
- `audio\dsp\ofdmflexframesync_execute` — Пропустить блок отсчётов через синхронизатор кадров.
- `audio\dsp\ofdmflexframesync_get_cfo` — Получить оценку смещения несущей принятого сигнала.
- `audio\dsp\ofdmflexframesync_get_framedatastats` — Получить статистику данных кадров.
- `audio\dsp\ofdmflexframesync_get_rssi` — Получить показатель мощности принятого сигнала.
- `audio\dsp\ofdmflexframesync_is_frame_open`
- `audio\dsp\ofdmflexframesync_print` — Вывести параметры и свойства объекта.
- `audio\dsp\ofdmflexframesync_reset` — Сбросить внутреннее состояние синхронизатора кадров.
- `audio\dsp\ofdmflexframesync_reset_framedatastats` — Сбросить статистику данных кадров.
- `audio\dsp\ofdmflexframesync_set_callback` — Задать пользовательский callback.
- `audio\dsp\ofdmflexframesync_set_cfo` — Задать оценку смещения несущей принятого сигнала.
- `audio\dsp\ofdmflexframesync_set_header_len` — Задать пользовательскую длину заголовка.
- `audio\dsp\ofdmflexframesync_set_header_props` — Задать пользовательские свойства заголовка.
- `audio\dsp\ofdmflexframesync_set_userdata` — Задать поле пользовательских данных.
- `audio\dsp\ofdmframe_init_default_sctype` — Инициализировать распределение поднесущих по умолчанию.
- `audio\dsp\ofdmframe_init_sctype_range` — Инициализировать распределение поднесущих по умолчанию.
- `audio\dsp\ofdmframe_print_sctype` — Вывести распределение поднесущих на экран.
- `audio\dsp\ofdmframe_validate_sctype` — Проверить распределение поднесущих, подсчитав нулевые, пилотные и информационные поднесущие.
- `audio\dsp\ofdmframegen_create` — Создать генератор кадров OFDM.
- `audio\dsp\ofdmframegen_destroy` — Удалить генератор кадров OFDM.
- `audio\dsp\ofdmframegen_print` — Вывести данные генератора кадров OFDM в `stdout`.
- `audio\dsp\ofdmframegen_reset`
- `audio\dsp\ofdmframegen_write_S0a` — Записать первый символ S0.
- `audio\dsp\ofdmframegen_write_S0b` — Записать второй символ S0 в выходной буфер.
- `audio\dsp\ofdmframegen_write_S1` — Записать символ S1 в выходной буфер.
- `audio\dsp\ofdmframegen_writesymbol` — Записать символ данных в выходной буфер.
- `audio\dsp\ofdmframegen_writetail` — Записать завершающую часть в выходной буфер.
- `audio\dsp\ofdmframesync_create` — Создать синхронизатор кадров OFDM.
- `audio\dsp\ofdmframesync_debug_disable`
- `audio\dsp\ofdmframesync_debug_enable`
- `audio\dsp\ofdmframesync_debug_print` — Выгрузить отладочные данные в указанный файл.
- `audio\dsp\ofdmframesync_destroy` — Удалить синхронизатор кадров OFDM и освободить всю внутреннюю память.
- `audio\dsp\ofdmframesync_execute` — Обработать отсчёт буфера: обнаружить преамбулу, выполнить синхронизацию и связанные действия.
- `audio\dsp\ofdmframesync_get_cfo` — Получить текущую оценку смещения несущей.
- `audio\dsp\ofdmframesync_get_rssi` — Получить показатель мощности принятого сигнала RSSI.
- `audio\dsp\ofdmframesync_is_frame_open`
- `audio\dsp\ofdmframesync_print` — Вывести данные синхронизатора кадров OFDM в `stdout`.
- `audio\dsp\ofdmframesync_reset` — Сбросить синхронизатор кадров OFDM.
- `audio\dsp\ofdmframesync_set_cfo` — Задать оценку смещения несущей.


<a id="family-dsp-pilot"></a>
### Пилотные символы

- `audio\dsp\qpilot_frame_len` — Получить длину кадра по длине полезных данных и интервалу пилотных символов.
- `audio\dsp\qpilotgen_get_frame_len` — Получить длину кадра в символах, включая пилотные символы.
- `audio\dsp\qpilotsync_get_frame_len` — Получить длину кадра в символах, включая пилотные символы.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
