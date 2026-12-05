# Modulation and demodulation

Modulation and demodulation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A modulator turns symbols into signal samples; a demodulator estimates symbols from received samples. Select a scheme and its parameters when creating the object; separate methods return hard decisions or soft information for a decoder.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-modulation"></a>
## Modulation and demodulation

Convert symbols to signals and recover symbols from received signals.


<a id="family-dsp-amp"></a>
### Amplitude modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_mod_index`, `_type`, `_suppressed_carrier` | AM index/type and suppressed-carrier flag. |
| `_x`, `_y`, `_m`, `_r`, `_s`, `_n` | Real message and complex radio signal; modulate converts message to signal, demodulate reverses this. Block forms process `_n` samples. |

- [`audio\dsp\ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L46109)
- [`audio\dsp\ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L46110) — demodulate a single sample
- [`audio\dsp\ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L46111) — demodulate a block of samples
- [`audio\dsp\ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46112)
- [`audio\dsp\ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L46113) — get delay from demodulation operation
- [`audio\dsp\ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L46114) — get delay from modulation operation
- [`audio\dsp\ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L46115) — modulate a single sample
- [`audio\dsp\ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L46116) — modulate block of samples
- [`audio\dsp\ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L46117) — print ampmodem object internals
- [`audio\dsp\ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L46118) — reset ampmodem object state


<a id="family-dsp-cpfsk"></a>
### Continuous-phase frequency modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_bps`, `_h`, `_k`, `_m`, `_beta`, `_type`, `_BT` | Bits per symbol, CPFSK index, samples per symbol, filter delay in symbols, pulse roll-off/type; `_BT` is MSK bandwidth–time. |
| `_s`, `_y` | Symbol index and buffer of `_k` samples: the modulator writes the buffer, the demodulator reads it. |

- [`audio\dsp\cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L46285) — Copy object including all internal objects and state
- [`audio\dsp\cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L46286)
- [`audio\dsp\cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L46287) — create demodulator object for Gauss minimum-shift keying
- [`audio\dsp\cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L46288) — create demodulator object for minimum-shift keying
- [`audio\dsp\cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L46289) — demodulate array of samples, assuming perfect timing
- [`audio\dsp\cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46290) — Destroy demodulator object, freeing all internal memory
- [`audio\dsp\cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L46291) — Get demodulator's bandwidth parameter
- [`audio\dsp\cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L46292) — Get demodulator's number of bits per symbol
- [`audio\dsp\cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L46293) — Get demodulator's transmit delay [symbols]
- [`audio\dsp\cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L46294) — Get demodulator's modulation index
- [`audio\dsp\cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L46295) — Get demodulator's number of samples per symbol
- [`audio\dsp\cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L46296) — Get demodulator's filter type
- [`audio\dsp\cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L46297) — Print demodulator object internals
- [`audio\dsp\cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L46298) — Reset object's internal state
- [`audio\dsp\cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L46299) — Copy object including all internal objects and state
- [`audio\dsp\cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L46300) — create cpfskmod object (frequency modulator)
- [`audio\dsp\cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L46301) — create modulator object for Gauss minimum-shift keying
- [`audio\dsp\cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L46302) — create modulator object for minimum-shift keying
- [`audio\dsp\cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46303) — Destroy modulator object, freeing all allocate memory
- [`audio\dsp\cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L46304) — Get modulator's bandwidth parameter
- [`audio\dsp\cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L46305) — Get modulator's number of bits per symbol
- [`audio\dsp\cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L46306) — Get modulator's filter delay [symbols]
- [`audio\dsp\cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L46307) — Get modulator's modulation index
- [`audio\dsp\cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L46308) — Get modulator's number of samples per symbol
- [`audio\dsp\cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L46309) — Get modulator's filter type
- [`audio\dsp\cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L46310) — Modulate an input symbol into a series of output samples, taking into account the current state of the modulator's internal filter
- [`audio\dsp\cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L46311) — Print modulator status to stdout
- [`audio\dsp\cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L46312) — Reset internal state of modulator object


<a id="family-dsp-freq"></a>
### Frequency modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_kf` | FM frequency-deviation factor. |
| `_m`, `_s`, `_r`, `_n` | Real message and complex signal; direction follows modulate/demodulate, with `_n` samples per block. |

- [`audio\dsp\freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L46926) — Create freqdem object (frequency demodulator)
- [`audio\dsp\freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L46927) — Demodulate complex input sample and resulting real-valued
- [`audio\dsp\freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L46928) — Demodulate block of samples
- [`audio\dsp\freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46929)
- [`audio\dsp\freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L46930) — Print freqdem object internals
- [`audio\dsp\freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L46931) — Reset object's internal state
- [`audio\dsp\freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L46932) — Create freqmod object with a particular modulation factor
- [`audio\dsp\freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46933) — Destroy freqmod object, freeing all internal memory
- [`audio\dsp\freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L46934) — Modulate single sample, producing single output sample at complex baseband.
- [`audio\dsp\freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L46935) — Modulate block of samples
- [`audio\dsp\freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L46936) — Print freqmod object internals to stdout
- [`audio\dsp\freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L46937) — Reset object's internal state


<a id="family-dsp-fsk"></a>
### FSK modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_m`, `_k`, `_bandwidth` | Bits per FSK symbol, samples per symbol and bandwidth relative to sample rate. |
| `_s`, `_buf`, `_buf_len` | Symbol index, sample buffer and length; modulation writes the signal, demodulation reads it. |
| `_header`, `_payload`, `_payload_len` | Header bytes, payload and payload byte length for a frame. |
| `_callback`, `_userdata` | Frame-reception callback and user data. |

- [`audio\dsp\fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L46938) — Copy object recursively including all internal objects and state
- [`audio\dsp\fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L46939) — create fskdem object (frequency demodulator)
- [`audio\dsp\fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L46940) — demodulate symbol, assuming perfect symbol timing
- [`audio\dsp\fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46941)
- [`audio\dsp\fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L46942) — get demodulator frequency error
- [`audio\dsp\fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L46943) — get energy for a particular symbol within a certain range
- [`audio\dsp\fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L46944) — print fskdem object internals
- [`audio\dsp\fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L46945) — Reset object's internal state
- [`audio\dsp\fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L46946) — Assemble payload for FSK frame
- [`audio\dsp\fskframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L46947) — Create M-FSK frame generator
- [`audio\dsp\fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46948) — Destroy FSK frame generator, freeing all internal memory
- [`audio\dsp\fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L46949) — Get length of assembled frame (number of samples)
- [`audio\dsp\fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L46950) — Print FSK frame generator internals to stdout
- [`audio\dsp\fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L46951) — Reset FSK frame generator
- [`audio\dsp\fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L46952) — Write a block of samples to an output buffer
- [`audio\dsp\fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L46953) — Create M-FSK frame synchronizer
- [`audio\dsp\fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L46954) — Disable debugging for frame synchronizer object
- [`audio\dsp\fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L46955) — Enable debugging for frame synchronizer object
- [`audio\dsp\fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L46956) — Export debugging info for frame synchronizer object to file
- [`audio\dsp\fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46957) — Destroy frame synchronizer object, freeing all internal memory
- [`audio\dsp\fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L46958) — Run frame synchronizer on single input sample
- [`audio\dsp\fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46959) — Run frame synchronizer on a block of samples
- [`audio\dsp\fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L46960) — Print frame synchronizer to stdout
- [`audio\dsp\fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L46961) — Reset FSK frame synchronizer
- [`audio\dsp\fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L46962) — Copy object recursively including all internal objects and state
- [`audio\dsp\fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L46963) — Create fskmod object (frequency modulator)
- [`audio\dsp\fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46964)
- [`audio\dsp\fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L46965) — Modulate a single input sample to an output buffer
- [`audio\dsp\fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L46966) — Print fskmod object internals to stdout
- [`audio\dsp\fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L46967) — Reset object's internal state


<a id="family-dsp-gmsk"></a>
### GMSK modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_k`, `_m`, `_BT` | Samples per symbol, filter delay in symbols and Gaussian-filter bandwidth–time. |
| `_sym`, `_y`, `_buf`, `_len`, `_buf_len`, `_x` | Symbol/samples and processed block length; the transmitter writes the signal and the receiver reads it. |
| `_header`, `_payload`, `_payload_len`, `_check`, `_fec0`, `_fec1` | Header, payload bytes, length, integrity check and two FEC stages. |
| `_callback`, `_userdata` | Received-frame callback and user data. |

- [`audio\dsp\gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L46977) — Copy object recursively including all internal objects and state
- [`audio\dsp\gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L46978)
- [`audio\dsp\gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L46979) — demodulate symbol, assuming perfect symbol timing
- [`audio\dsp\gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46980) — Destroy demodulator, freeing all internal memory
- [`audio\dsp\gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L46981) — Print demodulator object to stdout
- [`audio\dsp\gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L46982) — Reset demodulator object's internal state
- [`audio\dsp\gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L46983) — Set demodulator equalization bandwidth
- [`audio\dsp\gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L46984)
- [`audio\dsp\gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L46985) — assemble default frame with a particular size payload
- [`audio\dsp\gmskframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L46986) — create default GMSK frame generator (k=2, m=3, BT=0.5)
- [`audio\dsp\gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L46987) — create GMSK frame generator with specific parameters
- [`audio\dsp\gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46988)
- [`audio\dsp\gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L46989)
- [`audio\dsp\gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L46990)
- [`audio\dsp\gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L46991)
- [`audio\dsp\gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L46992)
- [`audio\dsp\gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L46993)
- [`audio\dsp\gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L46994) — write samples of assembled frame
- [`audio\dsp\gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L46995)
- [`audio\dsp\gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L46996) — create GMSK frame synchronizer with default parameters (k=2, m=3, BT=0.5)
- [`audio\dsp\gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L46997) — create GMSK frame synchronizer
- [`audio\dsp\gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L46998)
- [`audio\dsp\gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L46999)
- [`audio\dsp\gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L47000)
- [`audio\dsp\gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47001)
- [`audio\dsp\gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L47002)
- [`audio\dsp\gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L47003)
- [`audio\dsp\gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L47004)
- [`audio\dsp\gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L47005)
- [`audio\dsp\gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L47006)
- [`audio\dsp\gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L47007)
- [`audio\dsp\gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L47008)
- [`audio\dsp\gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L47009) — Copy object recursively including all internal objects and state
- [`audio\dsp\gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L47010)
- [`audio\dsp\gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47011) — Destroy modulator, freeing all internal memory
- [`audio\dsp\gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L47012) — Modulate a single sample to an output buffer
- [`audio\dsp\gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L47013) — Print modulator object to stdout
- [`audio\dsp\gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L47014) — Reset modulator object's internal state


<a id="family-dsp-modem"></a>
### Symbol modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ms`, `_scheme`, `_table`, `_M` | Modulation scheme or a table of `_M` complex constellation points. |
| `_s`, `_x`, `_y` | Integer symbol index and complex sample: modulate produces the sample, demodulate recovers the index. |
| `_soft_bits`, `_x_hat` | Soft bit decisions and the estimated nearest constellation point. |

- [`audio\dsp\liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L47323)
- [`audio\dsp\liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L47324)
- [`audio\dsp\liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L47325)
- [`audio\dsp\liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L47326) — query basic modulation types
- [`audio\dsp\liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L47327)
- [`audio\dsp\modem_copy`](../../docs/core_catalog/bindings/audio.lm2#L47518) — Copy object including all internal objects and state
- [`audio\dsp\modem_create`](../../docs/core_catalog/bindings/audio.lm2#L47519) — Linear modulator/demodulator (modem) object
- [`audio\dsp\modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L47520) — Create linear digital modem object with arbitrary constellation points defined by an external table of symbols.
- [`audio\dsp\modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L47521) — Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it.
- [`audio\dsp\modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L47522) — Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output.
- [`audio\dsp\modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47523) — Destroy modem object, freeing all allocated memory
- [`audio\dsp\modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L47525) — Get number of bits per symbol (bps) of modem object
- [`audio\dsp\modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L47526) — Get demodulator error vector magnitude
- [`audio\dsp\modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L47527) — Get demodulator phase error
- [`audio\dsp\modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L47528) — Get demodulator's estimated transmit sample
- [`audio\dsp\modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L47529) — Get modulation scheme of modem object
- [`audio\dsp\modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L47530) — Modulate input symbol (bits) and generate output complex sample
- [`audio\dsp\modem_print`](../../docs/core_catalog/bindings/audio.lm2#L47531) — Print modem status to stdout
- [`audio\dsp\modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L47532) — Recreate modulation scheme, re-allocating memory as necessary
- [`audio\dsp\modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L47533) — Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless
- [`audio\dsp\modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47534) — Copy object including all internal objects and state
- [`audio\dsp\modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47535) — Linear modulator/demodulator (modem) object
- [`audio\dsp\modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L47536) — Create linear digital modem object with arbitrary constellation points defined by an external table of symbols.
- [`audio\dsp\modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L47537) — Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it.
- [`audio\dsp\modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L47538) — Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output.
- [`audio\dsp\modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47539) — Destroy modem object, freeing all allocated memory
- [`audio\dsp\modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L47541) — Get number of bits per symbol (bps) of modem object
- [`audio\dsp\modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L47542) — Get demodulator error vector magnitude
- [`audio\dsp\modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L47543) — Get demodulator phase error
- [`audio\dsp\modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L47544) — Get demodulator's estimated transmit sample
- [`audio\dsp\modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L47545) — Get modulation scheme of modem object
- [`audio\dsp\modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L47546) — Modulate input symbol (bits) and generate output complex sample
- [`audio\dsp\modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47547) — Print modem status to stdout
- [`audio\dsp\modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L47548) — Recreate modulation scheme, re-allocating memory as necessary
- [`audio\dsp\modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47549) — Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless


<a id="family-dsp-detector"></a>
### Sequence detection and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `_sequence`, `_sequence_len`, `_seq`, `_seq_len` | Known symbol/sample sequence and its length. |
| `_k`, `_m`, `_beta`, `_bps`, `_h`, `_type`, `_ftype`, `_cpfsk_type` | Reference-shaping parameters: samples per symbol, delay, roll-off, bit width and modulation type. |
| `_callback`, `_context` | Detection callback and user data. |

- [`audio\dsp\qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L47820) — create detector from sequence of CP-FSK symbols (assuming one bit/symbol)
- [`audio\dsp\qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L47821) — create detector from sequence of GMSK symbols
- [`audio\dsp\qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L47841) — create detector with sequence of CP-FSK symbols


<a id="family-dsp-packet"></a>
### Packets and payload coding

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload`, `_payload_len` | Payload and byte length; encode reads it, decode reconstructs it. |
| `_frame`, `_syms`, `_bits`, `_symbol` | Encoded frame, symbol array or bits for the selected processing stage. |
| `_check`, `_fec0`, `_fec1`, `_ms` | Integrity check, inner/outer FEC and modulation scheme. |

- [`audio\dsp\qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L47869) — Configure object with particular parameters
- [`audio\dsp\qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L47870) — Copy object including all internal objects and state
- [`audio\dsp\qpacketmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L47871)
- [`audio\dsp\qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L47872)
- [`audio\dsp\qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L47873) — decode packet from demodulated frame bits (soft-decision decoding)
- [`audio\dsp\qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L47874)
- [`audio\dsp\qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L47875) — Decode entire packet, assuming that entire frame has been received.
- [`audio\dsp\qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L47876) — decode symbol from modulated frame samples, returning flag if all symbols received
- [`audio\dsp\qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L47877) — decode packet from demodulated frame symbol indices (hard-decision decoding)
- [`audio\dsp\qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47878) — Destroy object, freeing all allocated memory
- [`audio\dsp\qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L47879) — encode and modulate packet into modulated frame samples
- [`audio\dsp\qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L47880) — encode packet into un-modulated frame symbol indices
- [`audio\dsp\qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L47881) — Get data integrity check, e.g. LIQUID_CRC_32
- [`audio\dsp\qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L47882) — Get demodulator error-vector magnitude after frame was received
- [`audio\dsp\qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L47883) — Get demodulator phase error (instantaneous) [radians]
- [`audio\dsp\qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L47884) — Get inner forward error-correction scheme, e.g. LIQUID_GOLAY_2412
- [`audio\dsp\qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L47885) — Get outer forward error-correction scheme, e.g. LIQUID_GOLAY_2412
- [`audio\dsp\qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L47886) — Get length of encoded frame in symbols
- [`audio\dsp\qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L47887) — Get modulation scheme, e.g. LIQUID_MODEM_QPSK
- [`audio\dsp\qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L47888) — Get unencoded/decoded payload length (bytes)
- [`audio\dsp\qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L47889) — Print modem status to stdout
- [`audio\dsp\qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L47890) — Reset internal state of modem object


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
