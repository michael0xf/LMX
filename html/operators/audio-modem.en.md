# Data over audio

Data over audio — the Quiet library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\modem`.

An audio modem carries byte frames as sound. A profile specifies modulation and coding parameters; the encoder accepts bytes and emits samples, while the decoder accepts samples and emits recovered frames. Both objects retain state between blocks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Quiet | [Help](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L66977) | Encode and decode data frames as audio samples using configurable modem profiles. |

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

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L68523)
- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L68528)
- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68529)
- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L68530)
- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L68531)
- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L68532)
- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L68533)
- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L68534)
- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L68535)
- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L68536)
- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L68537)
- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68538)
- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L68539) — modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples
- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L68540)
- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L68541)
- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L68542)
- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L68543)
- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L68544)
- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L68565) — Clamp frame length to largest possible for sample length
- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L68566)
- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L68567)
- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68568)
- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L68569)
- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L68570) — Retrieve encoder frame length
- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L68571) — Get encoder profile from file
- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L68572) — Get encoder profile from filename
- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L68573) — Get encoder profile from string
- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L68574)
- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L68575) — Send a single frame
- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68576) — Set blocking mode of quiet_encoder_send
- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68577) — Set blocking mode of quiet_encoder_emit
- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68578) — Set nonblocking mode of quiet_encoder_emit
- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68579) — Set nonblocking mode of quiet_encoder_send
- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68597)
- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68598)
- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/audio.lm2#L68599)
- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L68600)
- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L68601)
- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L68602)
- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L68603)
- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L68604)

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

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L68524)
- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L68525)
- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L68526)
- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L68527)
- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L68546)
- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L68547)
- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L68548) — Feed received sound samples to decoder
- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L68549) — Fetch stats from last call to quiet_decoder_consume
- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L68550)
- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68551)
- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L68552)
- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L68553)
- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L68554) — Flush existing state through decoder
- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L68555) — Check if a frame is likely being received
- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L68556) — Get decoder profile from file
- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L68557) — Get decoder profile from filename
- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L68558) — Get decoder profile from string
- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L68559) — Try to receive a single frame
- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L68560)
- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68561) — Set blocking mode of quiet_decoder_recv
- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68562) — Set nonblocking mode of quiet_decoder_recv
- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68563)
- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68564)
- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L68585)
- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/audio.lm2#L68592)
- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L68593)
- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L68594)
- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L68595)
- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L68596)

<a id="purpose-framing"></a>
## Frames, synchronization and errors

**Arguments:** `err` — Error code to store; the no-argument getter returns the last error.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/audio.lm2#L68580) — Get last error set by libquiet
- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L68584)

<a id="purpose-configuration"></a>
## Modem contexts and options

| Arguments | Meaning and use |
| --- | --- |
| `r`, `p`, `adv` | Ring buffer, available region and byte count for advancing a position. |
| `src`, `dst`, `length` | Source/destination buffers and copy length in bytes. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Profile source, number of discovered keys and modem options. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L68545)
- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L68581) — Get list of profile keys from file
- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L68582) — Get list of profile keys from filename
- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L68583) — Get list of profile keys from string
- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L68586)
- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L68587)
- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/audio.lm2#L68588)
- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/audio.lm2#L68589)
- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L68590)
- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L68591)

[All operator groups](../operators.en.md)
