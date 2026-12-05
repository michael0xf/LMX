# Передача данных через звук

Передача данных через звук — библиотека Quiet.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\modem`.

Звуковой модем передаёт байтовые кадры как аудио. Профиль задаёт параметры модуляции и кодирования; encoder получает байты и выдаёт отсчёты, decoder получает отсчёты и выдаёт восстановленные кадры. Оба объекта сохраняют состояние между блоками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Quiet | [Справка](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_quiet.lm3) | Кодирование кадров данных в звуковые отсчёты и обратное декодирование по настраиваемым профилям модема. |

## Содержание

- [Формирование и передача сигнала](#purpose-transmit)
- [Приём и декодирование сигнала](#purpose-receive)
- [Кадры, синхронизация и ошибки](#purpose-framing)
- [Контексты и параметры модема](#purpose-configuration)

<a id="purpose-transmit"></a>
## Формирование и передача сигнала

Размер полезных данных и параметры профиля определяют кадр. Данные передаются encoder, после чего приложение забирает сформированные аудиоотсчёты.

| Аргументы | Назначение и использование |
| --- | --- |
| `e`, `m`, `r`, `opt` | Encoder, модулятор или кольцевой буфер и настройки профиля передачи. |
| `src`, `src_len`, `dst`, `dest_len`, `buf`, `len`, `requested_length` | Буферы полезных байтов и их размеры/вместимости; send передаёт байты encoder. |
| `symbols`, `symbol_len`, `samples`, `sample_len` | Модуляционные символы, аудиоотсчёты и размеры соответствующих массивов. |
| `sample_rate` | Частота аудиосигнала в Hz. |
| `sec`, `nano` | Timeout ожидания: секунды и наносекунды. |

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L747)
- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L818)
- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L830)
- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L842)
- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L855)
- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L867)
- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L882)
- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L895)
- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L907)
- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L920)
- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L933)
- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L945)
- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L957) — Выдать отсчёты в буфер ёмкостью не менее `symbol_len * samples_per_symbol`; вернуть число записанных отсчётов.
- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L972)
- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L985)
- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L997)
- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1009)
- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1022)
- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1288) — Ограничить длину кадра максимальным значением для заданной длины сигнала.
- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1301)
- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1313)
- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1326)
- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1338)
- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1352) — Получить длину кадра кодировщика.
- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1364) — Прочитать профиль кодировщика из файла.
- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1377) — Прочитать профиль кодировщика по имени файла.
- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1390) — Прочитать профиль кодировщика из строки.
- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1403)
- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1416) — Отправить один кадр.
- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1430) — Задать блокирующий режим `quiet_encoder_send`.
- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1444) — Задать блокирующий режим `quiet_encoder_emit`.
- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1458) — Задать неблокирующий режим `quiet_encoder_emit`.
- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1470) — Задать неблокирующий режим `quiet_encoder_send`.
- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1697)
- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1711)
- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1723)
- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1737)
- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1751)
- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1763)
- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1776)
- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1788)

<a id="example-capi_c3ffab0581b752ae"></a>
### Пример: `audio\modem\quiet_encoder_get_frame_len`

Чтение настроенной длины полезных данных подготовленного кодера.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_acoustic_quiet\capi_c3ffab0581b752ae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `e` | Живой `quiet_encoder`, созданный по корректному профилю с `frame_len = 64`; ограничение длины ещё не выполнялось. |

Условия примера:

- Создайте корректный кодировщик с `frame_len = 64` и владейте им до завершения запроса. Аудиоустройство и поток PortAudio не используются.

В проверке примера ожидается: `64`.

[Пример на LMX](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx#L61)


<a id="purpose-receive"></a>
## Приём и декодирование сигнала

Порции входного аудио подаются одному decoder. Готовые кадры читаются после обработки достаточного числа отсчётов.

| Аргументы | Назначение и использование |
| --- | --- |
| `d`, `r`, `opt` | Decoder/кольцевой буфер и настройки профиля приёма. |
| `samplebuf`, `sample_len`, `sample_rate` | Входные аудиоотсчёты, их число и частота в Hz. |
| `len`, `payload`, `payload_len` | Буфер полученных байтов, вместимость либо длина полезных данных. |
| `header`, `header_valid`, `payload_valid`, `stats` | Заголовок, признаки успешной проверки и статистика принятого кадра. |
| `sec`, `nano` | Timeout ожидания в секундах и наносекундах. |

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L762)
- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L774)
- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L787)
- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L800)
- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1047)
- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1059)
- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1071) — Передать принятые звуковые отсчёты декодеру.
- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1085) — Получить статистику последнего `quiet_decoder_consume`.
- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1098)
- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1111)
- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1123)
- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1135)
- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1147) — Обработать остаточное состояние декодера.
- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1159) — Проверить, идёт ли предположительно приём кадра.
- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1171) — Прочитать профиль декодера из файла.
- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1184) — Прочитать профиль декодера по имени файла.
- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1197) — Прочитать профиль декодера из строки.
- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1210) — Попытаться получить один кадр.
- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1224)
- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1236) — Задать блокирующий режим `quiet_decoder_recv`.
- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1250) — Задать неблокирующий режим `quiet_decoder_recv`.
- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1262)
- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1276)
- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1544)
- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1633)
- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1647)
- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1659)
- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1671)
- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1685)

<a id="purpose-framing"></a>
## Кадры, синхронизация и ошибки

**Аргументы:** `err` — Код ошибки для сохранения текущего состояния; getter без аргументов возвращает последнюю ошибку.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1482) — Получить последнюю ошибку libquiet.
- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1532)

<a id="purpose-configuration"></a>
## Контексты и параметры модема

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `p`, `adv` | Кольцевой буфер, доступный участок и число байтов для сдвига позиции. |
| `src`, `dst`, `length` | Исходный/целевой буферы и длина копирования в байтах. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Источник профилей, число найденных ключей и настройки модема. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1035)
- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1493) — Прочитать список ключей профиля из файла.
- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1506) — Прочитать список ключей профиля по имени файла.
- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1519) — Прочитать список ключей профиля из строки.
- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1557)
- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1571)
- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1585)
- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1597)
- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1609)
- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/acoustic_quiet.lm3#L1621)

[Все группы операторов](../operators.ru.md)
