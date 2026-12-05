# Синтез и музыкальные инструменты

Синтез и музыкальные инструменты — библиотеки miniaudio и TinySoundFont.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Генераторы волн и шума создают PCM по параметрам сигнала. SoundFont-синтезатор дополнительно использует банк инструментов и события нот: выбор программы, начало ноты, изменение параметров и завершение ноты предшествуют получению блока звука.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySoundFont | [Справка](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L7) | TinySoundFont синтезирует звук SoundFont; сопутствующий TinyMidiLoader разбирает MIDI-сообщения из памяти или потоков. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-synthesis"></a>
## Синтез и музыкальные инструменты


<a id="family-audio-waveform"></a>
### Волны и шум

| Аргументы | Назначение и использование |
| --- | --- |
| `pWaveform`, `pNoise`, `pConfig` | Состояние генератора и его настройки. |
| `format`, `channels`, `sampleRate` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |
| `type`, `frequency`, `amplitude`, `dutyCycle`, `seed` | Форма волны/вид шума, частота в Hz, амплитуда, доля периода импульса и начальный seed шума. |
| `pFramesOut`, `frameCount`, `pFramesRead`, `frameIndex` | Выходной PCM-буфер, запрошенное/полученное число кадров и позиция в кадрах. |

- [`audio\ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70474)
- [`audio\ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70475)
- [`audio\ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L70476)
- [`audio\ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70477)
- [`audio\ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70478)
- [`audio\ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L70479)
- [`audio\ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L70480)
- [`audio\ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L70481)
- [`audio\ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70482)
- [`audio\ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70576)
- [`audio\ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L70577)
- [`audio\ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70578)
- [`audio\ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L70579)
- [`audio\ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L70580)
- [`audio\ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L70581)
- [`audio\ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L70582)
- [`audio\ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L70583)
- [`audio\ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70584)
- [`audio\ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70907)
- [`audio\ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L70908)
- [`audio\ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70909)
- [`audio\ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L70910)
- [`audio\ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L70911)
- [`audio\ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L70912)
- [`audio\ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L70913)
- [`audio\ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L70914)
- [`audio\ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70915)


<a id="family-audio-midi"></a>
### Сообщения MIDI

| Аргументы | Назначение и использование |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI-файл, буфер размером `size` байтов или поток чтения. |
| `first_message`, `f` | Начало списка разобранных сообщений MIDI. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Выходная статистика: каналы, программы, ноты; времена — в миллисекундах. |
| `set_tempo_message` | Сообщение MIDI tempo; результат — микросекунды на четвертную ноту. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/audio.lm2#L70939)
- [`audio\tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L70940)
- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L70941)
- [`audio\tml_load`](../../docs/core_catalog/bindings/audio.lm2#L70942)
- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L70943)
- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L70944)
- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L70945)

<a id="example-capi_8f224458342e90f4"></a>
#### Пример: `audio\tml_load_memory`

Отклонение 14 нулевых байтов как неверного заголовка MThd.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\TinySoundFont\prepared\tml_load_memory(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `buffer` | Ровно 14 доступных для чтения нулевых байтов. |
| `size` | `14` — Фактическое число входных байтов. |

Условия примера:

- Вызову требуется скомпилированная и подключённая реализация TML, сопровождающая синтезатор TSF.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx#L76)


<a id="family-audio-soundfont"></a>
### Инструменты SoundFont

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | Загруженный SoundFont и состояние его голосов/каналов. |
| `channel`, `bank`, `preset_number`, `preset_index` | Канал синтезатора, банк и номер программы либо индекс preset в файле. |
| `key`, `vel`, `controller`, `control_value` | MIDI-нота, нормированная скорость нажатия `vel` (0–1), номер контроллера и его значение. |
| `buffer`, `samples` | Выходной PCM-буфер и число кадров; размер буфера учитывает моно/стереорежим. |
| `pan`, `pitch_range`, `pitch_wheel`, `tuning`, `volume` | Панорама (0–1), диапазон pitch bend в полутонах, значение pitch wheel, настройка строя и линейная громкость канала. |

- [`audio\tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L70946)
- [`audio\tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L70947)
- [`audio\tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L70948)
- [`audio\tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L70949)
- [`audio\tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L70950)
- [`audio\tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L70951)
- [`audio\tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L70952)
- [`audio\tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L70953)
- [`audio\tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L70954)
- [`audio\tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L70955)
- [`audio\tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L70956)
- [`audio\tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L70957)
- [`audio\tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L70958)
- [`audio\tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L70959)
- [`audio\tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L70960)
- [`audio\tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L70961)
- [`audio\tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L70962)
- [`audio\tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L70963)
- [`audio\tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L70964)
- [`audio\tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L70965)
- [`audio\tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L70966)
- [`audio\tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L70967)
- [`audio\tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L70968)
- [`audio\tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L70969)
- [`audio\tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L70970)
- [`audio\tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L70971)
- [`audio\tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L70972)
- [`audio\tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L70973)
- [`audio\tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L70974)
- [`audio\tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L70975)
- [`audio\tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L70976)
- [`audio\tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L70977)
- [`audio\tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L70978)
- [`audio\tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L70979)
- [`audio\tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L70980)
- [`audio\tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L70981)
- [`audio\tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L70982)
- [`audio\tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L70983)
- [`audio\tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L70984)
- [`audio\tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L70985)
- [`audio\tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L70986)
- [`audio\tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L70987)
- [`audio\tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L70988)
- [`audio\tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L70989)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
