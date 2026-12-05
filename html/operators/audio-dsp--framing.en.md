# Frames and packet transmission

Frames and packet transmission — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A frame generator combines a header, payload and protection settings into a signal. A synchronizer receives samples, detects a frame and delivers decoded data together with validation results.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\bpacketgen_create`](../../docs/core_catalog/bindings/audio.lm2#L46167)
- [`audio\dsp\bpacketgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46168) — destroy bpacketgen object, freeing all internally-allocated memory
- [`audio\dsp\bpacketgen_encode`](../../docs/core_catalog/bindings/audio.lm2#L46169) — Encode a raw message into a packet suitable for transmission
- [`audio\dsp\bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/audio.lm2#L46170)
- [`audio\dsp\bpacketgen_print`](../../docs/core_catalog/bindings/audio.lm2#L46171) — print bpacketgen internals to stdout
- [`audio\dsp\bpacketgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46172) — re-create bpacketgen object from old object
- [`audio\dsp\bpacketsync_create`](../../docs/core_catalog/bindings/audio.lm2#L46173) — Create bpacketsync object, suitable for recovering data from a bpacketgen object
- [`audio\dsp\bpacketsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46174) — destroy bpacketsync object, freeing all internally-allocated memory
- [`audio\dsp\bpacketsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46175) — run synchronizer on array of input bytes
- [`audio\dsp\bpacketsync_execute_bit`](../../docs/core_catalog/bindings/audio.lm2#L46176) — execute one bit at a time
- [`audio\dsp\bpacketsync_execute_byte`](../../docs/core_catalog/bindings/audio.lm2#L46177) — run synchronizer on input byte
- [`audio\dsp\bpacketsync_execute_sym`](../../docs/core_catalog/bindings/audio.lm2#L46178) — run synchronizer on input symbol
- [`audio\dsp\bpacketsync_print`](../../docs/core_catalog/bindings/audio.lm2#L46179) — print bpacketsync internals to stdout
- [`audio\dsp\bpacketsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46180) — reset bpacketsync internal state
- [`audio\dsp\packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L47741) — Compute the number of decoded bytes before packetizing
- [`audio\dsp\packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L47742) — Compute the number of encoded bytes after packetizing
- [`audio\dsp\packetizer_copy`](../../docs/core_catalog/bindings/audio.lm2#L47743) — Copy object including all internal objects and state
- [`audio\dsp\packetizer_create`](../../docs/core_catalog/bindings/audio.lm2#L47744)
- [`audio\dsp\packetizer_decode`](../../docs/core_catalog/bindings/audio.lm2#L47745) — Execute the packetizer to decode an input message, return validity check of resulting data
- [`audio\dsp\packetizer_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L47746) — Execute the packetizer to decode an input message, return validity check of resulting data
- [`audio\dsp\packetizer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47747)
- [`audio\dsp\packetizer_encode`](../../docs/core_catalog/bindings/audio.lm2#L47748) — Execute the packetizer on an input message
- [`audio\dsp\packetizer_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L47749) — Get the specified data integrity check
- [`audio\dsp\packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L47750) — Get the length of the decoded message
- [`audio\dsp\packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L47751) — Get the length of the encoded message
- [`audio\dsp\packetizer_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L47752) — Get the specified inner forward error-correction scheme
- [`audio\dsp\packetizer_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L47753) — Get the specified outer forward error-correction scheme
- [`audio\dsp\packetizer_print`](../../docs/core_catalog/bindings/audio.lm2#L47754) — Print packetizer object internals
- [`audio\dsp\packetizer_recreate`](../../docs/core_catalog/bindings/audio.lm2#L47755)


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

- [`audio\dsp\dsssframe64gen_copy`](../../docs/core_catalog/bindings/audio.lm2#L46377)
- [`audio\dsp\dsssframe64gen_create`](../../docs/core_catalog/bindings/audio.lm2#L46378)
- [`audio\dsp\dsssframe64gen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46379)
- [`audio\dsp\dsssframe64gen_execute`](../../docs/core_catalog/bindings/audio.lm2#L46380)
- [`audio\dsp\dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L46381) — get length of assembled frame (samples)
- [`audio\dsp\dsssframe64gen_print`](../../docs/core_catalog/bindings/audio.lm2#L46382) — print dsssframe64gen object internals
- [`audio\dsp\dsssframe64sync_copy`](../../docs/core_catalog/bindings/audio.lm2#L46383)
- [`audio\dsp\dsssframe64sync_create`](../../docs/core_catalog/bindings/audio.lm2#L46384)
- [`audio\dsp\dsssframe64sync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46385)
- [`audio\dsp\dsssframe64sync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46386)
- [`audio\dsp\dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46387) — retrieve frame data statistics
- [`audio\dsp\dsssframe64sync_get_range`](../../docs/core_catalog/bindings/audio.lm2#L46388) — get carrier offset search range [radians/sample]
- [`audio\dsp\dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L46389)
- [`audio\dsp\dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L46390)
- [`audio\dsp\dsssframe64sync_print`](../../docs/core_catalog/bindings/audio.lm2#L46391)
- [`audio\dsp\dsssframe64sync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46392)
- [`audio\dsp\dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46393) — reset frame data statistics
- [`audio\dsp\dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L46394)
- [`audio\dsp\dsssframe64sync_set_context`](../../docs/core_catalog/bindings/audio.lm2#L46395)
- [`audio\dsp\dsssframe64sync_set_range`](../../docs/core_catalog/bindings/audio.lm2#L46396) — set carrier offset search range
- [`audio\dsp\dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L46397)
- [`audio\dsp\dsssframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L46398) — assemble a frame from an array of data
- [`audio\dsp\dsssframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L46399)
- [`audio\dsp\dsssframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46400)
- [`audio\dsp\dsssframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L46401)
- [`audio\dsp\dsssframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L46402)
- [`audio\dsp\dsssframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L46403)
- [`audio\dsp\dsssframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L46404)
- [`audio\dsp\dsssframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46405)
- [`audio\dsp\dsssframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L46406)
- [`audio\dsp\dsssframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L46407)
- [`audio\dsp\dsssframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L46408)
- [`audio\dsp\dsssframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L46409)
- [`audio\dsp\dsssframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L46410)
- [`audio\dsp\dsssframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L46411)
- [`audio\dsp\dsssframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L46412)
- [`audio\dsp\dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L46413)
- [`audio\dsp\dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L46414)
- [`audio\dsp\dsssframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46415)
- [`audio\dsp\dsssframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46416)
- [`audio\dsp\dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46417)
- [`audio\dsp\dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L46418)
- [`audio\dsp\dsssframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L46419)
- [`audio\dsp\dsssframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46420)
- [`audio\dsp\dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46421)
- [`audio\dsp\dsssframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46422)
- [`audio\dsp\dsssframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L46423)
- [`audio\dsp\flexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L46869) — assemble a frame from an array of data
- [`audio\dsp\flexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L46870)
- [`audio\dsp\flexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46871)
- [`audio\dsp\flexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L46872) — get length of assembled frame (samples)
- [`audio\dsp\flexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L46873)
- [`audio\dsp\flexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L46874)
- [`audio\dsp\flexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L46875) — print flexframegen object internals
- [`audio\dsp\flexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L46876) — reset flexframegen object internals
- [`audio\dsp\flexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46877) — set length of user-defined portion of header
- [`audio\dsp\flexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L46878) — set properties for header section
- [`audio\dsp\flexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L46879)
- [`audio\dsp\flexframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L46880) — write samples of assembled frame, two samples at a time, returning '1' when frame is complete, '0' otherwise.
- [`audio\dsp\flexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L46881)
- [`audio\dsp\flexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L46882)
- [`audio\dsp\flexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L46883)
- [`audio\dsp\flexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L46884)
- [`audio\dsp\flexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L46885) — Export debugging to particular file
- [`audio\dsp\flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L46886) — enable or disable soft decoding of header
- [`audio\dsp\flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L46887) — enable or disable soft decoding of payload
- [`audio\dsp\flexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46888)
- [`audio\dsp\flexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46889) — push samples through frame synchronizer
- [`audio\dsp\flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46890) — Get frame data statistics
- [`audio\dsp\flexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L46891) — has frame been detected?
- [`audio\dsp\flexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L46892) — print frame synchronizer internal properties
- [`audio\dsp\flexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46893) — reset frame synchronizer internal state
- [`audio\dsp\flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46894) — Reset frame data statistics
- [`audio\dsp\flexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46895) — change length of user-defined region in header
- [`audio\dsp\flexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L46896) — set properties for header section
- [`audio\dsp\framedatastats_print`](../../docs/core_catalog/bindings/audio.lm2#L46897)
- [`audio\dsp\framedatastats_reset`](../../docs/core_catalog/bindings/audio.lm2#L46898)
- [`audio\dsp\framegen64_copy`](../../docs/core_catalog/bindings/audio.lm2#L46899) — Copy frame generator object
- [`audio\dsp\framegen64_create`](../../docs/core_catalog/bindings/audio.lm2#L46900)
- [`audio\dsp\framegen64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46901) — Destroy frame generator, freeing all internal memory
- [`audio\dsp\framegen64_execute`](../../docs/core_catalog/bindings/audio.lm2#L46902) — Generate frame given input header and payload fields
- [`audio\dsp\framegen64_print`](../../docs/core_catalog/bindings/audio.lm2#L46903) — print frame generator internal properties
- [`audio\dsp\framesync64_copy`](../../docs/core_catalog/bindings/audio.lm2#L46904) — Copy frame synchronizer object
- [`audio\dsp\framesync64_create`](../../docs/core_catalog/bindings/audio.lm2#L46905)
- [`audio\dsp\framesync64_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L46906)
- [`audio\dsp\framesync64_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L46907)
- [`audio\dsp\framesync64_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L46908)
- [`audio\dsp\framesync64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46909) — Destroy frame synchronizer, freeing all internal memory
- [`audio\dsp\framesync64_execute`](../../docs/core_catalog/bindings/audio.lm2#L46910) — Push samples through frame synchronizer
- [`audio\dsp\framesync64_get_filename`](../../docs/core_catalog/bindings/audio.lm2#L46911) — get name of last file written
- [`audio\dsp\framesync64_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46912) — Get frame data statistics
- [`audio\dsp\framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/audio.lm2#L46913) — get number of files exported
- [`audio\dsp\framesync64_get_prefix`](../../docs/core_catalog/bindings/audio.lm2#L46914) — get prefix for exporting debugging files
- [`audio\dsp\framesync64_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L46915) — Get frame detection threshold
- [`audio\dsp\framesync64_print`](../../docs/core_catalog/bindings/audio.lm2#L46916) — Print frame synchronizer internal properties
- [`audio\dsp\framesync64_reset`](../../docs/core_catalog/bindings/audio.lm2#L46917) — Reset frame synchronizer internal state
- [`audio\dsp\framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L46918) — Reset frame data statistics
- [`audio\dsp\framesync64_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L46919) — Set the callback function
- [`audio\dsp\framesync64_set_prefix`](../../docs/core_catalog/bindings/audio.lm2#L46920) — set prefix for exporting debugging files, default: "framesync64"
- [`audio\dsp\framesync64_set_range`](../../docs/core_catalog/bindings/audio.lm2#L46921) — Set carrier frequency offset detection range.
- [`audio\dsp\framesync64_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L46922) — Set frame detection threshold
- [`audio\dsp\framesync64_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L46923) — Set the user-defined data field
- [`audio\dsp\framesyncstats_init_default`](../../docs/core_catalog/bindings/audio.lm2#L46924) — initialize framesyncstats object on default
- [`audio\dsp\framesyncstats_print`](../../docs/core_catalog/bindings/audio.lm2#L46925)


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

- [`audio\dsp\ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L47670) — Assemble a frame from an array of data (NULL pointers will use random data)
- [`audio\dsp\ofdmflexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L47671) — Create OFDM flexible framing generator object
- [`audio\dsp\ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47672)
- [`audio\dsp\ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L47673) — Get length of frame (symbols)
- [`audio\dsp\ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L47674) — Get frame generator properties
- [`audio\dsp\ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L47675)
- [`audio\dsp\ofdmflexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L47676) — Print parameters, properties, etc.
- [`audio\dsp\ofdmflexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L47677) — Reset ofdmflexframegen object internals
- [`audio\dsp\ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L47678) — Set user-defined header length
- [`audio\dsp\ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L47679) — Set user-defined header properties
- [`audio\dsp\ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L47680) — Set frame generator properties
- [`audio\dsp\ofdmflexframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L47681) — Write samples of assembled frame
- [`audio\dsp\ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47682)
- [`audio\dsp\ofdmflexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L47683) — create OFDM flexible framing synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L47684) — Disable debugging of frame synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L47685) — Enable debugging of frame synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L47686) — Export debugging data to file
- [`audio\dsp\ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L47687) — Decode header field (soft-decision decoding)
- [`audio\dsp\ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L47688) — Decode payload field (soft-decision decoding)
- [`audio\dsp\ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47689)
- [`audio\dsp\ofdmflexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L47690) — Process a block of samples through the frame synchronizer
- [`audio\dsp\ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L47691) — query the received carrier offset estimate
- [`audio\dsp\ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L47692) — Get frame data statistics
- [`audio\dsp\ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L47693) — query the received signal strength indication
- [`audio\dsp\ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L47694)
- [`audio\dsp\ofdmflexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L47695) — Print parameters, properties, etc.
- [`audio\dsp\ofdmflexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L47696) — Reset frame synchronizer object internal state
- [`audio\dsp\ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L47697) — Reset frame data statistics
- [`audio\dsp\ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L47698) — Set the user-defined callback function
- [`audio\dsp\ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L47699) — set the received carrier offset estimate
- [`audio\dsp\ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L47700) — Set user-defined header length
- [`audio\dsp\ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L47701) — Set user-defined header properties
- [`audio\dsp\ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L47702) — Set the user-defined data field
- [`audio\dsp\ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/audio.lm2#L47703) — initialize default subcarrier allocation
- [`audio\dsp\ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/audio.lm2#L47704) — initialize default subcarrier allocation
- [`audio\dsp\ofdmframe_print_sctype`](../../docs/core_catalog/bindings/audio.lm2#L47705) — print subcarrier allocation to screen
- [`audio\dsp\ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/audio.lm2#L47706) — validate subcarrier type (count number of null, pilot, and data subcarriers in the allocation)
- [`audio\dsp\ofdmframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L47707) — Create OFDM framing generator object
- [`audio\dsp\ofdmframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47708) — Destroy OFDM framing generator object
- [`audio\dsp\ofdmframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L47709) — Print OFDM framing generator object to stdout
- [`audio\dsp\ofdmframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L47710)
- [`audio\dsp\ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/audio.lm2#L47711) — Write first S0 symbol
- [`audio\dsp\ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/audio.lm2#L47712) — Write second S0 symbol to output buffer
- [`audio\dsp\ofdmframegen_write_S1`](../../docs/core_catalog/bindings/audio.lm2#L47713) — Write S1 symbol to output buffer
- [`audio\dsp\ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/audio.lm2#L47714) — Write data symbol to output buffer
- [`audio\dsp\ofdmframegen_writetail`](../../docs/core_catalog/bindings/audio.lm2#L47715) — Write tail to output buffer
- [`audio\dsp\ofdmframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L47716) — Create OFDM framing synchronizer object
- [`audio\dsp\ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L47717)
- [`audio\dsp\ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L47718)
- [`audio\dsp\ofdmframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L47719) — Export debugging to particular file
- [`audio\dsp\ofdmframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47720) — Destroy OFDM framing synchronizer object, freeing all internal memory
- [`audio\dsp\ofdmframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L47721) — Process sample in buffer (detect preamble, synchronize, etc.)
- [`audio\dsp\ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L47722) — Get current carrier offset estimate
- [`audio\dsp\ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L47723) — Get received signal strength indication (RSSI)
- [`audio\dsp\ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L47724)
- [`audio\dsp\ofdmframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L47725) — Print OFDM framing synchronizer object to stdout
- [`audio\dsp\ofdmframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L47726) — Reset OFDM framing synchronizer object
- [`audio\dsp\ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L47727) — Set carrier offset estimate


<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and spacing between inserted pilot symbols. |

- [`audio\dsp\qpilot_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L47891) — get length of frame with a particular payload length and pilot spacing
- [`audio\dsp\qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L47897) — Get length of frame including pilots [symbols]
- [`audio\dsp\qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L47907) — Get length of frame including pilots [symbols]


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
