# Frames and packet transmission

Frames and packet transmission — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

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

- `audio\dsp\bpacketgen_create`
- `audio\dsp\bpacketgen_destroy` — destroy bpacketgen object, freeing all internally-allocated memory
- `audio\dsp\bpacketgen_encode` — Encode a raw message into a packet suitable for transmission
- `audio\dsp\bpacketgen_get_packet_len`
- `audio\dsp\bpacketgen_print` — print bpacketgen internals to stdout
- `audio\dsp\bpacketgen_recreate` — re-create bpacketgen object from old object
- `audio\dsp\bpacketsync_create` — Create bpacketsync object, suitable for recovering data from a bpacketgen object
- `audio\dsp\bpacketsync_destroy` — destroy bpacketsync object, freeing all internally-allocated memory
- `audio\dsp\bpacketsync_execute` — run synchronizer on array of input bytes
- `audio\dsp\bpacketsync_execute_bit` — execute one bit at a time
- `audio\dsp\bpacketsync_execute_byte` — run synchronizer on input byte
- `audio\dsp\bpacketsync_execute_sym` — run synchronizer on input symbol
- `audio\dsp\bpacketsync_print` — print bpacketsync internals to stdout
- `audio\dsp\bpacketsync_reset` — reset bpacketsync internal state
- `audio\dsp\packetizer_compute_dec_msg_len` — Compute the number of decoded bytes before packetizing
- `audio\dsp\packetizer_compute_enc_msg_len` — Compute the number of encoded bytes after packetizing
- `audio\dsp\packetizer_copy` — Copy object including all internal objects and state
- `audio\dsp\packetizer_create`
- `audio\dsp\packetizer_decode` — Execute the packetizer to decode an input message, return validity check of resulting data
- `audio\dsp\packetizer_decode_soft` — Execute the packetizer to decode an input message, return validity check of resulting data
- `audio\dsp\packetizer_destroy`
- `audio\dsp\packetizer_encode` — Execute the packetizer on an input message
- `audio\dsp\packetizer_get_crc` — Get the specified data integrity check
- `audio\dsp\packetizer_get_dec_msg_len` — Get the length of the decoded message
- `audio\dsp\packetizer_get_enc_msg_len` — Get the length of the encoded message
- `audio\dsp\packetizer_get_fec0` — Get the specified inner forward error-correction scheme
- `audio\dsp\packetizer_get_fec1` — Get the specified outer forward error-correction scheme
- `audio\dsp\packetizer_print` — Print packetizer object internals
- `audio\dsp\packetizer_recreate`


<a id="family-dsp-frame"></a>
### Frame generation and reception

- `audio\dsp\dsssframe64gen_copy`
- `audio\dsp\dsssframe64gen_create`
- `audio\dsp\dsssframe64gen_destroy`
- `audio\dsp\dsssframe64gen_execute`
- `audio\dsp\dsssframe64gen_get_frame_len` — get length of assembled frame (samples)
- `audio\dsp\dsssframe64gen_print` — print dsssframe64gen object internals
- `audio\dsp\dsssframe64sync_copy`
- `audio\dsp\dsssframe64sync_create`
- `audio\dsp\dsssframe64sync_destroy`
- `audio\dsp\dsssframe64sync_execute`
- `audio\dsp\dsssframe64sync_get_framedatastats` — retrieve frame data statistics
- `audio\dsp\dsssframe64sync_get_range` — get carrier offset search range [radians/sample]
- `audio\dsp\dsssframe64sync_get_threshold`
- `audio\dsp\dsssframe64sync_is_frame_open`
- `audio\dsp\dsssframe64sync_print`
- `audio\dsp\dsssframe64sync_reset`
- `audio\dsp\dsssframe64sync_reset_framedatastats` — reset frame data statistics
- `audio\dsp\dsssframe64sync_set_callback`
- `audio\dsp\dsssframe64sync_set_context`
- `audio\dsp\dsssframe64sync_set_range` — set carrier offset search range
- `audio\dsp\dsssframe64sync_set_threshold`
- `audio\dsp\dsssframegen_assemble` — assemble a frame from an array of data
- `audio\dsp\dsssframegen_create`
- `audio\dsp\dsssframegen_destroy`
- `audio\dsp\dsssframegen_getframelen`
- `audio\dsp\dsssframegen_getprops`
- `audio\dsp\dsssframegen_is_assembled`
- `audio\dsp\dsssframegen_reset`
- `audio\dsp\dsssframegen_set_header_len`
- `audio\dsp\dsssframegen_set_header_props`
- `audio\dsp\dsssframegen_setprops`
- `audio\dsp\dsssframegen_write_samples`
- `audio\dsp\dsssframesync_create`
- `audio\dsp\dsssframesync_debug_disable`
- `audio\dsp\dsssframesync_debug_enable`
- `audio\dsp\dsssframesync_debug_print`
- `audio\dsp\dsssframesync_decode_header_soft`
- `audio\dsp\dsssframesync_decode_payload_soft`
- `audio\dsp\dsssframesync_destroy`
- `audio\dsp\dsssframesync_execute`
- `audio\dsp\dsssframesync_get_framedatastats`
- `audio\dsp\dsssframesync_is_frame_open`
- `audio\dsp\dsssframesync_print`
- `audio\dsp\dsssframesync_reset`
- `audio\dsp\dsssframesync_reset_framedatastats`
- `audio\dsp\dsssframesync_set_header_len`
- `audio\dsp\dsssframesync_set_header_props`
- `audio\dsp\flexframegen_assemble` — assemble a frame from an array of data
- `audio\dsp\flexframegen_create`
- `audio\dsp\flexframegen_destroy`
- `audio\dsp\flexframegen_getframelen` — get length of assembled frame (samples)
- `audio\dsp\flexframegen_getprops`
- `audio\dsp\flexframegen_is_assembled`
- `audio\dsp\flexframegen_print` — print flexframegen object internals
- `audio\dsp\flexframegen_reset` — reset flexframegen object internals
- `audio\dsp\flexframegen_set_header_len` — set length of user-defined portion of header
- `audio\dsp\flexframegen_set_header_props` — set properties for header section
- `audio\dsp\flexframegen_setprops`
- `audio\dsp\flexframegen_write_samples` — write samples of assembled frame, two samples at a time, returning '1' when frame is complete, '0' otherwise.
- `audio\dsp\flexframegenprops_init_default`
- `audio\dsp\flexframesync_create`
- `audio\dsp\flexframesync_debug_disable`
- `audio\dsp\flexframesync_debug_enable`
- `audio\dsp\flexframesync_debug_print` — Export debugging to particular file
- `audio\dsp\flexframesync_decode_header_soft` — enable or disable soft decoding of header
- `audio\dsp\flexframesync_decode_payload_soft` — enable or disable soft decoding of payload
- `audio\dsp\flexframesync_destroy`
- `audio\dsp\flexframesync_execute` — push samples through frame synchronizer
- `audio\dsp\flexframesync_get_framedatastats` — Get frame data statistics
- `audio\dsp\flexframesync_is_frame_open` — has frame been detected?
- `audio\dsp\flexframesync_print` — print frame synchronizer internal properties
- `audio\dsp\flexframesync_reset` — reset frame synchronizer internal state
- `audio\dsp\flexframesync_reset_framedatastats` — Reset frame data statistics
- `audio\dsp\flexframesync_set_header_len` — change length of user-defined region in header
- `audio\dsp\flexframesync_set_header_props` — set properties for header section
- `audio\dsp\framedatastats_print`
- `audio\dsp\framedatastats_reset`
- `audio\dsp\framegen64_copy` — Copy frame generator object
- `audio\dsp\framegen64_create`
- `audio\dsp\framegen64_destroy` — Destroy frame generator, freeing all internal memory
- `audio\dsp\framegen64_execute` — Generate frame given input header and payload fields
- `audio\dsp\framegen64_print` — print frame generator internal properties
- `audio\dsp\framesync64_copy` — Copy frame synchronizer object
- `audio\dsp\framesync64_create`
- `audio\dsp\framesync64_debug_disable`
- `audio\dsp\framesync64_debug_enable`
- `audio\dsp\framesync64_debug_print`
- `audio\dsp\framesync64_destroy` — Destroy frame synchronizer, freeing all internal memory
- `audio\dsp\framesync64_execute` — Push samples through frame synchronizer
- `audio\dsp\framesync64_get_filename` — get name of last file written
- `audio\dsp\framesync64_get_framedatastats` — Get frame data statistics
- `audio\dsp\framesync64_get_num_files_exported` — get number of files exported
- `audio\dsp\framesync64_get_prefix` — get prefix for exporting debugging files
- `audio\dsp\framesync64_get_threshold` — Get frame detection threshold
- `audio\dsp\framesync64_print` — Print frame synchronizer internal properties
- `audio\dsp\framesync64_reset` — Reset frame synchronizer internal state
- `audio\dsp\framesync64_reset_framedatastats` — Reset frame data statistics
- `audio\dsp\framesync64_set_callback` — Set the callback function
- `audio\dsp\framesync64_set_prefix` — set prefix for exporting debugging files, default: "framesync64"
- `audio\dsp\framesync64_set_range` — Set carrier frequency offset detection range.
- `audio\dsp\framesync64_set_threshold` — Set frame detection threshold
- `audio\dsp\framesync64_set_userdata` — Set the user-defined data field
- `audio\dsp\framesyncstats_init_default` — initialize framesyncstats object on default
- `audio\dsp\framesyncstats_print`


<a id="family-dsp-ofdm"></a>
### OFDM frames

- `audio\dsp\ofdmflexframegen_assemble` — Assemble a frame from an array of data (NULL pointers will use random data)
- `audio\dsp\ofdmflexframegen_create` — Create OFDM flexible framing generator object
- `audio\dsp\ofdmflexframegen_destroy`
- `audio\dsp\ofdmflexframegen_getframelen` — Get length of frame (symbols)
- `audio\dsp\ofdmflexframegen_getprops` — Get frame generator properties
- `audio\dsp\ofdmflexframegen_is_assembled`
- `audio\dsp\ofdmflexframegen_print` — Print parameters, properties, etc.
- `audio\dsp\ofdmflexframegen_reset` — Reset ofdmflexframegen object internals
- `audio\dsp\ofdmflexframegen_set_header_len` — Set user-defined header length
- `audio\dsp\ofdmflexframegen_set_header_props` — Set user-defined header properties
- `audio\dsp\ofdmflexframegen_setprops` — Set frame generator properties
- `audio\dsp\ofdmflexframegen_write` — Write samples of assembled frame
- `audio\dsp\ofdmflexframegenprops_init_default`
- `audio\dsp\ofdmflexframesync_create` — create OFDM flexible framing synchronizer object
- `audio\dsp\ofdmflexframesync_debug_disable` — Disable debugging of frame synchronizer object
- `audio\dsp\ofdmflexframesync_debug_enable` — Enable debugging of frame synchronizer object
- `audio\dsp\ofdmflexframesync_debug_print` — Export debugging data to file
- `audio\dsp\ofdmflexframesync_decode_header_soft` — Decode header field (soft-decision decoding)
- `audio\dsp\ofdmflexframesync_decode_payload_soft` — Decode payload field (soft-decision decoding)
- `audio\dsp\ofdmflexframesync_destroy`
- `audio\dsp\ofdmflexframesync_execute` — Process a block of samples through the frame synchronizer
- `audio\dsp\ofdmflexframesync_get_cfo` — query the received carrier offset estimate
- `audio\dsp\ofdmflexframesync_get_framedatastats` — Get frame data statistics
- `audio\dsp\ofdmflexframesync_get_rssi` — query the received signal strength indication
- `audio\dsp\ofdmflexframesync_is_frame_open`
- `audio\dsp\ofdmflexframesync_print` — Print parameters, properties, etc.
- `audio\dsp\ofdmflexframesync_reset` — Reset frame synchronizer object internal state
- `audio\dsp\ofdmflexframesync_reset_framedatastats` — Reset frame data statistics
- `audio\dsp\ofdmflexframesync_set_callback` — Set the user-defined callback function
- `audio\dsp\ofdmflexframesync_set_cfo` — set the received carrier offset estimate
- `audio\dsp\ofdmflexframesync_set_header_len` — Set user-defined header length
- `audio\dsp\ofdmflexframesync_set_header_props` — Set user-defined header properties
- `audio\dsp\ofdmflexframesync_set_userdata` — Set the user-defined data field
- `audio\dsp\ofdmframe_init_default_sctype` — initialize default subcarrier allocation
- `audio\dsp\ofdmframe_init_sctype_range` — initialize default subcarrier allocation
- `audio\dsp\ofdmframe_print_sctype` — print subcarrier allocation to screen
- `audio\dsp\ofdmframe_validate_sctype` — validate subcarrier type (count number of null, pilot, and data subcarriers in the allocation)
- `audio\dsp\ofdmframegen_create` — Create OFDM framing generator object
- `audio\dsp\ofdmframegen_destroy` — Destroy OFDM framing generator object
- `audio\dsp\ofdmframegen_print` — Print OFDM framing generator object to stdout
- `audio\dsp\ofdmframegen_reset`
- `audio\dsp\ofdmframegen_write_S0a` — Write first S0 symbol
- `audio\dsp\ofdmframegen_write_S0b` — Write second S0 symbol to output buffer
- `audio\dsp\ofdmframegen_write_S1` — Write S1 symbol to output buffer
- `audio\dsp\ofdmframegen_writesymbol` — Write data symbol to output buffer
- `audio\dsp\ofdmframegen_writetail` — Write tail to output buffer
- `audio\dsp\ofdmframesync_create` — Create OFDM framing synchronizer object
- `audio\dsp\ofdmframesync_debug_disable`
- `audio\dsp\ofdmframesync_debug_enable`
- `audio\dsp\ofdmframesync_debug_print` — Export debugging to particular file
- `audio\dsp\ofdmframesync_destroy` — Destroy OFDM framing synchronizer object, freeing all internal memory
- `audio\dsp\ofdmframesync_execute` — Process sample in buffer (detect preamble, synchronize, etc.)
- `audio\dsp\ofdmframesync_get_cfo` — Get current carrier offset estimate
- `audio\dsp\ofdmframesync_get_rssi` — Get received signal strength indication (RSSI)
- `audio\dsp\ofdmframesync_is_frame_open`
- `audio\dsp\ofdmframesync_print` — Print OFDM framing synchronizer object to stdout
- `audio\dsp\ofdmframesync_reset` — Reset OFDM framing synchronizer object
- `audio\dsp\ofdmframesync_set_cfo` — Set carrier offset estimate


<a id="family-dsp-pilot"></a>
### Pilot symbols

- `audio\dsp\qpilot_frame_len` — get length of frame with a particular payload length and pilot spacing
- `audio\dsp\qpilotgen_get_frame_len` — Get length of frame including pilots [symbols]
- `audio\dsp\qpilotsync_get_frame_len` — Get length of frame including pilots [symbols]


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
