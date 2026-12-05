# Синтез и музыкальные инструменты

Синтез и музыкальные инструменты — библиотеки miniaudio и TinySoundFont.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Генераторы волн и шума создают PCM по параметрам сигнала. SoundFont-синтезатор дополнительно использует банк инструментов и события нот: выбор программы, начало ноты, изменение параметров и завершение ноты предшествуют получению блока звука.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySoundFont | [Справка](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_TinySoundFont.lm3) | TinySoundFont синтезирует звук SoundFont; сопутствующий TinyMidiLoader разбирает MIDI-сообщения из памяти или потоков. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\ma_noise_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15109)
- [`audio\ma_noise_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15125)
- [`audio\ma_noise_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15138)
- [`audio\ma_noise_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15152)
- [`audio\ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15166)
- [`audio\ma_noise_set_amplitude`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15181)
- [`audio\ma_noise_set_seed`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15194)
- [`audio\ma_noise_set_type`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15207)
- [`audio\ma_noise_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15220)
- [`audio\ma_pulsewave_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16522)
- [`audio\ma_pulsewave_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16539)
- [`audio\ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16552)
- [`audio\ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16567)
- [`audio\ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16580)
- [`audio\ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16593)
- [`audio\ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16606)
- [`audio\ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16619)
- [`audio\ma_pulsewave_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16632)
- [`audio\ma_waveform_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20890)
- [`audio\ma_waveform_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20907)
- [`audio\ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20920)
- [`audio\ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20935)
- [`audio\ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20948)
- [`audio\ma_waveform_set_frequency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20961)
- [`audio\ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20974)
- [`audio\ma_waveform_set_type`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20987)
- [`audio\ma_waveform_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L21000)


<a id="family-audio-midi"></a>
### Сообщения MIDI

| Аргументы | Назначение и использование |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI-файл, буфер размером `size` байтов или поток чтения. |
| `first_message`, `f` | Начало списка разобранных сообщений MIDI. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Выходная статистика: каналы, программы, ноты; времена — в миллисекундах. |
| `set_tempo_message` | Сообщение MIDI tempo; результат — микросекунды на четвертную ноту. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L468)
- [`audio\tml_get_info`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L480)
- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L497)
- [`audio\tml_load`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L509)
- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L521)
- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L533)
- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L546)

<a id="example-capi_8f224458342e90f4"></a>
#### Пример: `audio\tml_load_memory`

Отклонение 14 нулевых байтов как неверного заголовка MThd.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_TinySoundFont\capi_8f224458342e90f4(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `buffer` | Ровно 14 доступных для чтения нулевых байтов. |
| `size` | `14` — Фактическое число входных байтов. |

Условия примера:

- Вызову требуется скомпилированная и подключённая реализация TML, сопровождающая синтезатор TSF.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx#L75)


<a id="family-audio-soundfont"></a>
### Инструменты SoundFont

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | Загруженный SoundFont и состояние его голосов/каналов. |
| `channel`, `bank`, `preset_number`, `preset_index` | Канал синтезатора, банк и номер программы либо индекс preset в файле. |
| `key`, `vel`, `controller`, `control_value` | MIDI-нота, нормированная скорость нажатия `vel` (0–1), номер контроллера и его значение. |
| `buffer`, `samples` | Выходной PCM-буфер и число кадров; размер буфера учитывает моно/стереорежим. |
| `pan`, `pitch_range`, `pitch_wheel`, `tuning`, `volume` | Панорама (0–1), диапазон pitch bend в полутонах, значение pitch wheel, настройка строя и линейная громкость канала. |

- [`audio\tsf_active_voice_count`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L558)
- [`audio\tsf_bank_get_presetname`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L570)
- [`audio\tsf_bank_note_off`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L584)
- [`audio\tsf_bank_note_on`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L599)
- [`audio\tsf_channel_get_pan`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L615)
- [`audio\tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L628)
- [`audio\tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L641)
- [`audio\tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L654)
- [`audio\tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L667)
- [`audio\tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L680)
- [`audio\tsf_channel_get_tuning`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L693)
- [`audio\tsf_channel_get_volume`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L706)
- [`audio\tsf_channel_midi_control`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L719)
- [`audio\tsf_channel_note_off`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L734)
- [`audio\tsf_channel_note_off_all`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L748)
- [`audio\tsf_channel_note_on`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L761)
- [`audio\tsf_channel_set_bank`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L776)
- [`audio\tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L790)
- [`audio\tsf_channel_set_pan`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L805)
- [`audio\tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L819)
- [`audio\tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L833)
- [`audio\tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L847)
- [`audio\tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L861)
- [`audio\tsf_channel_set_sustain`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L876)
- [`audio\tsf_channel_set_tuning`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L890)
- [`audio\tsf_channel_set_volume`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L904)
- [`audio\tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L918)
- [`audio\tsf_close`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L931)
- [`audio\tsf_copy`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L943)
- [`audio\tsf_get_presetcount`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L955)
- [`audio\tsf_get_presetindex`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L967)
- [`audio\tsf_get_presetname`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L981)
- [`audio\tsf_load`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L994)
- [`audio\tsf_load_filename`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1006)
- [`audio\tsf_load_memory`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1018)
- [`audio\tsf_note_off`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1031)
- [`audio\tsf_note_off_all`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1045)
- [`audio\tsf_note_on`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1057)
- [`audio\tsf_render_float`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1072)
- [`audio\tsf_render_short`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1087)
- [`audio\tsf_reset`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1102)
- [`audio\tsf_set_max_voices`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1114)
- [`audio\tsf_set_output`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1127)
- [`audio\tsf_set_volume`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L1142)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
