# Data over audio

Data over audio — the Quiet library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\modem`.

An audio modem carries byte frames as sound. A profile specifies modulation and coding parameters; the encoder accepts bytes and emits samples, while the decoder accepts samples and emits recovered frames. Both objects retain state between blocks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Quiet | [Help](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L59760) | Encode and decode data frames as audio samples using configurable modem profiles. |

## Contents

- [Signal generation and transmission](#purpose-transmit)
- [Signal reception and decoding](#purpose-receive)
- [Frames, synchronization and errors](#purpose-framing)
- [Modem contexts and options](#purpose-configuration)

<a id="purpose-transmit"></a>
## Signal generation and transmission

Payload size and profile parameters define the frame. Supply data to the encoder, then retrieve the generated audio samples.

| Arguments | Meaning and use |
| --- | --- |
| `e`, `m`, `r`, `opt` | Encoder, modulator or ring buffer and transmission-profile settings. |
| `src`, `src_len`, `dst`, `dest_len`, `buf`, `len`, `requested_length` | Payload byte buffers and their sizes/capacities; send submits bytes to the encoder. |
| `symbols`, `symbol_len`, `samples`, `sample_len` | Modulation symbols, audio samples and their respective array sizes. |
| `sample_rate` | Audio sample rate in Hz. |
| `sec`, `nano` | Wait timeout: seconds and nanoseconds. |

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L60044)
- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L60315)
- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60081)
- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L60158)
- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L60086)
- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L59893)
- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L59981)
- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L60168)
- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L60352)
- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L60357)
- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L60320)
- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60284)
- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L59906) — modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples
- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L60305)
- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L60289)
- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L60294)
- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L60014)
- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L60003)
- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L59992) — Clamp frame length to largest possible for sample length
- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L60173)
- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L59772)
- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60178)
- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L59838)
- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L60183) — Retrieve encoder frame length
- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L60220) — Get encoder profile from file
- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L60247) — Get encoder profile from filename
- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L60274) — Get encoder profile from string
- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L59970)
- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L59826) — Send a single frame
- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59936) — Set blocking mode of quiet_encoder_send
- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59941) — Set blocking mode of quiet_encoder_emit
- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60188) — Set nonblocking mode of quiet_encoder_emit
- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60193) — Set nonblocking mode of quiet_encoder_send
- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59958)
- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60397)
- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/audio.lm2#L59850)
- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L59855)
- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L60402)
- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L60030)
- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L60407)
- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L60412)

<a id="example-capi_c3ffab0581b752ae"></a>
### Example: `audio\modem\quiet_encoder_get_frame_len`

Inspect the configured payload length of a prepared encoder.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\modem\quiet\prepared\quiet_encoder_get_frame_len(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `e` | A live quiet_encoder created from a valid profile with frame_len set to 64; no clamp operation has run. |

Conditions of this example:

- Prepare and own a valid encoder with frame_len = 64; use no audio device or PortAudio stream. Keep it alive until the query returns.

The example check expects: `64`.

[LMX example](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx#L62)


<a id="purpose-receive"></a>
## Signal reception and decoding

Feed successive portions of input audio to the same decoder. Read completed frames after enough samples have been processed.

| Arguments | Meaning and use |
| --- | --- |
| `d`, `r`, `opt` | Decoder/ring buffer and reception-profile settings. |
| `samplebuf`, `sample_len`, `sample_rate` | Input audio samples, their count and sample rate in Hz. |
| `len`, `payload`, `payload_len` | Received-byte buffer, capacity or payload length. |
| `header`, `header_valid`, `payload_valid`, `stats` | Header, validation flags and received-frame statistics. |
| `sec`, `nano` | Wait timeout in seconds and nanoseconds. |

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L60076)
- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L60336)
- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L60341)
- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L59789)
- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L60091)
- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L60096)
- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L59814) — Feed received sound samples to decoder
- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L60147) — Fetch stats from last call to quiet_decoder_consume
- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L59767)
- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60101)
- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L60106)
- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L60111)
- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L60116) — Flush existing state through decoder
- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L60121) — Check if a frame is likely being received
- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L60215) — Get decoder profile from file
- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L60242) — Get decoder profile from filename
- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L60269) — Get decoder profile from string
- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L59802) — Try to receive a single frame
- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L60126)
- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59919) — Set blocking mode of quiet_decoder_recv
- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60131) — Set nonblocking mode of quiet_decoder_recv
- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59924)
- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60136)
- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L60025)
- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/audio.lm2#L59867)
- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L60382)
- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L60387)
- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L59953)
- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L60392)

<a id="purpose-framing"></a>
## Frames, synchronization and errors

**Arguments:** `err` — Error code to store; the no-argument getter returns the last error.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/audio.lm2#L60054) — Get last error set by libquiet
- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L60065)

<a id="purpose-configuration"></a>
## Modem contexts and options

| Arguments | Meaning and use |
| --- | --- |
| `r`, `p`, `adv` | Ring buffer, available region and byte count for advancing a position. |
| `src`, `dst`, `length` | Source/destination buffers and copy length in bytes. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Profile source, number of discovered keys and modem options. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L60325)
- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L60204) — Get list of profile keys from file
- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L60231) — Get list of profile keys from filename
- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L60258) — Get list of profile keys from string
- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L59879)
- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L60424)
- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/audio.lm2#L60367)
- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/audio.lm2#L60435)
- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L60372)
- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L60377)

[All operator groups](../operators.en.md)
