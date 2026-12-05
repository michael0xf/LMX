# Synthesis and instruments

Synthesis and instruments — the miniaudio and TinySoundFont libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Waveform and noise generators produce PCM from signal parameters. A SoundFont synthesizer also uses an instrument bank and note events: program selection, note start, parameter changes and note end precede rendering an audio block.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| TinySoundFont | [Help](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4) | TinySoundFont synthesizes SoundFont audio and its companion TinyMidiLoader parses MIDI messages from memory or streams. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L43170) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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
### MIDI messages

| Arguments | Meaning and use |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI file, a `size`-byte buffer or a read stream. |
| `first_message`, `f` | Head of the parsed MIDI message list. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Output statistics: channels, programs and notes; times are in milliseconds. |
| `set_tempo_message` | MIDI tempo message; the result is microseconds per quarter note. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/audio.lm2#L385)
- [`audio\tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L445)
- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L455)
- [`audio\tml_load`](../../docs/core_catalog/bindings/audio.lm2#L465)
- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L425)
- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L23)
- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L470)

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


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
