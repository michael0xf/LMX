# Кадры и пакетная передача

Кадры и пакетная передача — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_p`, `_pkt`, `_packet`, `_msg`, `_msg_dec`, `_dec_msg_len` | Packetizer, кодированный пакет и исходные/декодированные байты; `_dec_msg_len` — длина полезных данных. |
| `_crc`, `_fec0`, `_fec1` | Вид CRC и два уровня кодирования с исправлением ошибок. |
| `_callback`, `_userdata` | Callback завершённого кадра и пользовательские данные. |
| `_bps`, `_k`, `_m` | Битов на символ, отсчётов на символ и задержка фильтра в символах. |

- [`audio\dsp\bpacketgen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23003)
- [`audio\dsp\bpacketgen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23019) — Удалить генератор двоичных пакетов и освободить всю внутреннюю память.
- [`audio\dsp\bpacketgen_encode`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23031) — Закодировать исходное сообщение в пакет для передачи.
- [`audio\dsp\bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23045)
- [`audio\dsp\bpacketgen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23057) — Вывести внутренние данные генератора двоичных пакетов в `stdout`.
- [`audio\dsp\bpacketgen_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23069) — Пересоздать генератор двоичных пакетов на основе существующего объекта.
- [`audio\dsp\bpacketsync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23086) — Создать `bpacketsync` для восстановления данных генератора `bpacketgen`.
- [`audio\dsp\bpacketsync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23100) — Удалить синхронизатор двоичных пакетов и освободить всю внутреннюю память.
- [`audio\dsp\bpacketsync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23112) — Синхронизировать массив входных байтов.
- [`audio\dsp\bpacketsync_execute_bit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23126) — Обрабатывать по одному биту.
- [`audio\dsp\bpacketsync_execute_byte`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23139) — Синхронизировать один входной байт.
- [`audio\dsp\bpacketsync_execute_sym`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23152) — Синхронизировать один входной символ.
- [`audio\dsp\bpacketsync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23166) — Вывести внутренние данные синхронизатора двоичных пакетов в `stdout`.
- [`audio\dsp\bpacketsync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23178) — Сбросить внутреннее состояние синхронизатора двоичных пакетов.
- [`audio\dsp\packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43957) — Вычислить число декодированных байтов перед формированием пакета.
- [`audio\dsp\packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43972) — Вычислить число закодированных байтов после формирования пакета.
- [`audio\dsp\packetizer_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43987) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\packetizer_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43999)
- [`audio\dsp\packetizer_decode`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44014) — Декодировать входное сообщение пакетизатором и вернуть результат проверки данных.
- [`audio\dsp\packetizer_decode_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44028) — Декодировать входное сообщение пакетизатором и вернуть результат проверки данных.
- [`audio\dsp\packetizer_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44042)
- [`audio\dsp\packetizer_encode`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44054) — Закодировать входное сообщение пакетизатором.
- [`audio\dsp\packetizer_get_crc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44068) — Получить выбранную схему проверки целостности.
- [`audio\dsp\packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44080) — Получить длину декодированного сообщения.
- [`audio\dsp\packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44092) — Получить длину закодированного сообщения.
- [`audio\dsp\packetizer_get_fec0`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44104) — Получить выбранную внутреннюю схему коррекции ошибок.
- [`audio\dsp\packetizer_get_fec1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44116) — Получить выбранную внешнюю схему коррекции ошибок.
- [`audio\dsp\packetizer_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44128) — Вывести внутренние данные пакетизатора.
- [`audio\dsp\packetizer_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44140)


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

- [`audio\dsp\dsssframe64gen_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25724)
- [`audio\dsp\dsssframe64gen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25736)
- [`audio\dsp\dsssframe64gen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25747)
- [`audio\dsp\dsssframe64gen_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25759)
- [`audio\dsp\dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25774) — Получить длину собранного кадра в отсчётах.
- [`audio\dsp\dsssframe64gen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25786) — Вывести внутренние данные генератора кадров DSSS.
- [`audio\dsp\dsssframe64sync_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25798)
- [`audio\dsp\dsssframe64sync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25810)
- [`audio\dsp\dsssframe64sync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25823)
- [`audio\dsp\dsssframe64sync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25835)
- [`audio\dsp\dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25849) — Получить статистику данных кадров.
- [`audio\dsp\dsssframe64sync_get_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25861) — Получить диапазон поиска смещения несущей в радианах на отсчёт.
- [`audio\dsp\dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25873)
- [`audio\dsp\dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25885)
- [`audio\dsp\dsssframe64sync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25897)
- [`audio\dsp\dsssframe64sync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25909)
- [`audio\dsp\dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25921) — Сбросить статистику данных кадров.
- [`audio\dsp\dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25933)
- [`audio\dsp\dsssframe64sync_set_context`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25946)
- [`audio\dsp\dsssframe64sync_set_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25959) — Задать диапазон поиска смещения несущей.
- [`audio\dsp\dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25972)
- [`audio\dsp\dsssframegen_assemble`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25985) — Собрать кадр из массива данных.
- [`audio\dsp\dsssframegen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26000)
- [`audio\dsp\dsssframegen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26012)
- [`audio\dsp\dsssframegen_getframelen`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26024)
- [`audio\dsp\dsssframegen_getprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26036)
- [`audio\dsp\dsssframegen_is_assembled`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26049)
- [`audio\dsp\dsssframegen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26061)
- [`audio\dsp\dsssframegen_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26073)
- [`audio\dsp\dsssframegen_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26086)
- [`audio\dsp\dsssframegen_setprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26099)
- [`audio\dsp\dsssframegen_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26112)
- [`audio\dsp\dsssframesync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26126)
- [`audio\dsp\dsssframesync_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26139)
- [`audio\dsp\dsssframesync_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26151)
- [`audio\dsp\dsssframesync_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26163)
- [`audio\dsp\dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26176)
- [`audio\dsp\dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26189)
- [`audio\dsp\dsssframesync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26202)
- [`audio\dsp\dsssframesync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26214)
- [`audio\dsp\dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26228)
- [`audio\dsp\dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26240)
- [`audio\dsp\dsssframesync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26252)
- [`audio\dsp\dsssframesync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26264)
- [`audio\dsp\dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26276)
- [`audio\dsp\dsssframesync_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26288)
- [`audio\dsp\dsssframesync_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26301)
- [`audio\dsp\flexframegen_assemble`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32207) — Собрать кадр из массива данных.
- [`audio\dsp\flexframegen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32222)
- [`audio\dsp\flexframegen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32234)
- [`audio\dsp\flexframegen_getframelen`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32246) — Получить длину собранного кадра в отсчётах.
- [`audio\dsp\flexframegen_getprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32258)
- [`audio\dsp\flexframegen_is_assembled`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32271)
- [`audio\dsp\flexframegen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32283) — Вывести внутренние данные генератора гибких кадров.
- [`audio\dsp\flexframegen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32295) — Сбросить внутреннее состояние генератора гибких кадров.
- [`audio\dsp\flexframegen_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32307) — Задать длину пользовательской части заголовка.
- [`audio\dsp\flexframegen_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32320) — Задать свойства раздела заголовка.
- [`audio\dsp\flexframegen_setprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32333)
- [`audio\dsp\flexframegen_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32346) — Записывать кадр по два отсчёта; вернуть `1` при завершении кадра, иначе `0`.
- [`audio\dsp\flexframegenprops_init_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32360)
- [`audio\dsp\flexframesync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32372)
- [`audio\dsp\flexframesync_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32385)
- [`audio\dsp\flexframesync_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32397)
- [`audio\dsp\flexframesync_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32409) — Выгрузить отладочные данные в указанный файл.
- [`audio\dsp\flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32422) — Включить или выключить мягкое декодирование заголовка.
- [`audio\dsp\flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32435) — Включить или выключить мягкое декодирование полезных данных.
- [`audio\dsp\flexframesync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32448)
- [`audio\dsp\flexframesync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32460) — Пропустить отсчёты через синхронизатор кадров.
- [`audio\dsp\flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32474) — Получить статистику данных кадров.
- [`audio\dsp\flexframesync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32486) — Проверить, обнаружен ли кадр.
- [`audio\dsp\flexframesync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32498) — Вывести внутренние свойства синхронизатора кадров.
- [`audio\dsp\flexframesync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32510) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32522) — Сбросить статистику данных кадров.
- [`audio\dsp\flexframesync_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32534) — Изменить длину пользовательской области заголовка.
- [`audio\dsp\flexframesync_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32547) — Задать свойства раздела заголовка.
- [`audio\dsp\framedatastats_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32560)
- [`audio\dsp\framedatastats_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32572)
- [`audio\dsp\framegen64_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32584) — Скопировать генератор кадров.
- [`audio\dsp\framegen64_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32596)
- [`audio\dsp\framegen64_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32607) — Удалить генератор кадров и освободить всю внутреннюю память.
- [`audio\dsp\framegen64_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32619) — Сформировать кадр из заданных заголовка и полезных данных.
- [`audio\dsp\framegen64_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32634) — Вывести внутренние свойства генератора кадров.
- [`audio\dsp\framesync64_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32646) — Скопировать синхронизатор кадров.
- [`audio\dsp\framesync64_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32658)
- [`audio\dsp\framesync64_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32671)
- [`audio\dsp\framesync64_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32683)
- [`audio\dsp\framesync64_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32695)
- [`audio\dsp\framesync64_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32708) — Удалить синхронизатор кадров и освободить всю внутреннюю память.
- [`audio\dsp\framesync64_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32720) — Пропустить отсчёты через синхронизатор кадров.
- [`audio\dsp\framesync64_get_filename`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32734) — Получить имя последнего записанного файла.
- [`audio\dsp\framesync64_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32746) — Получить статистику данных кадров.
- [`audio\dsp\framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32758) — Получить число выгруженных файлов.
- [`audio\dsp\framesync64_get_prefix`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32770) — Получить префикс имён отладочных файлов.
- [`audio\dsp\framesync64_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32782) — Получить порог обнаружения кадра.
- [`audio\dsp\framesync64_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32794) — Вывести внутренние свойства синхронизатора кадров.
- [`audio\dsp\framesync64_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32806) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32818) — Сбросить статистику данных кадров.
- [`audio\dsp\framesync64_set_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32830) — Задать callback.
- [`audio\dsp\framesync64_set_prefix`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32843) — Задать префикс отладочных файлов; по умолчанию `framesync64`.
- [`audio\dsp\framesync64_set_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32856) — Задать диапазон обнаружения смещения частоты несущей.
- [`audio\dsp\framesync64_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32869) — Задать порог обнаружения кадра.
- [`audio\dsp\framesync64_set_userdata`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32882) — Задать поле пользовательских данных.
- [`audio\dsp\framesyncstats_init_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32895) — Инициализировать статистику синхронизации кадров значениями по умолчанию.
- [`audio\dsp\framesyncstats_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32907)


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

- [`audio\dsp\ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43035) — Собрать кадр из массива данных; вместо `NULL` использовать случайные данные.
- [`audio\dsp\ofdmflexframegen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43050) — Создать генератор кадров OFDM с гибким форматом.
- [`audio\dsp\ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43066)
- [`audio\dsp\ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43078) — Получить длину кадра в символах.
- [`audio\dsp\ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43090) — Получить свойства генератора кадров.
- [`audio\dsp\ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43103)
- [`audio\dsp\ofdmflexframegen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43115) — Вывести параметры и свойства объекта.
- [`audio\dsp\ofdmflexframegen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43127) — Сбросить внутреннее состояние генератора гибких кадров OFDM.
- [`audio\dsp\ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43139) — Задать пользовательскую длину заголовка.
- [`audio\dsp\ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43152) — Задать пользовательские свойства заголовка.
- [`audio\dsp\ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43165) — Задать свойства генератора кадров.
- [`audio\dsp\ofdmflexframegen_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43178) — Записать отсчёты собранного кадра.
- [`audio\dsp\ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43192)
- [`audio\dsp\ofdmflexframesync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43204) — Создать синхронизатор гибких кадров OFDM.
- [`audio\dsp\ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43221) — Отключить отладку синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43233) — Включить отладку синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43245) — Выгрузить отладочные данные в файл.
- [`audio\dsp\ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43258) — Декодировать заголовок с мягким решением.
- [`audio\dsp\ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43271) — Декодировать полезные данные с мягким решением.
- [`audio\dsp\ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43284)
- [`audio\dsp\ofdmflexframesync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43296) — Пропустить блок отсчётов через синхронизатор кадров.
- [`audio\dsp\ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43310) — Получить оценку смещения несущей принятого сигнала.
- [`audio\dsp\ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43322) — Получить статистику данных кадров.
- [`audio\dsp\ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43334) — Получить показатель мощности принятого сигнала.
- [`audio\dsp\ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43346)
- [`audio\dsp\ofdmflexframesync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43358) — Вывести параметры и свойства объекта.
- [`audio\dsp\ofdmflexframesync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43370) — Сбросить внутреннее состояние синхронизатора кадров.
- [`audio\dsp\ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43382) — Сбросить статистику данных кадров.
- [`audio\dsp\ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43394) — Задать пользовательский callback.
- [`audio\dsp\ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43407) — Задать оценку смещения несущей принятого сигнала.
- [`audio\dsp\ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43420) — Задать пользовательскую длину заголовка.
- [`audio\dsp\ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43433) — Задать пользовательские свойства заголовка.
- [`audio\dsp\ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43446) — Задать поле пользовательских данных.
- [`audio\dsp\ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43459) — Инициализировать распределение поднесущих по умолчанию.
- [`audio\dsp\ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43472) — Инициализировать распределение поднесущих по умолчанию.
- [`audio\dsp\ofdmframe_print_sctype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43487) — Вывести распределение поднесущих на экран.
- [`audio\dsp\ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43500) — Проверить распределение поднесущих, подсчитав нулевые, пилотные и информационные поднесущие.
- [`audio\dsp\ofdmframegen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43516) — Создать генератор кадров OFDM.
- [`audio\dsp\ofdmframegen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43531) — Удалить генератор кадров OFDM.
- [`audio\dsp\ofdmframegen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43543) — Вывести данные генератора кадров OFDM в `stdout`.
- [`audio\dsp\ofdmframegen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43555)
- [`audio\dsp\ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43567) — Записать первый символ S0.
- [`audio\dsp\ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43580) — Записать второй символ S0 в выходной буфер.
- [`audio\dsp\ofdmframegen_write_S1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43593) — Записать символ S1 в выходной буфер.
- [`audio\dsp\ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43606) — Записать символ данных в выходной буфер.
- [`audio\dsp\ofdmframegen_writetail`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43620) — Записать завершающую часть в выходной буфер.
- [`audio\dsp\ofdmframesync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43633) — Создать синхронизатор кадров OFDM.
- [`audio\dsp\ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43650)
- [`audio\dsp\ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43662)
- [`audio\dsp\ofdmframesync_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43674) — Выгрузить отладочные данные в указанный файл.
- [`audio\dsp\ofdmframesync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43687) — Удалить синхронизатор кадров OFDM и освободить всю внутреннюю память.
- [`audio\dsp\ofdmframesync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43699) — Обработать отсчёт буфера: обнаружить преамбулу, выполнить синхронизацию и связанные действия.
- [`audio\dsp\ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43713) — Получить текущую оценку смещения несущей.
- [`audio\dsp\ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43725) — Получить показатель мощности принятого сигнала RSSI.
- [`audio\dsp\ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43737)
- [`audio\dsp\ofdmframesync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43749) — Вывести данные синхронизатора кадров OFDM в `stdout`.
- [`audio\dsp\ofdmframesync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43761) — Сбросить синхронизатор кадров OFDM.
- [`audio\dsp\ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43773) — Задать оценку смещения несущей.


<a id="family-dsp-pilot"></a>
### Пилотные символы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_payload_len`, `_pilot_spacing` | Число полезных символов и расстояние между вставляемыми pilot-символами. |

- [`audio\dsp\qpilot_frame_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45995) — Получить длину кадра по длине полезных данных и интервалу пилотных символов.
- [`audio\dsp\qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46072) — Получить длину кадра в символах, включая пилотные символы.
- [`audio\dsp\qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46197) — Получить длину кадра в символах, включая пилотные символы.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
