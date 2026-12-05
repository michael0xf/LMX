# Передача данных через звук

Передача данных через звук — библиотека Quiet.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\modem`.

Звуковой модем передаёт байтовые кадры как аудио. Профиль задаёт параметры модуляции и кодирования; encoder получает байты и выдаёт отсчёты, decoder получает отсчёты и выдаёт восстановленные кадры. Оба объекта сохраняют состояние между блоками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Quiet | [Справка](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L59760) | Кодирование кадров данных в звуковые отсчёты и обратное декодирование по настраиваемым профилям модема. |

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

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L60044)
- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L60315)
- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60081)
- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L60158)
- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L60086)
- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L59893)
- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L59981)
- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L60168)
- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L60352)
- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L60357)
- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L60320)
- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60284)
- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L59906) — Выдать отсчёты в буфер ёмкостью не менее `symbol_len * samples_per_symbol`; вернуть число записанных отсчётов.
- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L60305)
- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L60289)
- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L60294)
- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L60014)
- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L60003)
- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L59992) — Ограничить длину кадра максимальным значением для заданной длины сигнала.
- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L60173)
- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L59772)
- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60178)
- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L59838)
- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L60183) — Получить длину кадра кодировщика.
- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L60220) — Прочитать профиль кодировщика из файла.
- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L60247) — Прочитать профиль кодировщика по имени файла.
- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L60274) — Прочитать профиль кодировщика из строки.
- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L59970)
- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L59826) — Отправить один кадр.
- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59936) — Задать блокирующий режим `quiet_encoder_send`.
- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59941) — Задать блокирующий режим `quiet_encoder_emit`.
- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60188) — Задать неблокирующий режим `quiet_encoder_emit`.
- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60193) — Задать неблокирующий режим `quiet_encoder_send`.
- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59958)
- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60397)
- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/audio.lm2#L59850)
- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L59855)
- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L60402)
- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L60030)
- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L60407)
- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L60412)

<a id="example-capi_c3ffab0581b752ae"></a>
### Пример: `audio\modem\quiet_encoder_get_frame_len`

Чтение настроенной длины полезных данных подготовленного кодера.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\modem\quiet\prepared\quiet_encoder_get_frame_len(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `e` | Живой `quiet_encoder`, созданный по корректному профилю с `frame_len = 64`; ограничение длины ещё не выполнялось. |

Условия примера:

- Создайте корректный кодировщик с `frame_len = 64` и владейте им до завершения запроса. Аудиоустройство и поток PortAudio не используются.

В проверке примера ожидается: `64`.

[Пример на LMX](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx#L62)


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

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L60076)
- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L60336)
- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L60341)
- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L59789)
- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L60091)
- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L60096)
- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L59814) — Передать принятые звуковые отсчёты декодеру.
- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L60147) — Получить статистику последнего `quiet_decoder_consume`.
- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L59767)
- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60101)
- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L60106)
- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L60111)
- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L60116) — Обработать остаточное состояние декодера.
- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L60121) — Проверить, идёт ли предположительно приём кадра.
- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L60215) — Прочитать профиль декодера из файла.
- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L60242) — Прочитать профиль декодера по имени файла.
- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L60269) — Прочитать профиль декодера из строки.
- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L59802) — Попытаться получить один кадр.
- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L60126)
- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59919) — Задать блокирующий режим `quiet_decoder_recv`.
- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60131) — Задать неблокирующий режим `quiet_decoder_recv`.
- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59924)
- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60136)
- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L60025)
- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/audio.lm2#L59867)
- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L60382)
- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L60387)
- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59953)
- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60392)

<a id="purpose-framing"></a>
## Кадры, синхронизация и ошибки

**Аргументы:** `err` — Код ошибки для сохранения текущего состояния; getter без аргументов возвращает последнюю ошибку.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/audio.lm2#L60054) — Получить последнюю ошибку libquiet.
- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L60065)

<a id="purpose-configuration"></a>
## Контексты и параметры модема

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `p`, `adv` | Кольцевой буфер, доступный участок и число байтов для сдвига позиции. |
| `src`, `dst`, `length` | Исходный/целевой буферы и длина копирования в байтах. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Источник профилей, число найденных ключей и настройки модема. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L60325)
- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L60204) — Прочитать список ключей профиля из файла.
- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L60231) — Прочитать список ключей профиля по имени файла.
- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L60258) — Прочитать список ключей профиля из строки.
- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L59879)
- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L60424)
- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/audio.lm2#L60367)
- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/audio.lm2#L60435)
- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60372)
- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L60377)

[Все группы операторов](../operators.ru.md)
