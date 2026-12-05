# TinySoundFont

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

<a id="library-media-tinysoundfont"></a>
## TinySoundFont

TinySoundFont synthesizes SoundFont audio and its companion TinyMidiLoader parses MIDI messages from memory or streams.

[Library help](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/media_TinySoundFont.lm3) · [Operation catalog](../../docs/core_catalog/catalog/media_TinySoundFont.lmx)

### Example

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

Expected value used by the example check: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/media_TinySoundFont.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `tinysoundfont/tml.h`

| Operation | Reference and C signature |
| --- | --- |
| [`audio\tml_free`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tml.h#L141) | `TMLDEF void tml_free ( tml_message * f )` |
| [`audio\tml_get_info`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tml.h#L135) | `TMLDEF int tml_get_info ( tml_message * first_message , int * used_channels , int * used_programs , int * total_notes , unsigned int * time_first_note , unsigned int * time_length )` |
| [`audio\tml_get_tempo_value`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tml.h#L138) | `TMLDEF int tml_get_tempo_value ( tml_message * set_tempo_message )` |
| [`audio\tml_load`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tml.h#L154) | `TMLDEF tml_message * tml_load ( struct tml_stream * stream )` |
| [`audio\tml_load_filename`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tml.h#L121) | `TMLDEF tml_message * tml_load_filename ( const char * filename )` |
| [`audio\tml_load_memory`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tml.h#L125) | `TMLDEF tml_message * tml_load_memory ( const void * buffer , int size )` |
| [`audio\tml_load_tsf_stream`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tml.h#L158) | `TMLDEF tml_message * tml_load_tsf_stream ( struct tsf_stream * stream )` |

#### `tinysoundfont/tsf.h`

| Operation | Reference and C signature |
| --- | --- |
| [`audio\tsf_active_voice_count`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L187) | `TSFDEF int tsf_active_voice_count ( tsf * f )` |
| [`audio\tsf_bank_get_presetname`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L114) | `TSFDEF const char * tsf_bank_get_presetname ( const tsf * f , int bank , int preset_number )` |
| [`audio\tsf_bank_note_off`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L181) | `TSFDEF int tsf_bank_note_off ( tsf * f , int bank , int preset_number , int key )` |
| [`audio\tsf_bank_note_on`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L176) | `TSFDEF int tsf_bank_note_on ( tsf * f , int bank , int preset_number , int key , float vel )` |
| [`audio\tsf_channel_get_pan`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L241) | `TSFDEF float tsf_channel_get_pan ( tsf * f , int channel )` |
| [`audio\tsf_channel_get_pitchrange`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L244) | `TSFDEF float tsf_channel_get_pitchrange ( tsf * f , int channel )` |
| [`audio\tsf_channel_get_pitchwheel`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L243) | `TSFDEF int tsf_channel_get_pitchwheel ( tsf * f , int channel )` |
| [`audio\tsf_channel_get_preset_bank`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L239) | `TSFDEF int tsf_channel_get_preset_bank ( tsf * f , int channel )` |
| [`audio\tsf_channel_get_preset_index`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L238) | `TSFDEF int tsf_channel_get_preset_index ( tsf * f , int channel )` |
| [`audio\tsf_channel_get_preset_number`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L240) | `TSFDEF int tsf_channel_get_preset_number ( tsf * f , int channel )` |
| [`audio\tsf_channel_get_tuning`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L245) | `TSFDEF float tsf_channel_get_tuning ( tsf * f , int channel )` |
| [`audio\tsf_channel_get_volume`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L242) | `TSFDEF float tsf_channel_get_volume ( tsf * f , int channel )` |
| [`audio\tsf_channel_midi_control`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L235) | `TSFDEF int tsf_channel_midi_control ( tsf * f , int channel , int controller , int control_value )` |
| [`audio\tsf_channel_note_off`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L229) | `TSFDEF void tsf_channel_note_off ( tsf * f , int channel , int key )` |
| [`audio\tsf_channel_note_off_all`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L230) | `TSFDEF void tsf_channel_note_off_all ( tsf * f , int channel )` |
| [`audio\tsf_channel_note_on`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L228) | `TSFDEF int tsf_channel_note_on ( tsf * f , int channel , int key , float vel )` |
| [`audio\tsf_channel_set_bank`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L214) | `TSFDEF int tsf_channel_set_bank ( tsf * f , int channel , int bank )` |
| [`audio\tsf_channel_set_bank_preset`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L215) | `TSFDEF int tsf_channel_set_bank_preset ( tsf * f , int channel , int bank , int preset_number )` |
| [`audio\tsf_channel_set_pan`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L216) | `TSFDEF int tsf_channel_set_pan ( tsf * f , int channel , float pan )` |
| [`audio\tsf_channel_set_pitchrange`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L219) | `TSFDEF int tsf_channel_set_pitchrange ( tsf * f , int channel , float pitch_range )` |
| [`audio\tsf_channel_set_pitchwheel`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L218) | `TSFDEF int tsf_channel_set_pitchwheel ( tsf * f , int channel , int pitch_wheel )` |
| [`audio\tsf_channel_set_presetindex`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L212) | `TSFDEF int tsf_channel_set_presetindex ( tsf * f , int channel , int preset_index )` |
| [`audio\tsf_channel_set_presetnumber`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L213) | `TSFDEF int tsf_channel_set_presetnumber ( tsf * f , int channel , int preset_number , int flag_mididrums CPP_DEFAULT0 )` |
| [`audio\tsf_channel_set_sustain`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L221) | `TSFDEF int tsf_channel_set_sustain ( tsf * f , int channel , int flag_sustain )` |
| [`audio\tsf_channel_set_tuning`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L220) | `TSFDEF int tsf_channel_set_tuning ( tsf * f , int channel , float tuning )` |
| [`audio\tsf_channel_set_volume`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L217) | `TSFDEF int tsf_channel_set_volume ( tsf * f , int channel , float volume )` |
| [`audio\tsf_channel_sounds_off_all`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L231) | `TSFDEF void tsf_channel_sounds_off_all ( tsf * f , int channel )` |
| [`audio\tsf_close`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L99) | `TSFDEF void tsf_close ( tsf * f )` |
| [`audio\tsf_copy`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L96) | `TSFDEF tsf * tsf_copy ( tsf * f )` |
| [`audio\tsf_get_presetcount`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L108) | `TSFDEF int tsf_get_presetcount ( const tsf * f )` |
| [`audio\tsf_get_presetindex`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L105) | `TSFDEF int tsf_get_presetindex ( const tsf * f , int bank , int preset_number )` |
| [`audio\tsf_get_presetname`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L111) | `TSFDEF const char * tsf_get_presetname ( const tsf * f , int preset_index )` |
| [`audio\tsf_load`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L90) | `TSFDEF tsf * tsf_load ( struct tsf_stream * stream )` |
| [`audio\tsf_load_filename`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L70) | `TSFDEF tsf * tsf_load_filename ( const char * filename )` |
| [`audio\tsf_load_memory`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L74) | `TSFDEF tsf * tsf_load_memory ( const void * buffer , int size )` |
| [`audio\tsf_note_off`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L180) | `TSFDEF void tsf_note_off ( tsf * f , int preset_index , int key )` |
| [`audio\tsf_note_off_all`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L184) | `TSFDEF void tsf_note_off_all ( tsf * f )` |
| [`audio\tsf_note_on`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L175) | `TSFDEF int tsf_note_on ( tsf * f , int preset_index , int key , float vel )` |
| [`audio\tsf_render_float`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L196) | `TSFDEF void tsf_render_float ( tsf * f , float * buffer , int samples , int flag_mixing CPP_DEFAULT0 )` |
| [`audio\tsf_render_short`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L195) | `TSFDEF void tsf_render_short ( tsf * f , short * buffer , int samples , int flag_mixing CPP_DEFAULT0 )` |
| [`audio\tsf_reset`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L102) | `TSFDEF void tsf_reset ( tsf * f )` |
| [`audio\tsf_set_max_voices`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L165) | `TSFDEF int tsf_set_max_voices ( tsf * f , int max_voices )` |
| [`audio\tsf_set_output`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L154) | `TSFDEF void tsf_set_output ( tsf * f , enum TSFOutputMode outputmode , int samplerate , float global_gain_db CPP_DEFAULT0 )` |
| [`audio\tsf_set_volume`](../../third_party/lmx_c99_compact/vendor/tinysoundfont/tsf.h#L158) | `TSFDEF void tsf_set_volume ( tsf * f , float global_gain )` |

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
