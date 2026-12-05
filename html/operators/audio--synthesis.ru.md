# Синтез и музыкальные инструменты

Синтез и музыкальные инструменты — библиотеки miniaudio и TinySoundFont.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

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

- `audio\ma_noise_config_init`
- `audio\ma_noise_get_heap_size`
- `audio\ma_noise_init`
- `audio\ma_noise_init_preallocated`
- `audio\ma_noise_read_pcm_frames`
- `audio\ma_noise_set_amplitude`
- `audio\ma_noise_set_seed`
- `audio\ma_noise_set_type`
- `audio\ma_noise_uninit`
- `audio\ma_pulsewave_config_init`
- `audio\ma_pulsewave_init`
- `audio\ma_pulsewave_read_pcm_frames`
- `audio\ma_pulsewave_seek_to_pcm_frame`
- `audio\ma_pulsewave_set_amplitude`
- `audio\ma_pulsewave_set_duty_cycle`
- `audio\ma_pulsewave_set_frequency`
- `audio\ma_pulsewave_set_sample_rate`
- `audio\ma_pulsewave_uninit`
- `audio\ma_waveform_config_init`
- `audio\ma_waveform_init`
- `audio\ma_waveform_read_pcm_frames`
- `audio\ma_waveform_seek_to_pcm_frame`
- `audio\ma_waveform_set_amplitude`
- `audio\ma_waveform_set_frequency`
- `audio\ma_waveform_set_sample_rate`
- `audio\ma_waveform_set_type`
- `audio\ma_waveform_uninit`


<a id="family-audio-midi"></a>
### Сообщения MIDI

- `audio\tml_free`
- `audio\tml_get_info`
- `audio\tml_get_tempo_value`
- `audio\tml_load`
- `audio\tml_load_filename`
- `audio\tml_load_memory`
- `audio\tml_load_tsf_stream`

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

- `audio\tsf_active_voice_count`
- `audio\tsf_bank_get_presetname`
- `audio\tsf_bank_note_off`
- `audio\tsf_bank_note_on`
- `audio\tsf_channel_get_pan`
- `audio\tsf_channel_get_pitchrange`
- `audio\tsf_channel_get_pitchwheel`
- `audio\tsf_channel_get_preset_bank`
- `audio\tsf_channel_get_preset_index`
- `audio\tsf_channel_get_preset_number`
- `audio\tsf_channel_get_tuning`
- `audio\tsf_channel_get_volume`
- `audio\tsf_channel_midi_control`
- `audio\tsf_channel_note_off`
- `audio\tsf_channel_note_off_all`
- `audio\tsf_channel_note_on`
- `audio\tsf_channel_set_bank`
- `audio\tsf_channel_set_bank_preset`
- `audio\tsf_channel_set_pan`
- `audio\tsf_channel_set_pitchrange`
- `audio\tsf_channel_set_pitchwheel`
- `audio\tsf_channel_set_presetindex`
- `audio\tsf_channel_set_presetnumber`
- `audio\tsf_channel_set_sustain`
- `audio\tsf_channel_set_tuning`
- `audio\tsf_channel_set_volume`
- `audio\tsf_channel_sounds_off_all`
- `audio\tsf_close`
- `audio\tsf_copy`
- `audio\tsf_get_presetcount`
- `audio\tsf_get_presetindex`
- `audio\tsf_get_presetname`
- `audio\tsf_load`
- `audio\tsf_load_filename`
- `audio\tsf_load_memory`
- `audio\tsf_note_off`
- `audio\tsf_note_off_all`
- `audio\tsf_note_on`
- `audio\tsf_render_float`
- `audio\tsf_render_short`
- `audio\tsf_reset`
- `audio\tsf_set_max_voices`
- `audio\tsf_set_output`
- `audio\tsf_set_volume`


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
