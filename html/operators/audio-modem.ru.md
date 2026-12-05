# Передача данных через звук

Передача данных через звук — библиотека Quiet.

[Все группы операторов](../operators.ru.md)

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

- `audio\modem\constrained_write`
- `audio\modem\demodulator_create`
- `audio\modem\demodulator_destroy`
- `audio\modem\demodulator_flush`
- `audio\modem\demodulator_flush_symbol_len`
- `audio\modem\demodulator_recv`
- `audio\modem\encoder_fillsymbols`
- `audio\modem\encoder_is_assembled`
- `audio\modem\encoder_modem_create`
- `audio\modem\encoder_ofdm_create`
- `audio\modem\modulator_create`
- `audio\modem\modulator_destroy`
- `audio\modem\modulator_emit` — Выдать отсчёты в буфер ёмкостью не менее `symbol_len * samples_per_symbol`; вернуть число записанных отсчётов.
- `audio\modem\modulator_flush`
- `audio\modem\modulator_flush_sample_len`
- `audio\modem\modulator_reset`
- `audio\modem\modulator_sample_len`
- `audio\modem\modulator_symbol_len`
- `audio\modem\quiet_encoder_clamp_frame_len` — Ограничить длину кадра максимальным значением для заданной длины сигнала.
- `audio\modem\quiet_encoder_close`
- `audio\modem\quiet_encoder_create`
- `audio\modem\quiet_encoder_destroy`
- `audio\modem\quiet_encoder_emit`
- `audio\modem\quiet_encoder_get_frame_len` — Получить длину кадра кодировщика.
- `audio\modem\quiet_encoder_profile_file` — Прочитать профиль кодировщика из файла.
- `audio\modem\quiet_encoder_profile_filename` — Прочитать профиль кодировщика по имени файла.
- `audio\modem\quiet_encoder_profile_str` — Прочитать профиль кодировщика из строки.
- `audio\modem\quiet_encoder_sample_len`
- `audio\modem\quiet_encoder_send` — Отправить один кадр.
- `audio\modem\quiet_encoder_set_blocking` — Задать блокирующий режим `quiet_encoder_send`.
- `audio\modem\quiet_encoder_set_emit_blocking` — Задать блокирующий режим `quiet_encoder_emit`.
- `audio\modem\quiet_encoder_set_emit_nonblocking` — Задать неблокирующий режим `quiet_encoder_emit`.
- `audio\modem\quiet_encoder_set_nonblocking` — Задать неблокирующий режим `quiet_encoder_send`.
- `audio\modem\ring_set_writer_blocking`
- `audio\modem\ring_set_writer_nonblocking`
- `audio\modem\ring_write`
- `audio\modem\ring_write_partial`
- `audio\modem\ring_write_partial_commit`
- `audio\modem\ring_write_partial_init`
- `audio\modem\ring_writer_lock`
- `audio\modem\ring_writer_unlock`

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

- `audio\modem\decoder_max_len`
- `audio\modem\decoder_modem_create`
- `audio\modem\decoder_ofdm_create`
- `audio\modem\decoder_on_decode`
- `audio\modem\quiet_decoder_checksum_fails`
- `audio\modem\quiet_decoder_close`
- `audio\modem\quiet_decoder_consume` — Передать принятые звуковые отсчёты декодеру.
- `audio\modem\quiet_decoder_consume_stats` — Получить статистику последнего `quiet_decoder_consume`.
- `audio\modem\quiet_decoder_create`
- `audio\modem\quiet_decoder_destroy`
- `audio\modem\quiet_decoder_disable_stats`
- `audio\modem\quiet_decoder_enable_stats`
- `audio\modem\quiet_decoder_flush` — Обработать остаточное состояние декодера.
- `audio\modem\quiet_decoder_frame_in_progress` — Проверить, идёт ли предположительно приём кадра.
- `audio\modem\quiet_decoder_profile_file` — Прочитать профиль декодера из файла.
- `audio\modem\quiet_decoder_profile_filename` — Прочитать профиль декодера по имени файла.
- `audio\modem\quiet_decoder_profile_str` — Прочитать профиль декодера из строки.
- `audio\modem\quiet_decoder_recv` — Попытаться получить один кадр.
- `audio\modem\quiet_decoder_recv_stats`
- `audio\modem\quiet_decoder_set_blocking` — Задать блокирующий режим `quiet_decoder_recv`.
- `audio\modem\quiet_decoder_set_nonblocking` — Задать неблокирующий режим `quiet_decoder_recv`.
- `audio\modem\quiet_decoder_set_stats_blocking`
- `audio\modem\quiet_decoder_set_stats_nonblocking`
- `audio\modem\ring_advance_reader`
- `audio\modem\ring_read`
- `audio\modem\ring_reader_lock`
- `audio\modem\ring_reader_unlock`
- `audio\modem\ring_set_reader_blocking`
- `audio\modem\ring_set_reader_nonblocking`

<a id="purpose-framing"></a>
## Кадры, синхронизация и ошибки

- `audio\modem\quiet_get_last_error` — Получить последнюю ошибку libquiet.
- `audio\modem\quiet_set_last_error`

<a id="purpose-configuration"></a>
## Контексты и параметры модема

- `audio\modem\ofdm_subcarriers_create`
- `audio\modem\quiet_profile_keys_file` — Прочитать список ключей профиля из файла.
- `audio\modem\quiet_profile_keys_filename` — Прочитать список ключей профиля по имени файла.
- `audio\modem\quiet_profile_keys_str` — Прочитать список ключей профиля из строки.
- `audio\modem\ring_calculate_advance`
- `audio\modem\ring_calculate_distance`
- `audio\modem\ring_close`
- `audio\modem\ring_create`
- `audio\modem\ring_destroy`
- `audio\modem\ring_is_closed`

[Все группы операторов](../operators.ru.md)
