# Data over audio

Data over audio — the Quiet library.

[All operator groups](../operators.en.md)

Group: `audio\modem`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Quiet | [Help](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_quiet.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_quiet.lmx) |

## Contents

- [Signal generation and transmission](#purpose-transmit)
- [Signal reception and decoding](#purpose-receive)
- [Frames, synchronization and errors](#purpose-framing)
- [Modem contexts and options](#purpose-configuration)

<a id="purpose-transmit"></a>
## Signal generation and transmission

- [`audio\modem\constrained_write`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L47)
- [`audio\modem\demodulator_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L52)
- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L53)
- [`audio\modem\demodulator_flush`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L54)
- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L55)
- [`audio\modem\demodulator_recv`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L56)
- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L57)
- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L58)
- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L59)
- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L60)
- [`audio\modem\modulator_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L61)
- [`audio\modem\modulator_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L62)
- [`audio\modem\modulator_emit`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L63) — modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples
- [`audio\modem\modulator_flush`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L64)
- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L65)
- [`audio\modem\modulator_reset`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L66)
- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L67)
- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L68)
- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L89) — Clamp frame length to largest possible for sample length
- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L90)
- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L91)
- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L92)
- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L93)
- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L94) — Retrieve encoder frame length
- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L95) — Get encoder profile from file
- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L96) — Get encoder profile from filename
- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L97) — Get encoder profile from string
- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L98)
- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L99) — Send a single frame
- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L100) — Set blocking mode of quiet_encoder_send
- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L101) — Set blocking mode of quiet_encoder_emit
- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L102) — Set nonblocking mode of quiet_encoder_emit
- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L103) — Set nonblocking mode of quiet_encoder_send
- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L121)
- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L122)
- [`audio\modem\ring_write`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L123)
- [`audio\modem\ring_write_partial`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L124)
- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L125)
- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L126)
- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L127)
- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L128)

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

[Example and result check](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx)

<a id="purpose-receive"></a>
## Signal reception and decoding

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L48)
- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L49)
- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L50)
- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L51)
- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L70)
- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L71)
- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L72) — Feed received sound samples to decoder
- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L73) — Fetch stats from last call to quiet_decoder_consume
- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L74)
- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L75)
- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L76)
- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L77)
- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L78) — Flush existing state through decoder
- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L79) — Check if a frame is likely being received
- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L80) — Get decoder profile from file
- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L81) — Get decoder profile from filename
- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L82) — Get decoder profile from string
- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L83) — Try to receive a single frame
- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L84)
- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L85) — Set blocking mode of quiet_decoder_recv
- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L86) — Set nonblocking mode of quiet_decoder_recv
- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L87)
- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L88)
- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L109)
- [`audio\modem\ring_read`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L116)
- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L117)
- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L118)
- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L119)
- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L120)

<a id="purpose-framing"></a>
## Frames, synchronization and errors

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L104) — Get last error set by libquiet
- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L108)

<a id="purpose-configuration"></a>
## Modem contexts and options

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L69)
- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L105) — Get list of profile keys from file
- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L106) — Get list of profile keys from filename
- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L107) — Get list of profile keys from string
- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L110)
- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L111)
- [`audio\modem\ring_close`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L112)
- [`audio\modem\ring_create`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L113)
- [`audio\modem\ring_destroy`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L114)
- [`audio\modem\ring_is_closed`](../../docs/core_catalog/catalog/acoustic_quiet.lmx#L115)

[All operator groups](../operators.en.md)
