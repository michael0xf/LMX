# Synthesis and instruments

Synthesis and instruments — the miniaudio and TinySoundFont libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Waveform and noise generators produce PCM from signal parameters. A SoundFont synthesizer also uses an instrument bank and note events: program selection, note start, parameter changes and note end precede rendering an audio block.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| TinySoundFont | [Help](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L7) | TinySoundFont synthesizes SoundFont audio and its companion TinyMidiLoader parses MIDI messages from memory or streams. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-synthesis"></a>
## Synthesis and instruments


<a id="family-audio-waveform"></a>
### Waveforms and noise

| Arguments | Meaning and use |
| --- | --- |
| `pWaveform`, `pNoise`, `pConfig` | Generator state and settings. |
| `format`, `channels`, `sampleRate` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |
| `type`, `frequency`, `amplitude`, `dutyCycle`, `seed` | Waveform/noise type, frequency in Hz, amplitude, pulse duty cycle and noise seed. |
| `pFramesOut`, `frameCount`, `pFramesRead`, `frameIndex` | Output PCM buffer, requested/returned frame counts and frame position. |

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
### MIDI messages

| Arguments | Meaning and use |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI file, a `size`-byte buffer or a read stream. |
| `first_message`, `f` | Head of the parsed MIDI message list. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Output statistics: channels, programs and notes; times are in milliseconds. |
| `set_tempo_message` | MIDI tempo message; the result is microseconds per quarter note. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/audio.lm2#L70939)
- [`audio\tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L70940)
- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L70941)
- [`audio\tml_load`](../../docs/core_catalog/bindings/audio.lm2#L70942)
- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L70943)
- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L70944)
- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L70945)

<a id="example-capi_8f224458342e90f4"></a>
#### Example: `audio\tml_load_memory`

Reject fourteen zero bytes as an invalid MThd header.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `buffer` | Exactly 14 readable bytes, all zero. |
| `size` | `14` — Actual input byte count. |

Conditions of this example:

- This call requires the companion TML implementation to be compiled and admitted, not only the TSF synthesizer.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx#L76)


<a id="family-audio-soundfont"></a>
### SoundFont instruments

| Arguments | Meaning and use |
| --- | --- |
| `f` | Loaded SoundFont and its voice/channel state. |
| `channel`, `bank`, `preset_number`, `preset_index` | Synthesizer channel, bank/program number or preset index in the file. |
| `key`, `vel`, `controller`, `control_value` | MIDI note, normalized note velocity `vel` (0–1), controller number and value. |
| `buffer`, `samples` | Output PCM buffer and frame count; buffer size must account for mono/stereo mode. |
| `pan`, `pitch_range`, `pitch_wheel`, `tuning`, `volume` | Pan (0–1), pitch-bend range in semitones, pitch-wheel value, tuning and linear channel volume. |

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


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
