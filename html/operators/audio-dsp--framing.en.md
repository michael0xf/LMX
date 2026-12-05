# Frames and packet transmission

Frames and packet transmission — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A frame generator combines a header, payload and protection settings into a signal. A synchronizer receives samples, detects a frame and delivers decoded data together with validation results.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4636) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\bpacketgen_create`](../../docs/core_catalog/bindings/audio.lm2#L14555)
- [`audio\dsp\bpacketgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15609) — destroy bpacketgen object, freeing all internally-allocated memory
- [`audio\dsp\bpacketgen_encode`](../../docs/core_catalog/bindings/audio.lm2#L8516) — Encode a raw message into a packet suitable for transmission
- [`audio\dsp\bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/audio.lm2#L15614)
- [`audio\dsp\bpacketgen_print`](../../docs/core_catalog/bindings/audio.lm2#L15619) — print bpacketgen internals to stdout
- [`audio\dsp\bpacketgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10847) — re-create bpacketgen object from old object
- [`audio\dsp\bpacketsync_create`](../../docs/core_catalog/bindings/audio.lm2#L13887) — Create bpacketsync object, suitable for recovering data from a bpacketgen object
- [`audio\dsp\bpacketsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15624) — destroy bpacketsync object, freeing all internally-allocated memory
- [`audio\dsp\bpacketsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L8832) — run synchronizer on array of input bytes
- [`audio\dsp\bpacketsync_execute_bit`](../../docs/core_catalog/bindings/audio.lm2#L9993) — execute one bit at a time
- [`audio\dsp\bpacketsync_execute_byte`](../../docs/core_catalog/bindings/audio.lm2#L10009) — run synchronizer on input byte
- [`audio\dsp\bpacketsync_execute_sym`](../../docs/core_catalog/bindings/audio.lm2#L10035) — run synchronizer on input symbol
- [`audio\dsp\bpacketsync_print`](../../docs/core_catalog/bindings/audio.lm2#L15629) — print bpacketsync internals to stdout
- [`audio\dsp\bpacketsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L15634) — reset bpacketsync internal state
- [`audio\dsp\packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L13822) — Compute the number of decoded bytes before packetizing
- [`audio\dsp\packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L13835) — Compute the number of encoded bytes after packetizing
- [`audio\dsp\packetizer_copy`](../../docs/core_catalog/bindings/audio.lm2#L15238) — Copy object including all internal objects and state
- [`audio\dsp\packetizer_create`](../../docs/core_catalog/bindings/audio.lm2#L13809)
- [`audio\dsp\packetizer_decode`](../../docs/core_catalog/bindings/audio.lm2#L8419) — Execute the packetizer to decode an input message, return validity check of resulting data
- [`audio\dsp\packetizer_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L8424) — Execute the packetizer to decode an input message, return validity check of resulting data
- [`audio\dsp\packetizer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15243)
- [`audio\dsp\packetizer_encode`](../../docs/core_catalog/bindings/audio.lm2#L8407) — Execute the packetizer on an input message
- [`audio\dsp\packetizer_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L15248) — Get the specified data integrity check
- [`audio\dsp\packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L15253) — Get the length of the decoded message
- [`audio\dsp\packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L15258) — Get the length of the encoded message
- [`audio\dsp\packetizer_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L15263) — Get the specified inner forward error-correction scheme
- [`audio\dsp\packetizer_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L15268) — Get the specified outer forward error-correction scheme
- [`audio\dsp\packetizer_print`](../../docs/core_catalog/bindings/audio.lm2#L15273) — Print packetizer object internals
- [`audio\dsp\packetizer_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10376)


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

- [`audio\dsp\dsssframe64gen_copy`](../../docs/core_catalog/bindings/audio.lm2#L20045)
- [`audio\dsp\dsssframe64gen_create`](../../docs/core_catalog/bindings/audio.lm2#L14832)
- [`audio\dsp\dsssframe64gen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16004)
- [`audio\dsp\dsssframe64gen_execute`](../../docs/core_catalog/bindings/audio.lm2#L8253)
- [`audio\dsp\dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L16009) — get length of assembled frame (samples)
- [`audio\dsp\dsssframe64gen_print`](../../docs/core_catalog/bindings/audio.lm2#L16014) — print dsssframe64gen object internals
- [`audio\dsp\dsssframe64sync_copy`](../../docs/core_catalog/bindings/audio.lm2#L20050)
- [`audio\dsp\dsssframe64sync_create`](../../docs/core_catalog/bindings/audio.lm2#L5576)
- [`audio\dsp\dsssframe64sync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16019)
- [`audio\dsp\dsssframe64sync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9771)
- [`audio\dsp\dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16024) — retrieve frame data statistics
- [`audio\dsp\dsssframe64sync_get_range`](../../docs/core_catalog/bindings/audio.lm2#L16029) — get carrier offset search range [radians/sample]
- [`audio\dsp\dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L16034)
- [`audio\dsp\dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L16039)
- [`audio\dsp\dsssframe64sync_print`](../../docs/core_catalog/bindings/audio.lm2#L16044)
- [`audio\dsp\dsssframe64sync_reset`](../../docs/core_catalog/bindings/audio.lm2#L16049)
- [`audio\dsp\dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16054) — reset frame data statistics
- [`audio\dsp\dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L7238)
- [`audio\dsp\dsssframe64sync_set_context`](../../docs/core_catalog/bindings/audio.lm2#L7774)
- [`audio\dsp\dsssframe64sync_set_range`](../../docs/core_catalog/bindings/audio.lm2#L5883) — set carrier offset search range
- [`audio\dsp\dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6416)
- [`audio\dsp\dsssframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8310) — assemble a frame from an array of data
- [`audio\dsp\dsssframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L20134)
- [`audio\dsp\dsssframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16059)
- [`audio\dsp\dsssframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L16064)
- [`audio\dsp\dsssframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L7905)
- [`audio\dsp\dsssframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L16069)
- [`audio\dsp\dsssframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L16074)
- [`audio\dsp\dsssframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10166)
- [`audio\dsp\dsssframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7910)
- [`audio\dsp\dsssframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L7915)
- [`audio\dsp\dsssframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9823)
- [`audio\dsp\dsssframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L5581)
- [`audio\dsp\dsssframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L16079)
- [`audio\dsp\dsssframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L16084)
- [`audio\dsp\dsssframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7801)
- [`audio\dsp\dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L7072)
- [`audio\dsp\dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L7077)
- [`audio\dsp\dsssframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16089)
- [`audio\dsp\dsssframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9916)
- [`audio\dsp\dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16094)
- [`audio\dsp\dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L16099)
- [`audio\dsp\dsssframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L16104)
- [`audio\dsp\dsssframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L16109)
- [`audio\dsp\dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16114)
- [`audio\dsp\dsssframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10171)
- [`audio\dsp\dsssframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7920)
- [`audio\dsp\flexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8315) — assemble a frame from an array of data
- [`audio\dsp\flexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L20139)
- [`audio\dsp\flexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16894)
- [`audio\dsp\flexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L16899) — get length of assembled frame (samples)
- [`audio\dsp\flexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L7925)
- [`audio\dsp\flexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L16904)
- [`audio\dsp\flexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L16909) — print flexframegen object internals
- [`audio\dsp\flexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L16914) — reset flexframegen object internals
- [`audio\dsp\flexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10176) — set length of user-defined portion of header
- [`audio\dsp\flexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7930) — set properties for header section
- [`audio\dsp\flexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L7935)
- [`audio\dsp\flexframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9828) — write samples of assembled frame, two samples at a time, returning '1' when frame is complete, '0' otherwise.
- [`audio\dsp\flexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L20104)
- [`audio\dsp\flexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L5586)
- [`audio\dsp\flexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L16919)
- [`audio\dsp\flexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L16924)
- [`audio\dsp\flexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7806) — Export debugging to particular file
- [`audio\dsp\flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L7082) — enable or disable soft decoding of header
- [`audio\dsp\flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L7087) — enable or disable soft decoding of payload
- [`audio\dsp\flexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16929)
- [`audio\dsp\flexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9951) — push samples through frame synchronizer
- [`audio\dsp\flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16934) — Get frame data statistics
- [`audio\dsp\flexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L16939) — has frame been detected?
- [`audio\dsp\flexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L16944) — print frame synchronizer internal properties
- [`audio\dsp\flexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L16949) — reset frame synchronizer internal state
- [`audio\dsp\flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16954) — Reset frame data statistics
- [`audio\dsp\flexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10181) — change length of user-defined region in header
- [`audio\dsp\flexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7940) — set properties for header section
- [`audio\dsp\framedatastats_print`](../../docs/core_catalog/bindings/audio.lm2#L20154)
- [`audio\dsp\framedatastats_reset`](../../docs/core_catalog/bindings/audio.lm2#L20159)
- [`audio\dsp\framegen64_copy`](../../docs/core_catalog/bindings/audio.lm2#L16959) — Copy frame generator object
- [`audio\dsp\framegen64_create`](../../docs/core_catalog/bindings/audio.lm2#L14837)
- [`audio\dsp\framegen64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16964) — Destroy frame generator, freeing all internal memory
- [`audio\dsp\framegen64_execute`](../../docs/core_catalog/bindings/audio.lm2#L8266) — Generate frame given input header and payload fields
- [`audio\dsp\framegen64_print`](../../docs/core_catalog/bindings/audio.lm2#L16969) — print frame generator internal properties
- [`audio\dsp\framesync64_copy`](../../docs/core_catalog/bindings/audio.lm2#L16974) — Copy frame synchronizer object
- [`audio\dsp\framesync64_create`](../../docs/core_catalog/bindings/audio.lm2#L5591)
- [`audio\dsp\framesync64_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L16979)
- [`audio\dsp\framesync64_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L16984)
- [`audio\dsp\framesync64_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7811)
- [`audio\dsp\framesync64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16989) — Destroy frame synchronizer, freeing all internal memory
- [`audio\dsp\framesync64_execute`](../../docs/core_catalog/bindings/audio.lm2#L9956) — Push samples through frame synchronizer
- [`audio\dsp\framesync64_get_filename`](../../docs/core_catalog/bindings/audio.lm2#L16994) — get name of last file written
- [`audio\dsp\framesync64_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L16999) — Get frame data statistics
- [`audio\dsp\framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/audio.lm2#L17004) — get number of files exported
- [`audio\dsp\framesync64_get_prefix`](../../docs/core_catalog/bindings/audio.lm2#L17009) — get prefix for exporting debugging files
- [`audio\dsp\framesync64_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17014) — Get frame detection threshold
- [`audio\dsp\framesync64_print`](../../docs/core_catalog/bindings/audio.lm2#L17019) — Print frame synchronizer internal properties
- [`audio\dsp\framesync64_reset`](../../docs/core_catalog/bindings/audio.lm2#L17024) — Reset frame synchronizer internal state
- [`audio\dsp\framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L17029) — Reset frame data statistics
- [`audio\dsp\framesync64_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L7243) — Set the callback function
- [`audio\dsp\framesync64_set_prefix`](../../docs/core_catalog/bindings/audio.lm2#L7894) — set prefix for exporting debugging files, default: "framesync64"
- [`audio\dsp\framesync64_set_range`](../../docs/core_catalog/bindings/audio.lm2#L6184) — Set carrier frequency offset detection range.
- [`audio\dsp\framesync64_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6421) — Set frame detection threshold
- [`audio\dsp\framesync64_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L8104) — Set the user-defined data field
- [`audio\dsp\framesyncstats_init_default`](../../docs/core_catalog/bindings/audio.lm2#L20164) — initialize framesyncstats object on default
- [`audio\dsp\framesyncstats_print`](../../docs/core_catalog/bindings/audio.lm2#L20169)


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

- [`audio\dsp\ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8325) — Assemble a frame from an array of data (NULL pointers will use random data)
- [`audio\dsp\ofdmflexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L14793) — Create OFDM flexible framing generator object
- [`audio\dsp\ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17989)
- [`audio\dsp\ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L17994) — Get length of frame (symbols)
- [`audio\dsp\ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L7945) — Get frame generator properties
- [`audio\dsp\ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L17999)
- [`audio\dsp\ofdmflexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L18004) — Print parameters, properties, etc.
- [`audio\dsp\ofdmflexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L18009) — Reset ofdmflexframegen object internals
- [`audio\dsp\ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10196) — Set user-defined header length
- [`audio\dsp\ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7950) — Set user-defined header properties
- [`audio\dsp\ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L7955) — Set frame generator properties
- [`audio\dsp\ofdmflexframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L9796) — Write samples of assembled frame
- [`audio\dsp\ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L20144)
- [`audio\dsp\ofdmflexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14773) — create OFDM flexible framing synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L18014) — Disable debugging of frame synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L18019) — Enable debugging of frame synchronizer object
- [`audio\dsp\ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7826) — Export debugging data to file
- [`audio\dsp\ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L7092) — Decode header field (soft-decision decoding)
- [`audio\dsp\ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L7097) — Decode payload field (soft-decision decoding)
- [`audio\dsp\ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18024)
- [`audio\dsp\ofdmflexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9966) — Process a block of samples through the frame synchronizer
- [`audio\dsp\ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L18029) — query the received carrier offset estimate
- [`audio\dsp\ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L18034) — Get frame data statistics
- [`audio\dsp\ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L18039) — query the received signal strength indication
- [`audio\dsp\ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L18044)
- [`audio\dsp\ofdmflexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L18049) — Print parameters, properties, etc.
- [`audio\dsp\ofdmflexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L18054) — Reset frame synchronizer object internal state
- [`audio\dsp\ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L18059) — Reset frame data statistics
- [`audio\dsp\ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L7248) — Set the user-defined callback function
- [`audio\dsp\ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L5746) — set the received carrier offset estimate
- [`audio\dsp\ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10201) — Set user-defined header length
- [`audio\dsp\ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L7960) — Set user-defined header properties
- [`audio\dsp\ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L8109) — Set the user-defined data field
- [`audio\dsp\ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/audio.lm2#L13943) — initialize default subcarrier allocation
- [`audio\dsp\ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/audio.lm2#L13674) — initialize default subcarrier allocation
- [`audio\dsp\ofdmframe_print_sctype`](../../docs/core_catalog/bindings/audio.lm2#L11311) — print subcarrier allocation to screen
- [`audio\dsp\ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/audio.lm2#L11685) — validate subcarrier type (count number of null, pilot, and data subcarriers in the allocation)
- [`audio\dsp\ofdmframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L14726) — Create OFDM framing generator object
- [`audio\dsp\ofdmframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18064) — Destroy OFDM framing generator object
- [`audio\dsp\ofdmframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L18069) — Print OFDM framing generator object to stdout
- [`audio\dsp\ofdmframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L18074)
- [`audio\dsp\ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/audio.lm2#L9234) — Write first S0 symbol
- [`audio\dsp\ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/audio.lm2#L9239) — Write second S0 symbol to output buffer
- [`audio\dsp\ofdmframegen_write_S1`](../../docs/core_catalog/bindings/audio.lm2#L9244) — Write S1 symbol to output buffer
- [`audio\dsp\ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/audio.lm2#L9686) — Write data symbol to output buffer
- [`audio\dsp\ofdmframegen_writetail`](../../docs/core_catalog/bindings/audio.lm2#L9152) — Write tail to output buffer
- [`audio\dsp\ofdmframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L14778) — Create OFDM framing synchronizer object
- [`audio\dsp\ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L18079)
- [`audio\dsp\ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L18084)
- [`audio\dsp\ofdmframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7831) — Export debugging to particular file
- [`audio\dsp\ofdmframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18089) — Destroy OFDM framing synchronizer object, freeing all internal memory
- [`audio\dsp\ofdmframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9971) — Process sample in buffer (detect preamble, synchronize, etc.)
- [`audio\dsp\ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L18094) — Get current carrier offset estimate
- [`audio\dsp\ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L18099) — Get received signal strength indication (RSSI)
- [`audio\dsp\ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L18104)
- [`audio\dsp\ofdmframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L18109) — Print OFDM framing synchronizer object to stdout
- [`audio\dsp\ofdmframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L18114) — Reset OFDM framing synchronizer object
- [`audio\dsp\ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L5751) — Set carrier offset estimate


<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and spacing between inserted pilot symbols. |

- [`audio\dsp\qpilot_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L20889) — get length of frame with a particular payload length and pilot spacing
- [`audio\dsp\qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L18369) — Get length of frame including pilots [symbols]
- [`audio\dsp\qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L18404) — Get length of frame including pilots [symbols]


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
