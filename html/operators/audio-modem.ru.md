# Передача данных через звук

Передача данных через звук — библиотека Quiet.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\modem`.

Звуковой модем передаёт байтовые кадры как аудио. Профиль задаёт параметры модуляции и кодирования; encoder получает байты и выдаёт отсчёты, decoder получает отсчёты и выдаёт восстановленные кадры. Оба объекта сохраняют состояние между блоками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Quiet | [Справка](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L66977) | Кодирование кадров данных в звуковые отсчёты и обратное декодирование по настраиваемым профилям модема. |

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

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L68523)
- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L68528)
- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68529)
- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L68530)
- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L68531)
- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L68532)
- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L68533)
- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L68534)
- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L68535)
- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L68536)
- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L68537)
- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68538)
- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L68539) — Выдать отсчёты в буфер ёмкостью не менее `symbol_len * samples_per_symbol`; вернуть число записанных отсчётов.
- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L68540)
- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L68541)
- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L68542)
- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L68543)
- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L68544)
- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L68565) — Ограничить длину кадра максимальным значением для заданной длины сигнала.
- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L68566)
- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L68567)
- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68568)
- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L68569)
- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L68570) — Получить длину кадра кодировщика.
- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L68571) — Прочитать профиль кодировщика из файла.
- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L68572) — Прочитать профиль кодировщика по имени файла.
- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L68573) — Прочитать профиль кодировщика из строки.
- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L68574)
- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L68575) — Отправить один кадр.
- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68576) — Задать блокирующий режим `quiet_encoder_send`.
- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68577) — Задать блокирующий режим `quiet_encoder_emit`.
- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68578) — Задать неблокирующий режим `quiet_encoder_emit`.
- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68579) — Задать неблокирующий режим `quiet_encoder_send`.
- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68597)
- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68598)
- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/audio.lm2#L68599)
- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L68600)
- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L68601)
- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L68602)
- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L68603)
- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L68604)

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

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L68524)
- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L68525)
- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L68526)
- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L68527)
- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L68546)
- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L68547)
- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L68548) — Передать принятые звуковые отсчёты декодеру.
- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L68549) — Получить статистику последнего `quiet_decoder_consume`.
- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L68550)
- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68551)
- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L68552)
- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L68553)
- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L68554) — Обработать остаточное состояние декодера.
- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L68555) — Проверить, идёт ли предположительно приём кадра.
- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L68556) — Прочитать профиль декодера из файла.
- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L68557) — Прочитать профиль декодера по имени файла.
- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L68558) — Прочитать профиль декодера из строки.
- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L68559) — Попытаться получить один кадр.
- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L68560)
- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68561) — Задать блокирующий режим `quiet_decoder_recv`.
- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68562) — Задать неблокирующий режим `quiet_decoder_recv`.
- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68563)
- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68564)
- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L68585)
- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/audio.lm2#L68592)
- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L68593)
- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L68594)
- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68595)
- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68596)

<a id="purpose-framing"></a>
## Кадры, синхронизация и ошибки

**Аргументы:** `err` — Код ошибки для сохранения текущего состояния; getter без аргументов возвращает последнюю ошибку.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/audio.lm2#L68580) — Получить последнюю ошибку libquiet.
- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L68584)

<a id="purpose-configuration"></a>
## Контексты и параметры модема

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `p`, `adv` | Кольцевой буфер, доступный участок и число байтов для сдвига позиции. |
| `src`, `dst`, `length` | Исходный/целевой буферы и длина копирования в байтах. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Источник профилей, число найденных ключей и настройки модема. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L68545)
- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L68581) — Прочитать список ключей профиля из файла.
- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L68582) — Прочитать список ключей профиля по имени файла.
- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L68583) — Прочитать список ключей профиля из строки.
- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L68586)
- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L68587)
- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/audio.lm2#L68588)
- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/audio.lm2#L68589)
- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68590)
- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L68591)

[Все группы операторов](../operators.ru.md)
