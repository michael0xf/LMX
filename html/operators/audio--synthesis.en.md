# Synthesis and instruments

Synthesis and instruments — the miniaudio and TinySoundFont libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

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
### MIDI messages

- `audio\tml_free`
- `audio\tml_get_info`
- `audio\tml_get_tempo_value`
- `audio\tml_load`
- `audio\tml_load_filename`
- `audio\tml_load_memory`
- `audio\tml_load_tsf_stream`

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


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
