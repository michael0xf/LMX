# Modulation and demodulation

Modulation and demodulation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

A modulator turns symbols into signal samples; a demodulator estimates symbols from received samples. Select a scheme and its parameters when creating the object; separate methods return hard decisions or soft information for a decoder.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-modulation"></a>
## Modulation and demodulation

Convert symbols to signals and recover symbols from received signals.


<a id="family-dsp-amp"></a>
### Amplitude modulation

- `audio\dsp\ampmodem_create`
- `audio\dsp\ampmodem_demodulate` — demodulate a single sample
- `audio\dsp\ampmodem_demodulate_block` — demodulate a block of samples
- `audio\dsp\ampmodem_destroy`
- `audio\dsp\ampmodem_get_delay_demod` — get delay from demodulation operation
- `audio\dsp\ampmodem_get_delay_mod` — get delay from modulation operation
- `audio\dsp\ampmodem_modulate` — modulate a single sample
- `audio\dsp\ampmodem_modulate_block` — modulate block of samples
- `audio\dsp\ampmodem_print` — print ampmodem object internals
- `audio\dsp\ampmodem_reset` — reset ampmodem object state


<a id="family-dsp-cpfsk"></a>
### Continuous-phase frequency modulation

- `audio\dsp\cpfskdem_copy` — Copy object including all internal objects and state
- `audio\dsp\cpfskdem_create`
- `audio\dsp\cpfskdem_create_gmsk` — create demodulator object for Gauss minimum-shift keying
- `audio\dsp\cpfskdem_create_msk` — create demodulator object for minimum-shift keying
- `audio\dsp\cpfskdem_demodulate` — demodulate array of samples, assuming perfect timing
- `audio\dsp\cpfskdem_destroy` — Destroy demodulator object, freeing all internal memory
- `audio\dsp\cpfskdem_get_beta` — Get demodulator's bandwidth parameter
- `audio\dsp\cpfskdem_get_bits_per_symbol` — Get demodulator's number of bits per symbol
- `audio\dsp\cpfskdem_get_delay` — Get demodulator's transmit delay [symbols]
- `audio\dsp\cpfskdem_get_modulation_index` — Get demodulator's modulation index
- `audio\dsp\cpfskdem_get_samples_per_symbol` — Get demodulator's number of samples per symbol
- `audio\dsp\cpfskdem_get_type` — Get demodulator's filter type
- `audio\dsp\cpfskdem_print` — Print demodulator object internals
- `audio\dsp\cpfskdem_reset` — Reset object's internal state
- `audio\dsp\cpfskmod_copy` — Copy object including all internal objects and state
- `audio\dsp\cpfskmod_create` — create cpfskmod object (frequency modulator)
- `audio\dsp\cpfskmod_create_gmsk` — create modulator object for Gauss minimum-shift keying
- `audio\dsp\cpfskmod_create_msk` — create modulator object for minimum-shift keying
- `audio\dsp\cpfskmod_destroy` — Destroy modulator object, freeing all allocate memory
- `audio\dsp\cpfskmod_get_beta` — Get modulator's bandwidth parameter
- `audio\dsp\cpfskmod_get_bits_per_symbol` — Get modulator's number of bits per symbol
- `audio\dsp\cpfskmod_get_delay` — Get modulator's filter delay [symbols]
- `audio\dsp\cpfskmod_get_modulation_index` — Get modulator's modulation index
- `audio\dsp\cpfskmod_get_samples_per_symbol` — Get modulator's number of samples per symbol
- `audio\dsp\cpfskmod_get_type` — Get modulator's filter type
- `audio\dsp\cpfskmod_modulate` — Modulate an input symbol into a series of output samples, taking into account the current state of the modulator's internal filter
- `audio\dsp\cpfskmod_print` — Print modulator status to stdout
- `audio\dsp\cpfskmod_reset` — Reset internal state of modulator object


<a id="family-dsp-freq"></a>
### Frequency modulation

- `audio\dsp\freqdem_create` — Create freqdem object (frequency demodulator)
- `audio\dsp\freqdem_demodulate` — Demodulate complex input sample and resulting real-valued
- `audio\dsp\freqdem_demodulate_block` — Demodulate block of samples
- `audio\dsp\freqdem_destroy`
- `audio\dsp\freqdem_print` — Print freqdem object internals
- `audio\dsp\freqdem_reset` — Reset object's internal state
- `audio\dsp\freqmod_create` — Create freqmod object with a particular modulation factor
- `audio\dsp\freqmod_destroy` — Destroy freqmod object, freeing all internal memory
- `audio\dsp\freqmod_modulate` — Modulate single sample, producing single output sample at complex baseband.
- `audio\dsp\freqmod_modulate_block` — Modulate block of samples
- `audio\dsp\freqmod_print` — Print freqmod object internals to stdout
- `audio\dsp\freqmod_reset` — Reset object's internal state


<a id="family-dsp-fsk"></a>
### FSK modulation

- `audio\dsp\fskdem_copy` — Copy object recursively including all internal objects and state
- `audio\dsp\fskdem_create` — create fskdem object (frequency demodulator)
- `audio\dsp\fskdem_demodulate` — demodulate symbol, assuming perfect symbol timing
- `audio\dsp\fskdem_destroy`
- `audio\dsp\fskdem_get_frequency_error` — get demodulator frequency error
- `audio\dsp\fskdem_get_symbol_energy` — get energy for a particular symbol within a certain range
- `audio\dsp\fskdem_print` — print fskdem object internals
- `audio\dsp\fskdem_reset` — Reset object's internal state
- `audio\dsp\fskframegen_assemble` — Assemble payload for FSK frame
- `audio\dsp\fskframegen_create` — Create M-FSK frame generator
- `audio\dsp\fskframegen_destroy` — Destroy FSK frame generator, freeing all internal memory
- `audio\dsp\fskframegen_getframelen` — Get length of assembled frame (number of samples)
- `audio\dsp\fskframegen_print` — Print FSK frame generator internals to stdout
- `audio\dsp\fskframegen_reset` — Reset FSK frame generator
- `audio\dsp\fskframegen_write_samples` — Write a block of samples to an output buffer
- `audio\dsp\fskframesync_create` — Create M-FSK frame synchronizer
- `audio\dsp\fskframesync_debug_disable` — Disable debugging for frame synchronizer object
- `audio\dsp\fskframesync_debug_enable` — Enable debugging for frame synchronizer object
- `audio\dsp\fskframesync_debug_export` — Export debugging info for frame synchronizer object to file
- `audio\dsp\fskframesync_destroy` — Destroy frame synchronizer object, freeing all internal memory
- `audio\dsp\fskframesync_execute` — Run frame synchronizer on single input sample
- `audio\dsp\fskframesync_execute_block` — Run frame synchronizer on a block of samples
- `audio\dsp\fskframesync_print` — Print frame synchronizer to stdout
- `audio\dsp\fskframesync_reset` — Reset FSK frame synchronizer
- `audio\dsp\fskmod_copy` — Copy object recursively including all internal objects and state
- `audio\dsp\fskmod_create` — Create fskmod object (frequency modulator)
- `audio\dsp\fskmod_destroy`
- `audio\dsp\fskmod_modulate` — Modulate a single input sample to an output buffer
- `audio\dsp\fskmod_print` — Print fskmod object internals to stdout
- `audio\dsp\fskmod_reset` — Reset object's internal state


<a id="family-dsp-gmsk"></a>
### GMSK modulation

- `audio\dsp\gmskdem_copy` — Copy object recursively including all internal objects and state
- `audio\dsp\gmskdem_create`
- `audio\dsp\gmskdem_demodulate` — demodulate symbol, assuming perfect symbol timing
- `audio\dsp\gmskdem_destroy` — Destroy demodulator, freeing all internal memory
- `audio\dsp\gmskdem_print` — Print demodulator object to stdout
- `audio\dsp\gmskdem_reset` — Reset demodulator object's internal state
- `audio\dsp\gmskdem_set_eq_bw` — Set demodulator equalization bandwidth
- `audio\dsp\gmskframegen_assemble`
- `audio\dsp\gmskframegen_assemble_default` — assemble default frame with a particular size payload
- `audio\dsp\gmskframegen_create` — create default GMSK frame generator (k=2, m=3, BT=0.5)
- `audio\dsp\gmskframegen_create_set` — create GMSK frame generator with specific parameters
- `audio\dsp\gmskframegen_destroy`
- `audio\dsp\gmskframegen_getframelen`
- `audio\dsp\gmskframegen_is_assembled`
- `audio\dsp\gmskframegen_print`
- `audio\dsp\gmskframegen_reset`
- `audio\dsp\gmskframegen_set_header_len`
- `audio\dsp\gmskframegen_write` — write samples of assembled frame
- `audio\dsp\gmskframegen_write_samples`
- `audio\dsp\gmskframesync_create` — create GMSK frame synchronizer with default parameters (k=2, m=3, BT=0.5)
- `audio\dsp\gmskframesync_create_set` — create GMSK frame synchronizer
- `audio\dsp\gmskframesync_debug_disable`
- `audio\dsp\gmskframesync_debug_enable`
- `audio\dsp\gmskframesync_debug_print`
- `audio\dsp\gmskframesync_destroy`
- `audio\dsp\gmskframesync_execute`
- `audio\dsp\gmskframesync_get_framedatastats`
- `audio\dsp\gmskframesync_is_frame_open`
- `audio\dsp\gmskframesync_print`
- `audio\dsp\gmskframesync_reset`
- `audio\dsp\gmskframesync_reset_framedatastats`
- `audio\dsp\gmskframesync_set_header_len`
- `audio\dsp\gmskmod_copy` — Copy object recursively including all internal objects and state
- `audio\dsp\gmskmod_create`
- `audio\dsp\gmskmod_destroy` — Destroy modulator, freeing all internal memory
- `audio\dsp\gmskmod_modulate` — Modulate a single sample to an output buffer
- `audio\dsp\gmskmod_print` — Print modulator object to stdout
- `audio\dsp\gmskmod_reset` — Reset modulator object's internal state


<a id="family-dsp-modem"></a>
### Symbol modulation

- `audio\dsp\liquid_modem_is_apsk`
- `audio\dsp\liquid_modem_is_ask`
- `audio\dsp\liquid_modem_is_dpsk`
- `audio\dsp\liquid_modem_is_psk` — query basic modulation types
- `audio\dsp\liquid_modem_is_qam`
- `audio\dsp\modem_copy` — Copy object including all internal objects and state
- `audio\dsp\modem_create` — Linear modulator/demodulator (modem) object
- `audio\dsp\modem_create_arbitrary` — Create linear digital modem object with arbitrary constellation points defined by an external table of symbols.
- `audio\dsp\modem_demodulate` — Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it.
- `audio\dsp\modem_demodulate_soft` — Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output.
- `audio\dsp\modem_destroy` — Destroy modem object, freeing all allocated memory
- `audio\dsp\modem_get_bps` — Get number of bits per symbol (bps) of modem object
- `audio\dsp\modem_get_demodulator_evm` — Get demodulator error vector magnitude
- `audio\dsp\modem_get_demodulator_phase_error` — Get demodulator phase error
- `audio\dsp\modem_get_demodulator_sample` — Get demodulator's estimated transmit sample
- `audio\dsp\modem_get_scheme` — Get modulation scheme of modem object
- `audio\dsp\modem_modulate` — Modulate input symbol (bits) and generate output complex sample
- `audio\dsp\modem_print` — Print modem status to stdout
- `audio\dsp\modem_recreate` — Recreate modulation scheme, re-allocating memory as necessary
- `audio\dsp\modem_reset` — Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless
- `audio\dsp\modemcf_copy` — Copy object including all internal objects and state
- `audio\dsp\modemcf_create` — Linear modulator/demodulator (modem) object
- `audio\dsp\modemcf_create_arbitrary` — Create linear digital modem object with arbitrary constellation points defined by an external table of symbols.
- `audio\dsp\modemcf_demodulate` — Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it.
- `audio\dsp\modemcf_demodulate_soft` — Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output.
- `audio\dsp\modemcf_destroy` — Destroy modem object, freeing all allocated memory
- `audio\dsp\modemcf_get_bps` — Get number of bits per symbol (bps) of modem object
- `audio\dsp\modemcf_get_demodulator_evm` — Get demodulator error vector magnitude
- `audio\dsp\modemcf_get_demodulator_phase_error` — Get demodulator phase error
- `audio\dsp\modemcf_get_demodulator_sample` — Get demodulator's estimated transmit sample
- `audio\dsp\modemcf_get_scheme` — Get modulation scheme of modem object
- `audio\dsp\modemcf_modulate` — Modulate input symbol (bits) and generate output complex sample
- `audio\dsp\modemcf_print` — Print modem status to stdout
- `audio\dsp\modemcf_recreate` — Recreate modulation scheme, re-allocating memory as necessary
- `audio\dsp\modemcf_reset` — Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless


<a id="family-dsp-detector"></a>
### Sequence detection and synchronization

- `audio\dsp\qdetector_cccf_create_cpfsk` — create detector from sequence of CP-FSK symbols (assuming one bit/symbol)
- `audio\dsp\qdetector_cccf_create_gmsk` — create detector from sequence of GMSK symbols
- `audio\dsp\qdsync_cccf_create_cpfsk` — create detector with sequence of CP-FSK symbols


<a id="family-dsp-packet"></a>
### Packets and payload coding

- `audio\dsp\qpacketmodem_configure` — Configure object with particular parameters
- `audio\dsp\qpacketmodem_copy` — Copy object including all internal objects and state
- `audio\dsp\qpacketmodem_create`
- `audio\dsp\qpacketmodem_decode`
- `audio\dsp\qpacketmodem_decode_bits` — decode packet from demodulated frame bits (soft-decision decoding)
- `audio\dsp\qpacketmodem_decode_soft`
- `audio\dsp\qpacketmodem_decode_soft_payload` — Decode entire packet, assuming that entire frame has been received.
- `audio\dsp\qpacketmodem_decode_soft_sym` — decode symbol from modulated frame samples, returning flag if all symbols received
- `audio\dsp\qpacketmodem_decode_syms` — decode packet from demodulated frame symbol indices (hard-decision decoding)
- `audio\dsp\qpacketmodem_destroy` — Destroy object, freeing all allocated memory
- `audio\dsp\qpacketmodem_encode` — encode and modulate packet into modulated frame samples
- `audio\dsp\qpacketmodem_encode_syms` — encode packet into un-modulated frame symbol indices
- `audio\dsp\qpacketmodem_get_crc` — Get data integrity check, e.g. LIQUID_CRC_32
- `audio\dsp\qpacketmodem_get_demodulator_evm` — Get demodulator error-vector magnitude after frame was received
- `audio\dsp\qpacketmodem_get_demodulator_phase_error` — Get demodulator phase error (instantaneous) [radians]
- `audio\dsp\qpacketmodem_get_fec0` — Get inner forward error-correction scheme, e.g. LIQUID_GOLAY_2412
- `audio\dsp\qpacketmodem_get_fec1` — Get outer forward error-correction scheme, e.g. LIQUID_GOLAY_2412
- `audio\dsp\qpacketmodem_get_frame_len` — Get length of encoded frame in symbols
- `audio\dsp\qpacketmodem_get_modscheme` — Get modulation scheme, e.g. LIQUID_MODEM_QPSK
- `audio\dsp\qpacketmodem_get_payload_len` — Get unencoded/decoded payload length (bytes)
- `audio\dsp\qpacketmodem_print` — Print modem status to stdout
- `audio\dsp\qpacketmodem_reset` — Reset internal state of modem object


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
