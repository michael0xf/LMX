# Data over audio

Data over audio — the Quiet library.

[All operator groups](../operators.en.md)

Group: `audio\modem`.

An audio modem carries byte frames as sound. A profile specifies modulation and coding parameters; the encoder accepts bytes and emits samples, while the decoder accepts samples and emits recovered frames. Both objects retain state between blocks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Quiet | [Help](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_quiet.lm3) | Encode and decode data frames as audio samples using configurable modem profiles. |

## Contents

- [Signal generation and transmission](#purpose-transmit)
- [Signal reception and decoding](#purpose-receive)
- [Frames, synchronization and errors](#purpose-framing)
- [Modem contexts and options](#purpose-configuration)

<a id="purpose-transmit"></a>
## Signal generation and transmission

Payload size and profile parameters define the frame. Supply data to the encoder, then retrieve the generated audio samples.

- `audio\modem\constrained_write`
- `audio\modem\demodulator_create`
- `audio\modem\demodulator_destroy`
- `audio\modem\demodulator_flush`
- `audio\modem\demodulator_flush_symbol_len`
- `audio\modem\demodulator_recv`
- `audio\modem\encoder_fillsymbols`
- `audio\modem\encoder_is_assembled`
- `audio\modem\encoder_modem_create`
- `audio\modem\encoder_ofdm_create`
- `audio\modem\modulator_create`
- `audio\modem\modulator_destroy`
- `audio\modem\modulator_emit` — modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples
- `audio\modem\modulator_flush`
- `audio\modem\modulator_flush_sample_len`
- `audio\modem\modulator_reset`
- `audio\modem\modulator_sample_len`
- `audio\modem\modulator_symbol_len`
- `audio\modem\quiet_encoder_clamp_frame_len` — Clamp frame length to largest possible for sample length
- `audio\modem\quiet_encoder_close`
- `audio\modem\quiet_encoder_create`
- `audio\modem\quiet_encoder_destroy`
- `audio\modem\quiet_encoder_emit`
- `audio\modem\quiet_encoder_get_frame_len` — Retrieve encoder frame length
- `audio\modem\quiet_encoder_profile_file` — Get encoder profile from file
- `audio\modem\quiet_encoder_profile_filename` — Get encoder profile from filename
- `audio\modem\quiet_encoder_profile_str` — Get encoder profile from string
- `audio\modem\quiet_encoder_sample_len`
- `audio\modem\quiet_encoder_send` — Send a single frame
- `audio\modem\quiet_encoder_set_blocking` — Set blocking mode of quiet_encoder_send
- `audio\modem\quiet_encoder_set_emit_blocking` — Set blocking mode of quiet_encoder_emit
- `audio\modem\quiet_encoder_set_emit_nonblocking` — Set nonblocking mode of quiet_encoder_emit
- `audio\modem\quiet_encoder_set_nonblocking` — Set nonblocking mode of quiet_encoder_send
- `audio\modem\ring_set_writer_blocking`
- `audio\modem\ring_set_writer_nonblocking`
- `audio\modem\ring_write`
- `audio\modem\ring_write_partial`
- `audio\modem\ring_write_partial_commit`
- `audio\modem\ring_write_partial_init`
- `audio\modem\ring_writer_lock`
- `audio\modem\ring_writer_unlock`

<a id="example-capi_c3ffab0581b752ae"></a>
### Example: `audio\modem\quiet_encoder_get_frame_len`

Inspect the configured payload length of a prepared encoder.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_acoustic_quiet\capi_c3ffab0581b752ae(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `e` | A live quiet_encoder created from a valid profile with frame_len set to 64; no clamp operation has run. |

Conditions of this example:

- Prepare and own a valid encoder with frame_len = 64; use no audio device or PortAudio stream. Keep it alive until the query returns.

The example check expects: `64`.

[LMX example](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx#L61)


<a id="purpose-receive"></a>
## Signal reception and decoding

Feed successive portions of input audio to the same decoder. Read completed frames after enough samples have been processed.

- `audio\modem\decoder_max_len`
- `audio\modem\decoder_modem_create`
- `audio\modem\decoder_ofdm_create`
- `audio\modem\decoder_on_decode`
- `audio\modem\quiet_decoder_checksum_fails`
- `audio\modem\quiet_decoder_close`
- `audio\modem\quiet_decoder_consume` — Feed received sound samples to decoder
- `audio\modem\quiet_decoder_consume_stats` — Fetch stats from last call to quiet_decoder_consume
- `audio\modem\quiet_decoder_create`
- `audio\modem\quiet_decoder_destroy`
- `audio\modem\quiet_decoder_disable_stats`
- `audio\modem\quiet_decoder_enable_stats`
- `audio\modem\quiet_decoder_flush` — Flush existing state through decoder
- `audio\modem\quiet_decoder_frame_in_progress` — Check if a frame is likely being received
- `audio\modem\quiet_decoder_profile_file` — Get decoder profile from file
- `audio\modem\quiet_decoder_profile_filename` — Get decoder profile from filename
- `audio\modem\quiet_decoder_profile_str` — Get decoder profile from string
- `audio\modem\quiet_decoder_recv` — Try to receive a single frame
- `audio\modem\quiet_decoder_recv_stats`
- `audio\modem\quiet_decoder_set_blocking` — Set blocking mode of quiet_decoder_recv
- `audio\modem\quiet_decoder_set_nonblocking` — Set nonblocking mode of quiet_decoder_recv
- `audio\modem\quiet_decoder_set_stats_blocking`
- `audio\modem\quiet_decoder_set_stats_nonblocking`
- `audio\modem\ring_advance_reader`
- `audio\modem\ring_read`
- `audio\modem\ring_reader_lock`
- `audio\modem\ring_reader_unlock`
- `audio\modem\ring_set_reader_blocking`
- `audio\modem\ring_set_reader_nonblocking`

<a id="purpose-framing"></a>
## Frames, synchronization and errors

- `audio\modem\quiet_get_last_error` — Get last error set by libquiet
- `audio\modem\quiet_set_last_error`

<a id="purpose-configuration"></a>
## Modem contexts and options

- `audio\modem\ofdm_subcarriers_create`
- `audio\modem\quiet_profile_keys_file` — Get list of profile keys from file
- `audio\modem\quiet_profile_keys_filename` — Get list of profile keys from filename
- `audio\modem\quiet_profile_keys_str` — Get list of profile keys from string
- `audio\modem\ring_calculate_advance`
- `audio\modem\ring_calculate_distance`
- `audio\modem\ring_close`
- `audio\modem\ring_create`
- `audio\modem\ring_destroy`
- `audio\modem\ring_is_closed`

[All operator groups](../operators.en.md)
