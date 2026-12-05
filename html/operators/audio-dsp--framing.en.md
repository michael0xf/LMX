# Frames and packet transmission

Frames and packet transmission — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A frame generator combines a header, payload and protection settings into a signal. A synchronizer receives samples, detects a frame and delivers decoded data together with validation results.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-framing"></a>
## Frames and packet transmission

Construct and recognize transmission frames and packets.


<a id="family-dsp-packet"></a>
### Packets and payload coding

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_p`, `_pkt`, `_packet`, `_msg`, `_msg_dec`, `_dec_msg_len` | Packetizer, encoded packet and source/decoded bytes; `_dec_msg_len` is payload length. |
| `_crc`, `_fec0`, `_fec1` | CRC type and two error-correction coding stages. |
| `_callback`, `_userdata` | Completed-frame callback and user data. |
| `_bps`, `_k`, `_m` | Bits per symbol, samples per symbol and filter delay in symbols. |

- [`audio\dsp\bpacketgen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23003)
- [`audio\dsp\bpacketgen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23019) — destroy bpacketgen object, freeing all internally-allocated memory
- [`audio\dsp\bpacketgen_encode`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23031) — Encode a raw message into a packet suitable for transmission
- [`audio\dsp\bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23045)
- [`audio\dsp\bpacketgen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23057) — print bpacketgen internals to stdout
- [`audio\dsp\bpacketgen_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23069) — re-create bpacketgen object from old object
- [`audio\dsp\bpacketsync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23086) — Create bpacketsync object, suitable for recovering data from a bpacketgen object
- [`audio\dsp\bpacketsync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23100) — destroy bpacketsync object, freeing all internally-allocated memory
- [`audio\dsp\bpacketsync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23112) — run synchronizer on array of input bytes
- [`audio\dsp\bpacketsync_execute_bit`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23126) — execute one bit at a time
- [`audio\dsp\bpacketsync_execute_byte`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23139) — run synchronizer on input byte
- [`audio\dsp\bpacketsync_execute_sym`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23152) — run synchronizer on input symbol
- [`audio\dsp\bpacketsync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23166) — print bpacketsync internals to stdout
- [`audio\dsp\bpacketsync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23178) — reset bpacketsync internal state
- [`audio\dsp\packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43957) — Compute the number of decoded bytes before packetizing
- [`audio\dsp\packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43972) — Compute the number of encoded bytes after packetizing
- [`audio\dsp\packetizer_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43987) — Copy object including all internal objects and state
- [`audio\dsp\packetizer_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43999)
- [`audio\dsp\packetizer_decode`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44014) — Execute the packetizer to decode an input message, return validity check of resulting data
- [`audio\dsp\packetizer_decode_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44028) — Execute the packetizer to decode an input message, return validity check of resulting data
- [`audio\dsp\packetizer_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44042)
- [`audio\dsp\packetizer_encode`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44054) — Execute the packetizer on an input message
- [`audio\dsp\packetizer_get_crc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44068) — Get the specified data integrity check
- [`audio\dsp\packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44080) — Get the length of the decoded message
- [`audio\dsp\packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44092) — Get the length of the encoded message
- [`audio\dsp\packetizer_get_fec0`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44104) — Get the specified inner forward error-correction scheme
- [`audio\dsp\packetizer_get_fec1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44116) — Get the specified outer forward error-correction scheme
- [`audio\dsp\packetizer_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44128) — Print packetizer object internals
- [`audio\dsp\packetizer_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L44140)


<a id="family-dsp-frame"></a>
### Frame generation and reception

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_header`, `_payload`, `_payload_len` | Header, payload bytes and payload length when assembling a frame. |
| `_props`, `_soft`, `_threshold` | Frame-format settings, soft-decision mode and detection threshold. |
| `_x`, `_buf`, `_buffer`, `_n`, `_len`, `_buf_len`, `_buffer_len` | Input/output samples and block length; a generator writes the frame into a signal, a synchronizer reads the signal. |
| `_callback`, `_userdata`, `_context` | Detected-frame callback and its user data. |
| `_stats`, `_filename` | Decoding statistics and filename for diagnostic output. |

- [`audio\dsp\dsssframe64gen_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25724)
- [`audio\dsp\dsssframe64gen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25736)
- [`audio\dsp\dsssframe64gen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25747)
- [`audio\dsp\dsssframe64gen_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25759)
- [`audio\dsp\dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25774) — get length of assembled frame (samples)
- [`audio\dsp\dsssframe64gen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25786) — print dsssframe64gen object internals
- [`audio\dsp\dsssframe64sync_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25798)
- [`audio\dsp\dsssframe64sync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25810)
- [`audio\dsp\dsssframe64sync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25823)
- [`audio\dsp\dsssframe64sync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25835)
- [`audio\dsp\dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25849) — retrieve frame data statistics
- [`audio\dsp\dsssframe64sync_get_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25861) — get carrier offset search range [radians/sample]
- [`audio\dsp\dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25873)
- [`audio\dsp\dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25885)
- [`audio\dsp\dsssframe64sync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25897)
- [`audio\dsp\dsssframe64sync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25909)
- [`audio\dsp\dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25921) — reset frame data statistics
- [`audio\dsp\dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25933)
- [`audio\dsp\dsssframe64sync_set_context`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25946)
- [`audio\dsp\dsssframe64sync_set_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25959) — set carrier offset search range
- [`audio\dsp\dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25972)
- [`audio\dsp\dsssframegen_assemble`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L25985) — assemble a frame from an array of data
- [`audio\dsp\dsssframegen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26000)
- [`audio\dsp\dsssframegen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26012)
- [`audio\dsp\dsssframegen_getframelen`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26024)
- [`audio\dsp\dsssframegen_getprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26036)
- [`audio\dsp\dsssframegen_is_assembled`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26049)
- [`audio\dsp\dsssframegen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26061)
- [`audio\dsp\dsssframegen_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26073)
- [`audio\dsp\dsssframegen_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26086)
- [`audio\dsp\dsssframegen_setprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26099)
- [`audio\dsp\dsssframegen_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26112)
- [`audio\dsp\dsssframesync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26126)
- [`audio\dsp\dsssframesync_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26139)
- [`audio\dsp\dsssframesync_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26151)
- [`audio\dsp\dsssframesync_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26163)
- [`audio\dsp\dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26176)
- [`audio\dsp\dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26189)
- [`audio\dsp\dsssframesync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26202)
- [`audio\dsp\dsssframesync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26214)
- [`audio\dsp\dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26228)
- [`audio\dsp\dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26240)
- [`audio\dsp\dsssframesync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26252)
- [`audio\dsp\dsssframesync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26264)
- [`audio\dsp\dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26276)
- [`audio\dsp\dsssframesync_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26288)
- [`audio\dsp\dsssframesync_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26301)
- [`audio\dsp\flexframegen_assemble`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32207) — assemble a frame from an array of data
- [`audio\dsp\flexframegen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32222)
- [`audio\dsp\flexframegen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32234)
- [`audio\dsp\flexframegen_getframelen`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32246) — get length of assembled frame (samples)
- [`audio\dsp\flexframegen_getprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32258)
- [`audio\dsp\flexframegen_is_assembled`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32271)
- [`audio\dsp\flexframegen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32283) — print flexframegen object internals
- [`audio\dsp\flexframegen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32295) — reset flexframegen object internals
- [`audio\dsp\flexframegen_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32307) — set length of user-defined portion of header
- [`audio\dsp\flexframegen_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32320) — set properties for header section
- [`audio\dsp\flexframegen_setprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32333)
- [`audio\dsp\flexframegen_write_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32346) — write samples of assembled frame, two samples at a time, returning '1' when frame is complete, '0' otherwise.
- [`audio\dsp\flexframegenprops_init_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32360)
- [`audio\dsp\flexframesync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32372)
- [`audio\dsp\flexframesync_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32385)
- [`audio\dsp\flexframesync_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32397)
- [`audio\dsp\flexframesync_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32409) — Export debugging to particular file
- [`audio\dsp\flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32422) — enable or disable soft decoding of header
- [`audio\dsp\flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32435) — enable or disable soft decoding of payload
- [`audio\dsp\flexframesync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32448)
- [`audio\dsp\flexframesync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32460) — push samples through frame synchronizer
- [`audio\dsp\flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32474) — Get frame data statistics
- [`audio\dsp\flexframesync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32486) — has frame been detected?
- [`audio\dsp\flexframesync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32498) — print frame synchronizer internal properties
- [`audio\dsp\flexframesync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32510) — reset frame synchronizer internal state
- [`audio\dsp\flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32522) — Reset frame data statistics
- [`audio\dsp\flexframesync_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32534) — change length of user-defined region in header
- [`audio\dsp\flexframesync_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32547) — set properties for header section
- [`audio\dsp\framedatastats_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32560)
- [`audio\dsp\framedatastats_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32572)
- [`audio\dsp\framegen64_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32584) — Copy frame generator object
- [`audio\dsp\framegen64_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32596)
- [`audio\dsp\framegen64_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32607) — Destroy frame generator, freeing all internal memory
- [`audio\dsp\framegen64_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32619) — Generate frame given input header and payload fields
- [`audio\dsp\framegen64_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32634) — print frame generator internal properties
- [`audio\dsp\framesync64_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32646) — Copy frame synchronizer object
- [`audio\dsp\framesync64_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32658)
- [`audio\dsp\framesync64_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32671)
- [`audio\dsp\framesync64_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32683)
- [`audio\dsp\framesync64_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32695)
- [`audio\dsp\framesync64_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32708) — Destroy frame synchronizer, freeing all internal memory
- [`audio\dsp\framesync64_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32720) — Push samples through frame synchronizer
- [`audio\dsp\framesync64_get_filename`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32734) — get name of last file written
- [`audio\dsp\framesync64_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32746) — Get frame data statistics
- [`audio\dsp\framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32758) — get number of files exported
- [`audio\dsp\framesync64_get_prefix`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32770) — get prefix for exporting debugging files
- [`audio\dsp\framesync64_get_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32782) — Get frame detection threshold
- [`audio\dsp\framesync64_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32794) — Print frame synchronizer internal properties
- [`audio\dsp\framesync64_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32806) — Reset frame synchronizer internal state
- [`audio\dsp\framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32818) — Reset frame data statistics
- [`audio\dsp\framesync64_set_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32830) — Set the callback function
- [`audio\dsp\framesync64_set_prefix`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32843) — set prefix for exporting debugging files, default: "framesync64"
- [`audio\dsp\framesync64_set_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32856) — Set carrier frequency offset detection range.
- [`audio\dsp\framesync64_set_threshold`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32869) — Set frame detection threshold
- [`audio\dsp\framesync64_set_userdata`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32882) — Set the user-defined data field
- [`audio\dsp\framesyncstats_init_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32895) — initialize framesyncstats object on default
- [`audio\dsp\framesyncstats_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32907)


<a id="family-dsp-ofdm"></a>
### OFDM frames

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_M`, `_p` | OFDM subcarrier count and an array of `_M` subcarrier assignments: null, pilot or data. |
| `_cp_len`, `_taper_len` | Cyclic-prefix and taper lengths in samples. |
| `_header`, `_payload`, `_payload_len`, `_props`, `_fgprops` | Header, payload bytes and length, coding/frame-format settings. |
| `_x`, `_y`, `_buf`, `_n`, `_len` | Complex-sample buffers; one symbol includes `_M + _cp_len` samples. |
| `_callback`, `_userdata`, `_cfo` | Reception callback with user data; `_cfo` sets carrier offset correction. |

- [`audio\dsp\ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43035) — Assemble a frame from an array of data (NULL pointers will use random data)
- [`audio\dsp\ofdmflexframegen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43050) — Create OFDM flexible framing generator object
- [`audio\dsp\ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43066)
- [`audio\dsp\ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43078) — Get length of frame (symbols)
- [`audio\dsp\ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43090) — Get frame generator properties
- [`audio\dsp\ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43103)
- [`audio\dsp\ofdmflexframegen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43115) — Print parameters, properties, etc.
- [`audio\dsp\ofdmflexframegen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43127) — Reset ofdmflexframegen object internals
- [`audio\dsp\ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43139) — Set user-defined header length
- [`audio\dsp\ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43152) — Set user-defined header properties
- [`audio\dsp\ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43165) — Set frame generator properties
- [`audio\dsp\ofdmflexframegen_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43178) — Write samples of assembled frame
- [`audio\dsp\ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43192)
- [`audio\dsp\ofdmflexframesync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43204) — create OFDM flexible framing synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43221) — Disable debugging of frame synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43233) — Enable debugging of frame synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43245) — Export debugging data to file
- [`audio\dsp\ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43258) — Decode header field (soft-decision decoding)
- [`audio\dsp\ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43271) — Decode payload field (soft-decision decoding)
- [`audio\dsp\ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43284)
- [`audio\dsp\ofdmflexframesync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43296) — Process a block of samples through the frame synchronizer
- [`audio\dsp\ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43310) — query the received carrier offset estimate
- [`audio\dsp\ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43322) — Get frame data statistics
- [`audio\dsp\ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43334) — query the received signal strength indication
- [`audio\dsp\ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43346)
- [`audio\dsp\ofdmflexframesync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43358) — Print parameters, properties, etc.
- [`audio\dsp\ofdmflexframesync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43370) — Reset frame synchronizer object internal state
- [`audio\dsp\ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43382) — Reset frame data statistics
- [`audio\dsp\ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43394) — Set the user-defined callback function
- [`audio\dsp\ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43407) — set the received carrier offset estimate
- [`audio\dsp\ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43420) — Set user-defined header length
- [`audio\dsp\ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43433) — Set user-defined header properties
- [`audio\dsp\ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43446) — Set the user-defined data field
- [`audio\dsp\ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43459) — initialize default subcarrier allocation
- [`audio\dsp\ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43472) — initialize default subcarrier allocation
- [`audio\dsp\ofdmframe_print_sctype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43487) — print subcarrier allocation to screen
- [`audio\dsp\ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43500) — validate subcarrier type (count number of null, pilot, and data subcarriers in the allocation)
- [`audio\dsp\ofdmframegen_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43516) — Create OFDM framing generator object
- [`audio\dsp\ofdmframegen_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43531) — Destroy OFDM framing generator object
- [`audio\dsp\ofdmframegen_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43543) — Print OFDM framing generator object to stdout
- [`audio\dsp\ofdmframegen_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43555)
- [`audio\dsp\ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43567) — Write first S0 symbol
- [`audio\dsp\ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43580) — Write second S0 symbol to output buffer
- [`audio\dsp\ofdmframegen_write_S1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43593) — Write S1 symbol to output buffer
- [`audio\dsp\ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43606) — Write data symbol to output buffer
- [`audio\dsp\ofdmframegen_writetail`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43620) — Write tail to output buffer
- [`audio\dsp\ofdmframesync_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43633) — Create OFDM framing synchronizer object
- [`audio\dsp\ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43650)
- [`audio\dsp\ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43662)
- [`audio\dsp\ofdmframesync_debug_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43674) — Export debugging to particular file
- [`audio\dsp\ofdmframesync_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43687) — Destroy OFDM framing synchronizer object, freeing all internal memory
- [`audio\dsp\ofdmframesync_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43699) — Process sample in buffer (detect preamble, synchronize, etc.)
- [`audio\dsp\ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43713) — Get current carrier offset estimate
- [`audio\dsp\ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43725) — Get received signal strength indication (RSSI)
- [`audio\dsp\ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43737)
- [`audio\dsp\ofdmframesync_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43749) — Print OFDM framing synchronizer object to stdout
- [`audio\dsp\ofdmframesync_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43761) — Reset OFDM framing synchronizer object
- [`audio\dsp\ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43773) — Set carrier offset estimate


<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and spacing between inserted pilot symbols. |

- [`audio\dsp\qpilot_frame_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L45995) — get length of frame with a particular payload length and pilot spacing
- [`audio\dsp\qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46072) — Get length of frame including pilots [symbols]
- [`audio\dsp\qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46197) — Get length of frame including pilots [symbols]


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
