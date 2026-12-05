# Передача данных через звук

Передача данных через звук — библиотека Quiet.

[Все группы операторов](../operators.ru.md)

Группа: `audio\modem`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Quiet | [Справка](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_quiet.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_quiet.lmx) |

## Содержание

- [Формирование и передача сигнала](#purpose-transmit)
- [Приём и декодирование сигнала](#purpose-receive)
- [Кадры, синхронизация и ошибки](#purpose-framing)
- [Контексты и параметры модема](#purpose-configuration)

<a id="purpose-transmit"></a>
## Формирование и передача сигнала

- [`audio\modem\constrained_write`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L47)
- [`audio\modem\demodulator_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L52)
- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L53)
- [`audio\modem\demodulator_flush`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L54)
- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L55)
- [`audio\modem\demodulator_recv`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L56)
- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L57)
- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L58)
- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L59)
- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L60)
- [`audio\modem\modulator_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L61)
- [`audio\modem\modulator_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L62)
- [`audio\modem\modulator_emit`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L63) — Выдать отсчёты в буфер ёмкостью не менее `symbol_len * samples_per_symbol`; вернуть число записанных отсчётов.
- [`audio\modem\modulator_flush`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L64)
- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L65)
- [`audio\modem\modulator_reset`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L66)
- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L67)
- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L68)
- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L89) — Ограничить длину кадра максимальным значением для заданной длины сигнала.
- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L90)
- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L91)
- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L92)
- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L93)
- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L94) — Получить длину кадра кодировщика.
- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L95) — Прочитать профиль кодировщика из файла.
- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L96) — Прочитать профиль кодировщика по имени файла.
- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L97) — Прочитать профиль кодировщика из строки.
- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L98)
- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L99) — Отправить один кадр.
- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L100) — Задать блокирующий режим `quiet_encoder_send`.
- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L101) — Задать блокирующий режим `quiet_encoder_emit`.
- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L102) — Задать неблокирующий режим `quiet_encoder_emit`.
- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L103) — Задать неблокирующий режим `quiet_encoder_send`.
- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L121)
- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L122)
- [`audio\modem\ring_write`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L123)
- [`audio\modem\ring_write_partial`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L124)
- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L125)
- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L126)
- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L127)
- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L128)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx)

<a id="purpose-receive"></a>
## Приём и декодирование сигнала

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L48)
- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L49)
- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L50)
- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L51)
- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L70)
- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L71)
- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L72) — Передать принятые звуковые отсчёты декодеру.
- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L73) — Получить статистику последнего `quiet_decoder_consume`.
- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L74)
- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L75)
- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L76)
- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L77)
- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L78) — Обработать остаточное состояние декодера.
- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L79) — Проверить, идёт ли предположительно приём кадра.
- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L80) — Прочитать профиль декодера из файла.
- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L81) — Прочитать профиль декодера по имени файла.
- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L82) — Прочитать профиль декодера из строки.
- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L83) — Попытаться получить один кадр.
- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L84)
- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L85) — Задать блокирующий режим `quiet_decoder_recv`.
- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L86) — Задать неблокирующий режим `quiet_decoder_recv`.
- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L87)
- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L88)
- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L109)
- [`audio\modem\ring_read`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L116)
- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L117)
- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L118)
- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L119)
- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L120)

<a id="purpose-framing"></a>
## Кадры, синхронизация и ошибки

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L104) — Получить последнюю ошибку libquiet.
- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L108)

<a id="purpose-configuration"></a>
## Контексты и параметры модема

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L69)
- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L105) — Прочитать список ключей профиля из файла.
- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L106) — Прочитать список ключей профиля по имени файла.
- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L107) — Прочитать список ключей профиля из строки.
- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L110)
- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L111)
- [`audio\modem\ring_close`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L112)
- [`audio\modem\ring_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L113)
- [`audio\modem\ring_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L114)
- [`audio\modem\ring_is_closed`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L115)

[Все группы операторов](../operators.ru.md)
