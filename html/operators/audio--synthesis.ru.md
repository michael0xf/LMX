# Синтез и музыкальные инструменты

Синтез и музыкальные инструменты — библиотеки miniaudio и TinySoundFont.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Генераторы волн и шума создают PCM по параметрам сигнала. SoundFont-синтезатор дополнительно использует банк инструментов и события нот: выбор программы, начало ноты, изменение параметров и завершение ноты предшествуют получению блока звука.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySoundFont | [Справка](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4) | TinySoundFont синтезирует звук SoundFont; сопутствующий TinyMidiLoader разбирает MIDI-сообщения из памяти или потоков. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43634)
- [`audio\ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48358)
- [`audio\ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L48098)
- [`audio\ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48565)
- [`audio\ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47007)
- [`audio\ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L43741)
- [`audio\ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L45033)
- [`audio\ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L45044)
- [`audio\ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50346)
- [`audio\ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43399)
- [`audio\ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L48717)
- [`audio\ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47051)
- [`audio\ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45289)
- [`audio\ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L43752)
- [`audio\ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L43768)
- [`audio\ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L43779)
- [`audio\ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L45305)
- [`audio\ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51291)
- [`audio\ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43508)
- [`audio\ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L48722)
- [`audio\ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47056)
- [`audio\ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45294)
- [`audio\ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L43757)
- [`audio\ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L43784)
- [`audio\ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L45310)
- [`audio\ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L45321)
- [`audio\ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51296)


<a id="family-audio-midi"></a>
### Сообщения MIDI

| Аргументы | Назначение и использование |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI-файл, буфер размером `size` байтов или поток чтения. |
| `first_message`, `f` | Начало списка разобранных сообщений MIDI. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Выходная статистика: каналы, программы, ноты; времена — в миллисекундах. |
| `set_tempo_message` | Сообщение MIDI tempo; результат — микросекунды на четвертную ноту. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/audio.lm2#L385)
- [`audio\tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L445)
- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L455)
- [`audio\tml_load`](../../docs/core_catalog/bindings/audio.lm2#L465)
- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L425)
- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L23)
- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L470)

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

- [`audio\tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L390)
- [`audio\tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L168)
- [`audio\tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L286)
- [`audio\tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L327)
- [`audio\tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L39)
- [`audio\tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L44)
- [`audio\tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L49)
- [`audio\tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L54)
- [`audio\tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L59)
- [`audio\tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L64)
- [`audio\tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L69)
- [`audio\tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L74)
- [`audio\tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L312)
- [`audio\tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L209)
- [`audio\tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L79)
- [`audio\tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L259)
- [`audio\tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L185)
- [`audio\tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L299)
- [`audio\tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L119)
- [`audio\tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L131)
- [`audio\tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L221)
- [`audio\tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L233)
- [`audio\tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L341)
- [`audio\tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L197)
- [`audio\tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L143)
- [`audio\tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L155)
- [`audio\tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L84)
- [`audio\tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L395)
- [`audio\tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L400)
- [`audio\tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L405)
- [`audio\tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L173)
- [`audio\tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L106)
- [`audio\tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L475)
- [`audio\tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L430)
- [`audio\tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L28)
- [`audio\tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L245)
- [`audio\tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L410)
- [`audio\tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L272)
- [`audio\tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L369)
- [`audio\tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L374)
- [`audio\tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L415)
- [`audio\tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L95)
- [`audio\tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L355)
- [`audio\tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L11)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
