# Synthesis and instruments

Synthesis and instruments — the miniaudio and TinySoundFont libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Waveform and noise generators produce PCM from signal parameters. A SoundFont synthesizer also uses an instrument bank and note events: program selection, note start, parameter changes and note end precede rendering an audio block.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| TinySoundFont | [Help](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_TinySoundFont.lm3) | TinySoundFont synthesizes SoundFont audio and its companion TinyMidiLoader parses MIDI messages from memory or streams. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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
### MIDI messages

| Arguments | Meaning and use |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI file, a `size`-byte buffer or a read stream. |
| `first_message`, `f` | Head of the parsed MIDI message list. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Output statistics: channels, programs and notes; times are in milliseconds. |
| `set_tempo_message` | MIDI tempo message; the result is microseconds per quarter note. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L468)
- [`audio\tml_get_info`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L480)
- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L497)
- [`audio\tml_load`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L509)
- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L521)
- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L533)
- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/media_TinySoundFont.lm3#L546)

<a id="example-capi_8f224458342e90f4"></a>
#### Example: `audio\tml_load_memory`

Reject fourteen zero bytes as an invalid MThd header.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `buffer` | Exactly 14 readable bytes, all zero. |
| `size` | `14` — Actual input byte count. |

Conditions of this example:

- This call requires the companion TML implementation to be compiled and admitted, not only the TSF synthesizer.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx#L75)


<a id="family-audio-soundfont"></a>
### SoundFont instruments

| Arguments | Meaning and use |
| --- | --- |
| `f` | Loaded SoundFont and its voice/channel state. |
| `channel`, `bank`, `preset_number`, `preset_index` | Synthesizer channel, bank/program number or preset index in the file. |
| `key`, `vel`, `controller`, `control_value` | MIDI note, normalized note velocity `vel` (0–1), controller number and value. |
| `buffer`, `samples` | Output PCM buffer and frame count; buffer size must account for mono/stereo mode. |
| `pan`, `pitch_range`, `pitch_wheel`, `tuning`, `volume` | Pan (0–1), pitch-bend range in semitones, pitch-wheel value, tuning and linear channel volume. |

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


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
