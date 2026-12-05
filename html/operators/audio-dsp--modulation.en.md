# Modulation and demodulation

Modulation and demodulation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A modulator turns symbols into signal samples; a demodulator estimates symbols from received samples. Select a scheme and its parameters when creating the object; separate methods return hard decisions or soft information for a decoder.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4636) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\ampmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L5111)
- [`audio\dsp\ampmodem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L7676) — demodulate a single sample
- [`audio\dsp\ampmodem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L9420) — demodulate a block of samples
- [`audio\dsp\ampmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15484)
- [`audio\dsp\ampmodem_get_delay_demod`](../../docs/core_catalog/bindings/audio.lm2#L15489) — get delay from demodulation operation
- [`audio\dsp\ampmodem_get_delay_mod`](../../docs/core_catalog/bindings/audio.lm2#L15494) — get delay from modulation operation
- [`audio\dsp\ampmodem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L6950) — modulate a single sample
- [`audio\dsp\ampmodem_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L8791) — modulate block of samples
- [`audio\dsp\ampmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L15499) — print ampmodem object internals
- [`audio\dsp\ampmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L15504) — reset ampmodem object state


<a id="family-dsp-cpfsk"></a>
### Continuous-phase frequency modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_bps`, `_h`, `_k`, `_m`, `_beta`, `_type`, `_BT` | Bits per symbol, CPFSK index, samples per symbol, filter delay in symbols, pulse roll-off/type; `_BT` is MSK bandwidth–time. |
| `_s`, `_y` | Symbol index and buffer of `_k` samples: the modulator writes the buffer, the demodulator reads it. |

- [`audio\dsp\cpfskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L15799) — Copy object including all internal objects and state
- [`audio\dsp\cpfskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L13790)
- [`audio\dsp\cpfskdem_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L14339) — create demodulator object for Gauss minimum-shift keying
- [`audio\dsp\cpfskdem_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L20592) — create demodulator object for minimum-shift keying
- [`audio\dsp\cpfskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9179) — demodulate array of samples, assuming perfect timing
- [`audio\dsp\cpfskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15804) — Destroy demodulator object, freeing all internal memory
- [`audio\dsp\cpfskdem_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L15809) — Get demodulator's bandwidth parameter
- [`audio\dsp\cpfskdem_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L15814) — Get demodulator's number of bits per symbol
- [`audio\dsp\cpfskdem_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L15819) — Get demodulator's transmit delay [symbols]
- [`audio\dsp\cpfskdem_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L15824) — Get demodulator's modulation index
- [`audio\dsp\cpfskdem_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L15829) — Get demodulator's number of samples per symbol
- [`audio\dsp\cpfskdem_get_type`](../../docs/core_catalog/bindings/audio.lm2#L15834) — Get demodulator's filter type
- [`audio\dsp\cpfskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L15839) — Print demodulator object internals
- [`audio\dsp\cpfskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L15844) — Reset object's internal state
- [`audio\dsp\cpfskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L15849) — Copy object including all internal objects and state
- [`audio\dsp\cpfskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L13795) — create cpfskmod object (frequency modulator)
- [`audio\dsp\cpfskmod_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L14344) — create modulator object for Gauss minimum-shift keying
- [`audio\dsp\cpfskmod_create_msk`](../../docs/core_catalog/bindings/audio.lm2#L20597) — create modulator object for minimum-shift keying
- [`audio\dsp\cpfskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15854) — Destroy modulator object, freeing all allocate memory
- [`audio\dsp\cpfskmod_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L15859) — Get modulator's bandwidth parameter
- [`audio\dsp\cpfskmod_get_bits_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L15864) — Get modulator's number of bits per symbol
- [`audio\dsp\cpfskmod_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L15869) — Get modulator's filter delay [symbols]
- [`audio\dsp\cpfskmod_get_modulation_index`](../../docs/core_catalog/bindings/audio.lm2#L15874) — Get modulator's modulation index
- [`audio\dsp\cpfskmod_get_samples_per_symbol`](../../docs/core_catalog/bindings/audio.lm2#L15879) — Get modulator's number of samples per symbol
- [`audio\dsp\cpfskmod_get_type`](../../docs/core_catalog/bindings/audio.lm2#L15884) — Get modulator's filter type
- [`audio\dsp\cpfskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10636) — Modulate an input symbol into a series of output samples, taking into account the current state of the modulator's internal filter
- [`audio\dsp\cpfskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L15889) — Print modulator status to stdout
- [`audio\dsp\cpfskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L15894) — Reset internal state of modulator object


<a id="family-dsp-freq"></a>
### Frequency modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_kf` | FM frequency-deviation factor. |
| `_m`, `_s`, `_r`, `_n` | Real message and complex signal; direction follows modulate/demodulate, with `_n` samples per block. |

- [`audio\dsp\freqdem_create`](../../docs/core_catalog/bindings/audio.lm2#L4733) — Create freqdem object (frequency demodulator)
- [`audio\dsp\freqdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L7608) — Demodulate complex input sample and resulting real-valued
- [`audio\dsp\freqdem_demodulate_block`](../../docs/core_catalog/bindings/audio.lm2#L9425) — Demodulate block of samples
- [`audio\dsp\freqdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17034)
- [`audio\dsp\freqdem_print`](../../docs/core_catalog/bindings/audio.lm2#L17039) — Print freqdem object internals
- [`audio\dsp\freqdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L17044) — Reset object's internal state
- [`audio\dsp\freqmod_create`](../../docs/core_catalog/bindings/audio.lm2#L4738) — Create freqmod object with a particular modulation factor
- [`audio\dsp\freqmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17049) — Destroy freqmod object, freeing all internal memory
- [`audio\dsp\freqmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L6938) — Modulate single sample, producing single output sample at complex baseband.
- [`audio\dsp\freqmod_modulate_block`](../../docs/core_catalog/bindings/audio.lm2#L8796) — Modulate block of samples
- [`audio\dsp\freqmod_print`](../../docs/core_catalog/bindings/audio.lm2#L17054) — Print freqmod object internals to stdout
- [`audio\dsp\freqmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L17059) — Reset object's internal state


<a id="family-dsp-fsk"></a>
### FSK modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_m`, `_k`, `_bandwidth` | Bits per FSK symbol, samples per symbol and bandwidth relative to sample rate. |
| `_s`, `_buf`, `_buf_len` | Symbol index, sample buffer and length; modulation writes the signal, demodulation reads it. |
| `_header`, `_payload`, `_payload_len` | Header bytes, payload and payload byte length for a frame. |
| `_callback`, `_userdata` | Frame-reception callback and user data. |

- [`audio\dsp\fskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L17064) — Copy object recursively including all internal objects and state
- [`audio\dsp\fskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L14371) — create fskdem object (frequency demodulator)
- [`audio\dsp\fskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9001) — demodulate symbol, assuming perfect symbol timing
- [`audio\dsp\fskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17069)
- [`audio\dsp\fskdem_get_frequency_error`](../../docs/core_catalog/bindings/audio.lm2#L17074) — get demodulator frequency error
- [`audio\dsp\fskdem_get_symbol_energy`](../../docs/core_catalog/bindings/audio.lm2#L10766) — get energy for a particular symbol within a certain range
- [`audio\dsp\fskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L17079) — print fskdem object internals
- [`audio\dsp\fskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L17084) — Reset object's internal state
- [`audio\dsp\fskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8320) — Assemble payload for FSK frame
- [`audio\dsp\fskframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L14842) — Create M-FSK frame generator
- [`audio\dsp\fskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17089) — Destroy FSK frame generator, freeing all internal memory
- [`audio\dsp\fskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L17094) — Get length of assembled frame (number of samples)
- [`audio\dsp\fskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L17099) — Print FSK frame generator internals to stdout
- [`audio\dsp\fskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L17104) — Reset FSK frame generator
- [`audio\dsp\fskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9776) — Write a block of samples to an output buffer
- [`audio\dsp\fskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L5596) — Create M-FSK frame synchronizer
- [`audio\dsp\fskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L17109) — Disable debugging for frame synchronizer object
- [`audio\dsp\fskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L17114) — Enable debugging for frame synchronizer object
- [`audio\dsp\fskframesync_debug_export`](../../docs/core_catalog/bindings/audio.lm2#L7816) — Export debugging info for frame synchronizer object to file
- [`audio\dsp\fskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17119) — Destroy frame synchronizer object, freeing all internal memory
- [`audio\dsp\fskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19878) — Run frame synchronizer on single input sample
- [`audio\dsp\fskframesync_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9781) — Run frame synchronizer on a block of samples
- [`audio\dsp\fskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L17124) — Print frame synchronizer to stdout
- [`audio\dsp\fskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L17129) — Reset FSK frame synchronizer
- [`audio\dsp\fskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L17134) — Copy object recursively including all internal objects and state
- [`audio\dsp\fskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L14376) — Create fskmod object (frequency modulator)
- [`audio\dsp\fskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17139)
- [`audio\dsp\fskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10612) — Modulate a single input sample to an output buffer
- [`audio\dsp\fskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L17144) — Print fskmod object internals to stdout
- [`audio\dsp\fskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L17149) — Reset object's internal state


<a id="family-dsp-gmsk"></a>
### GMSK modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_k`, `_m`, `_BT` | Samples per symbol, filter delay in symbols and Gaussian-filter bandwidth–time. |
| `_sym`, `_y`, `_buf`, `_len`, `_buf_len`, `_x` | Symbol/samples and processed block length; the transmitter writes the signal and the receiver reads it. |
| `_header`, `_payload`, `_payload_len`, `_check`, `_fec0`, `_fec1` | Header, payload bytes, length, integrity check and two FEC stages. |
| `_callback`, `_userdata` | Received-frame callback and user data. |

- [`audio\dsp\gmskdem_copy`](../../docs/core_catalog/bindings/audio.lm2#L17169) — Copy object recursively including all internal objects and state
- [`audio\dsp\gmskdem_create`](../../docs/core_catalog/bindings/audio.lm2#L14349)
- [`audio\dsp\gmskdem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L9557) — demodulate symbol, assuming perfect symbol timing
- [`audio\dsp\gmskdem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17174) — Destroy demodulator, freeing all internal memory
- [`audio\dsp\gmskdem_print`](../../docs/core_catalog/bindings/audio.lm2#L17179) — Print demodulator object to stdout
- [`audio\dsp\gmskdem_reset`](../../docs/core_catalog/bindings/audio.lm2#L17184) — Reset demodulator object's internal state
- [`audio\dsp\gmskdem_set_eq_bw`](../../docs/core_catalog/bindings/audio.lm2#L5720) — Set demodulator equalization bandwidth
- [`audio\dsp\gmskframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L8355)
- [`audio\dsp\gmskframegen_assemble_default`](../../docs/core_catalog/bindings/audio.lm2#L10274) — assemble default frame with a particular size payload
- [`audio\dsp\gmskframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L14847) — create default GMSK frame generator (k=2, m=3, BT=0.5)
- [`audio\dsp\gmskframegen_create_set`](../../docs/core_catalog/bindings/audio.lm2#L14354) — create GMSK frame generator with specific parameters
- [`audio\dsp\gmskframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17189)
- [`audio\dsp\gmskframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L17194)
- [`audio\dsp\gmskframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L17199)
- [`audio\dsp\gmskframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L17204)
- [`audio\dsp\gmskframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L17209)
- [`audio\dsp\gmskframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10186)
- [`audio\dsp\gmskframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L9786) — write samples of assembled frame
- [`audio\dsp\gmskframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L9006)
- [`audio\dsp\gmskframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L5601) — create GMSK frame synchronizer with default parameters (k=2, m=3, BT=0.5)
- [`audio\dsp\gmskframesync_create_set`](../../docs/core_catalog/bindings/audio.lm2#L14521) — create GMSK frame synchronizer
- [`audio\dsp\gmskframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L17214)
- [`audio\dsp\gmskframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L17219)
- [`audio\dsp\gmskframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L7821)
- [`audio\dsp\gmskframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17224)
- [`audio\dsp\gmskframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L9961)
- [`audio\dsp\gmskframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L17229)
- [`audio\dsp\gmskframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L17234)
- [`audio\dsp\gmskframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L17239)
- [`audio\dsp\gmskframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L17244)
- [`audio\dsp\gmskframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L17249)
- [`audio\dsp\gmskframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L10191)
- [`audio\dsp\gmskmod_copy`](../../docs/core_catalog/bindings/audio.lm2#L17254) — Copy object recursively including all internal objects and state
- [`audio\dsp\gmskmod_create`](../../docs/core_catalog/bindings/audio.lm2#L14359)
- [`audio\dsp\gmskmod_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17259) — Destroy modulator, freeing all internal memory
- [`audio\dsp\gmskmod_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10658) — Modulate a single sample to an output buffer
- [`audio\dsp\gmskmod_print`](../../docs/core_catalog/bindings/audio.lm2#L17264) — Print modulator object to stdout
- [`audio\dsp\gmskmod_reset`](../../docs/core_catalog/bindings/audio.lm2#L17269) — Reset modulator object's internal state


<a id="family-dsp-modem"></a>
### Symbol modulation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ms`, `_scheme`, `_table`, `_M` | Modulation scheme or a table of `_M` complex constellation points. |
| `_s`, `_x`, `_y` | Integer symbol index and complex sample: modulate produces the sample, demodulate recovers the index. |
| `_soft_bits`, `_x_hat` | Soft bit decisions and the estimated nearest constellation point. |

- [`audio\dsp\liquid_modem_is_apsk`](../../docs/core_catalog/bindings/audio.lm2#L15158)
- [`audio\dsp\liquid_modem_is_ask`](../../docs/core_catalog/bindings/audio.lm2#L15163)
- [`audio\dsp\liquid_modem_is_dpsk`](../../docs/core_catalog/bindings/audio.lm2#L15168)
- [`audio\dsp\liquid_modem_is_psk`](../../docs/core_catalog/bindings/audio.lm2#L15173) — query basic modulation types
- [`audio\dsp\liquid_modem_is_qam`](../../docs/core_catalog/bindings/audio.lm2#L15178)
- [`audio\dsp\modem_copy`](../../docs/core_catalog/bindings/audio.lm2#L17619) — Copy object including all internal objects and state
- [`audio\dsp\modem_create`](../../docs/core_catalog/bindings/audio.lm2#L19943) — Linear modulator/demodulator (modem) object
- [`audio\dsp\modem_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L12687) — Create linear digital modem object with arbitrary constellation points defined by an external table of symbols.
- [`audio\dsp\modem_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L7632) — Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it.
- [`audio\dsp\modem_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L7469) — Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output.
- [`audio\dsp\modem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17624) — Destroy modem object, freeing all allocated memory
- [`audio\dsp\modem_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L17634) — Get number of bits per symbol (bps) of modem object
- [`audio\dsp\modem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L17639) — Get demodulator error vector magnitude
- [`audio\dsp\modem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L17644) — Get demodulator phase error
- [`audio\dsp\modem_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L9163) — Get demodulator's estimated transmit sample
- [`audio\dsp\modem_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L17649) — Get modulation scheme of modem object
- [`audio\dsp\modem_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10641) — Modulate input symbol (bits) and generate output complex sample
- [`audio\dsp\modem_print`](../../docs/core_catalog/bindings/audio.lm2#L17654) — Print modem status to stdout
- [`audio\dsp\modem_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19754) — Recreate modulation scheme, re-allocating memory as necessary
- [`audio\dsp\modem_reset`](../../docs/core_catalog/bindings/audio.lm2#L17659) — Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless
- [`audio\dsp\modemcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L17664) — Copy object including all internal objects and state
- [`audio\dsp\modemcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19948) — Linear modulator/demodulator (modem) object
- [`audio\dsp\modemcf_create_arbitrary`](../../docs/core_catalog/bindings/audio.lm2#L12692) — Create linear digital modem object with arbitrary constellation points defined by an external table of symbols.
- [`audio\dsp\modemcf_demodulate`](../../docs/core_catalog/bindings/audio.lm2#L7637) — Demodulate input sample and provide maximum-likelihood estimate of symbol that would have generated it.
- [`audio\dsp\modemcf_demodulate_soft`](../../docs/core_catalog/bindings/audio.lm2#L7474) — Demodulate input sample and provide (approximate) log-likelihood ratio (LLR, soft bits) as an output.
- [`audio\dsp\modemcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L17669) — Destroy modem object, freeing all allocated memory
- [`audio\dsp\modemcf_get_bps`](../../docs/core_catalog/bindings/audio.lm2#L17679) — Get number of bits per symbol (bps) of modem object
- [`audio\dsp\modemcf_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L17684) — Get demodulator error vector magnitude
- [`audio\dsp\modemcf_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L17689) — Get demodulator phase error
- [`audio\dsp\modemcf_get_demodulator_sample`](../../docs/core_catalog/bindings/audio.lm2#L9168) — Get demodulator's estimated transmit sample
- [`audio\dsp\modemcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L17694) — Get modulation scheme of modem object
- [`audio\dsp\modemcf_modulate`](../../docs/core_catalog/bindings/audio.lm2#L10646) — Modulate input symbol (bits) and generate output complex sample
- [`audio\dsp\modemcf_print`](../../docs/core_catalog/bindings/audio.lm2#L17699) — Print modem status to stdout
- [`audio\dsp\modemcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19759) — Recreate modulation scheme, re-allocating memory as necessary
- [`audio\dsp\modemcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L17704) — Reset internal state of modem object; note that this is only relevant for modulation types that retain an internal state such as LIQUID_MODEM_DPSK4 as most linear modulation types are stateless


<a id="family-dsp-detector"></a>
### Sequence detection and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `_sequence`, `_sequence_len`, `_seq`, `_seq_len` | Known symbol/sample sequence and its length. |
| `_k`, `_m`, `_beta`, `_bps`, `_h`, `_type`, `_ftype`, `_cpfsk_type` | Reference-shaping parameters: samples per symbol, delay, roll-off, bit width and modulation type. |
| `_callback`, `_context` | Detection callback and user data. |

- [`audio\dsp\qdetector_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L12060) — create detector from sequence of CP-FSK symbols (assuming one bit/symbol)
- [`audio\dsp\qdetector_cccf_create_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L12296) — create detector from sequence of GMSK symbols
- [`audio\dsp\qdsync_cccf_create_cpfsk`](../../docs/core_catalog/bindings/audio.lm2#L11536) — create detector with sequence of CP-FSK symbols


<a id="family-dsp-packet"></a>
### Packets and payload coding

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload`, `_payload_len` | Payload and byte length; encode reads it, decode reconstructs it. |
| `_frame`, `_syms`, `_bits`, `_symbol` | Encoded frame, symbol array or bits for the selected processing stage. |
| `_check`, `_fec0`, `_fec1`, `_ms` | Integrity check, inner/outer FEC and modulation scheme. |

- [`audio\dsp\qpacketmodem_configure`](../../docs/core_catalog/bindings/audio.lm2#L10392) — Configure object with particular parameters
- [`audio\dsp\qpacketmodem_copy`](../../docs/core_catalog/bindings/audio.lm2#L18299) — Copy object including all internal objects and state
- [`audio\dsp\qpacketmodem_create`](../../docs/core_catalog/bindings/audio.lm2#L14937)
- [`audio\dsp\qpacketmodem_decode`](../../docs/core_catalog/bindings/audio.lm2#L9523)
- [`audio\dsp\qpacketmodem_decode_bits`](../../docs/core_catalog/bindings/audio.lm2#L8465) — decode packet from demodulated frame bits (soft-decision decoding)
- [`audio\dsp\qpacketmodem_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L9528)
- [`audio\dsp\qpacketmodem_decode_soft_payload`](../../docs/core_catalog/bindings/audio.lm2#L7883) — Decode entire packet, assuming that entire frame has been received.
- [`audio\dsp\qpacketmodem_decode_soft_sym`](../../docs/core_catalog/bindings/audio.lm2#L19791) — decode symbol from modulated frame samples, returning flag if all symbols received
- [`audio\dsp\qpacketmodem_decode_syms`](../../docs/core_catalog/bindings/audio.lm2#L8581) — decode packet from demodulated frame symbol indices (hard-decision decoding)
- [`audio\dsp\qpacketmodem_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18304) — Destroy object, freeing all allocated memory
- [`audio\dsp\qpacketmodem_encode`](../../docs/core_catalog/bindings/audio.lm2#L8279) — encode and modulate packet into modulated frame samples
- [`audio\dsp\qpacketmodem_encode_syms`](../../docs/core_catalog/bindings/audio.lm2#L8557) — encode packet into un-modulated frame symbol indices
- [`audio\dsp\qpacketmodem_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L18309) — Get data integrity check, e.g. LIQUID_CRC_32
- [`audio\dsp\qpacketmodem_get_demodulator_evm`](../../docs/core_catalog/bindings/audio.lm2#L18314) — Get demodulator error-vector magnitude after frame was received
- [`audio\dsp\qpacketmodem_get_demodulator_phase_error`](../../docs/core_catalog/bindings/audio.lm2#L18319) — Get demodulator phase error (instantaneous) [radians]
- [`audio\dsp\qpacketmodem_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L18324) — Get inner forward error-correction scheme, e.g. LIQUID_GOLAY_2412
- [`audio\dsp\qpacketmodem_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L18329) — Get outer forward error-correction scheme, e.g. LIQUID_GOLAY_2412
- [`audio\dsp\qpacketmodem_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L18334) — Get length of encoded frame in symbols
- [`audio\dsp\qpacketmodem_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L18339) — Get modulation scheme, e.g. LIQUID_MODEM_QPSK
- [`audio\dsp\qpacketmodem_get_payload_len`](../../docs/core_catalog/bindings/audio.lm2#L18344) — Get unencoded/decoded payload length (bytes)
- [`audio\dsp\qpacketmodem_print`](../../docs/core_catalog/bindings/audio.lm2#L18349) — Print modem status to stdout
- [`audio\dsp\qpacketmodem_reset`](../../docs/core_catalog/bindings/audio.lm2#L18354) — Reset internal state of modem object


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
