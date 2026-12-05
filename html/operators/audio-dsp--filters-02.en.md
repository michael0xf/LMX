# Filters — 2

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An IIR filter uses feedback and retains internal state. SOS variants represent it as a cascade of second-order sections; order-statistic filters select a result from a sample window. Prepare an object once for successive processing of a stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-filters"></a>
## Filters

Design filters and process sample sequences.


<a id="family-dsp-iirdecim"></a>
### IIR decimation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | One output sample requires M input samples. In `execute_block`, `_n` counts outputs: input `_n×M`, output `_n`. |
| `_b`, `_nb`, `_a`, `_na` | IIR numerator and denominator coefficients with separate lengths `_nb` and `_na`. |
| `_M` | Integer sample-rate change factor. |
| `_ftype` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |

- [`audio\dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47025) — Copy object including all internal objects and state
- [`audio\dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47026) — Create infinite impulse response decimator from external coefficients.
- [`audio\dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47027) — Create decimator object with default Butterworth prototype
- [`audio\dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47028) — Create IIR decimator from prototype
- [`audio\dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47029) — Destroy decimator object and free internal memory
- [`audio\dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47030) — Execute decimator on _M input samples
- [`audio\dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47031) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47032) — Compute and return group delay of object
- [`audio\dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47033) — Print decimator object internals
- [`audio\dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47034)
- [`audio\dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47035) — Copy object including all internal objects and state
- [`audio\dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47036) — Create infinite impulse response decimator from external coefficients.
- [`audio\dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47037) — Create decimator object with default Butterworth prototype
- [`audio\dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47038) — Create IIR decimator from prototype
- [`audio\dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47039) — Destroy decimator object and free internal memory
- [`audio\dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47040) — Execute decimator on _M input samples
- [`audio\dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47041) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47042) — Compute and return group delay of object
- [`audio\dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47043) — Print decimator object internals
- [`audio\dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47044)
- [`audio\dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47045) — Copy object including all internal objects and state
- [`audio\dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47046) — Create infinite impulse response decimator from external coefficients.
- [`audio\dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47047) — Create decimator object with default Butterworth prototype
- [`audio\dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47048) — Create IIR decimator from prototype
- [`audio\dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47049) — Destroy decimator object and free internal memory
- [`audio\dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47050) — Execute decimator on _M input samples
- [`audio\dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47051) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47052) — Compute and return group delay of object
- [`audio\dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47053) — Print decimator object internals
- [`audio\dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47054)


<a id="family-dsp-design"></a>
### Filter coefficients and prototypes

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Pulse-filter coefficients; `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off and `_dt` fractional offset. |
| `_b`, `_a`, `_n` | Numerator/denominator coefficients and filter order. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Digital zeros, poles and gain before/after prototype transformation. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_w`, `_zeta`, `_K` | Frequency, damping ratio and gain for PLL-loop design. |

- [`audio\dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L47055) — convert discrete z/p/k form to second-order sections
- [`audio\dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L47056) — convert discrete z/p/k form to transfer function
- [`audio\dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L47057) — digital z/p/k low-pass to band-pass
- [`audio\dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L47058) — digital z/p/k low-pass to high-pass
- [`audio\dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L47059) — compute frequency pre-warping factor
- [`audio\dsp\iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L47060) — checks stability of iir filter
- [`audio\dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L47061)
- [`audio\dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L47062)
- [`audio\dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L47245) — Design (approximate) root-Nyquist Kaiser filter
- [`audio\dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L47246) — Design FIR doppler filter
- [`audio\dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L47247) — Design flipped arc-hyperbolic secant Nyquist/root-Nyquist filters
- [`audio\dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L47248) — Design flipped exponential Nyquist/root-Nyquist filters
- [`audio\dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L47249) — Design flipped hyperbolic secant Nyquist/root-Nyquist filters
- [`audio\dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L47250)
- [`audio\dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L47251) — Design GMSK transmit and receive filters
- [`audio\dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L47252) — Design root-Nyquist harris-Moerder filter
- [`audio\dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L47253) — Design FIR using Kaiser window
- [`audio\dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L47254) — Design finite impulse response notch filter
- [`audio\dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47255) — Design (root-)Nyquist filter from prototype
- [`audio\dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L47256) — Design Nyquist raised-cosine filter
- [`audio\dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L47257)
- [`audio\dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L47258)
- [`audio\dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L47259)
- [`audio\dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L47260) — Design root-Nyquist Kaiser filter
- [`audio\dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L47261) — Design root-Nyquist raised-cosine filter
- [`audio\dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L47262) — Design FIR filter using generic window/taper method
- [`audio\dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L47263) — Design halfband filter using Parks-McClellan algorithm given the filter length and desired stop-band suppression
- [`audio\dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L47264) — Design halfband filter using Parks-McClellan algorithm given the filter length and desired transition band
- [`audio\dsp\liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L47279) — IIR filter design template


<a id="family-dsp-iirfilt"></a>
### IIR filters

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_b`, `_nb`, `_a`, `_na` | Feed-forward/feed-back coefficient arrays and their separate lengths. |
| `_order`, `_ftype`, `_btype`, `_format` | IIR order, prototype/band type and coefficient representation. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |
| `_w`, `_zeta`, `_K`, `_alpha` | PLL parameters or the DC-blocker coefficient, according to the constructor. |

- [`audio\dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47063) — Copy object including all internal objects and state
- [`audio\dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47064) — Create infinite impulse response filter from external coefficients.
- [`audio\dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L47065) — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- [`audio\dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L47066) — Create 8th-order differentiator filter
- [`audio\dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L47067) — Create 8th-order integrator filter
- [`audio\dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L47068) — Create simplified low-pass Butterworth IIR filter
- [`audio\dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L47069) — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- [`audio\dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47070) — Create IIR filter from design template
- [`audio\dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L47071) — Create IIR filter using 2nd-order sections from external coefficients.
- [`audio\dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47072) — Destroy iirfilt object, freeing all internal memory
- [`audio\dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47073) — Compute filter output given a single input sample
- [`audio\dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47074) — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- [`audio\dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L47075) — Compute complex frequency response of filter object
- [`audio\dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L47076)
- [`audio\dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L47077) — Compute power spectral density response of filter object in dB
- [`audio\dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47078) — Get output scaling for filter
- [`audio\dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47079) — Compute and return group delay of filter object
- [`audio\dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47080) — Print iirfilt object properties to stdout
- [`audio\dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47081) — Reset iirfilt object internals
- [`audio\dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L47082) — Set output scaling for filter
- [`audio\dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47083) — Copy object including all internal objects and state
- [`audio\dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47084) — Create infinite impulse response filter from external coefficients.
- [`audio\dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L47085) — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- [`audio\dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L47086) — Create 8th-order differentiator filter
- [`audio\dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L47087) — Create 8th-order integrator filter
- [`audio\dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L47088) — Create simplified low-pass Butterworth IIR filter
- [`audio\dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L47089) — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- [`audio\dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47090) — Create IIR filter from design template
- [`audio\dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L47091) — Create IIR filter using 2nd-order sections from external coefficients.
- [`audio\dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47092) — Destroy iirfilt object, freeing all internal memory
- [`audio\dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47093) — Compute filter output given a single input sample
- [`audio\dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47094) — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- [`audio\dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L47095) — Compute complex frequency response of filter object
- [`audio\dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L47096)
- [`audio\dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L47097) — Compute power spectral density response of filter object in dB
- [`audio\dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47098) — Get output scaling for filter
- [`audio\dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47099) — Compute and return group delay of filter object
- [`audio\dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47100) — Print iirfilt object properties to stdout
- [`audio\dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47101) — Reset iirfilt object internals
- [`audio\dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L47102) — Set output scaling for filter
- [`audio\dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47103) — Copy object including all internal objects and state
- [`audio\dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47104) — Create infinite impulse response filter from external coefficients.
- [`audio\dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L47105) — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- [`audio\dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L47106) — Create 8th-order differentiator filter
- [`audio\dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L47107) — Create 8th-order integrator filter
- [`audio\dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L47108) — Create simplified low-pass Butterworth IIR filter
- [`audio\dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L47109) — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- [`audio\dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47110) — Create IIR filter from design template
- [`audio\dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L47111) — Create IIR filter using 2nd-order sections from external coefficients.
- [`audio\dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47112) — Destroy iirfilt object, freeing all internal memory
- [`audio\dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47113) — Compute filter output given a single input sample
- [`audio\dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47114) — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- [`audio\dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L47115) — Compute complex frequency response of filter object
- [`audio\dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L47116)
- [`audio\dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L47117) — Compute power spectral density response of filter object in dB
- [`audio\dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L47118) — Get output scaling for filter
- [`audio\dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47119) — Compute and return group delay of filter object
- [`audio\dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47120) — Print iirfilt object properties to stdout
- [`audio\dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47121) — Reset iirfilt object internals
- [`audio\dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L47122) — Set output scaling for filter


<a id="family-dsp-iirfiltsos"></a>
### Second-order sections

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_b`, `_a` | Three numerator and three denominator coefficients of the second-order section. |
| `_x`, `_y` | One input sample and destination for one output sample. |
| `_fc` | Normalized frequency for evaluating group delay. |

- [`audio\dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47123) — Copy object including all internal objects and state
- [`audio\dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47124) — create 2nd-order infinite impulse response filter
- [`audio\dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47125) — destroy iirfiltsos object, freeing all internal memory
- [`audio\dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47126)
- [`audio\dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L47127) — compute filter output, direct-form I method
- [`audio\dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L47128) — compute filter output, direct-form II method
- [`audio\dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47129) — compute and return group delay of filter object
- [`audio\dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47130) — print iirfiltsos object properties to stdout
- [`audio\dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47131) — clear/reset iirfiltsos object internals
- [`audio\dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L47132) — explicitly set 2nd-order IIR filter coefficients
- [`audio\dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47133) — Copy object including all internal objects and state
- [`audio\dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47134) — create 2nd-order infinite impulse response filter
- [`audio\dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47135) — destroy iirfiltsos object, freeing all internal memory
- [`audio\dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47136)
- [`audio\dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L47137) — compute filter output, direct-form I method
- [`audio\dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L47138) — compute filter output, direct-form II method
- [`audio\dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47139) — compute and return group delay of filter object
- [`audio\dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47140) — print iirfiltsos object properties to stdout
- [`audio\dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47141) — clear/reset iirfiltsos object internals
- [`audio\dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L47142) — explicitly set 2nd-order IIR filter coefficients
- [`audio\dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47143) — Copy object including all internal objects and state
- [`audio\dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47144) — create 2nd-order infinite impulse response filter
- [`audio\dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47145) — destroy iirfiltsos object, freeing all internal memory
- [`audio\dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47146)
- [`audio\dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L47147) — compute filter output, direct-form I method
- [`audio\dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L47148) — compute filter output, direct-form II method
- [`audio\dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47149) — compute and return group delay of filter object
- [`audio\dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47150) — print iirfiltsos object properties to stdout
- [`audio\dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47151) — clear/reset iirfiltsos object internals
- [`audio\dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L47152) — explicitly set 2nd-order IIR filter coefficients


<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_ftype`, `_as`, `_ap` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio\dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L47153) — Execute Hilbert transform (complex to real)
- [`audio\dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47154) — Execute Hilbert transform (complex to real) on a block of samples
- [`audio\dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47155) — Copy object including all internal objects and state
- [`audio\dsp\iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L47156) — Create a iirhilb object with a particular filter type, order, and desired pass- and stop-band attenuation.
- [`audio\dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47157) — Create a default iirhilb object with a particular filter order.
- [`audio\dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L47158) — Execute Hilbert transform decimator (real to complex)
- [`audio\dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47159) — Execute Hilbert transform decimator (real to complex) on a block of samples
- [`audio\dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47160) — Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.
- [`audio\dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L47161) — Run the Hilbert interpolator, converting one complex input sample into two real output samples.
- [`audio\dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47162) — Execute Hilbert transform interpolator (complex to real) on a block of samples
- [`audio\dsp\iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L47163) — Print iirhilb object internals to stdout
- [`audio\dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L47164) — Execute Hilbert transform (real to complex)
- [`audio\dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47165) — Execute Hilbert transform (real to complex) on a block of samples
- [`audio\dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47166) — Reset iirhilb object internal state


<a id="family-dsp-iirinterp"></a>
### IIR interpolation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | One input sample produces M outputs. In `execute_block`, the input has `_n` elements and the output `_n×M`. |
| `_b`, `_nb`, `_a`, `_na` | IIR numerator and denominator coefficients with separate lengths `_nb` and `_na`. |
| `_M` | Integer sample-rate change factor. |
| `_ftype` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |

- [`audio\dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47167) — Copy object including all internal objects and state
- [`audio\dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L47168) — Create infinite impulse response interpolator from external coefficients.
- [`audio\dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47169) — Create interpolator object with default Butterworth prototype
- [`audio\dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47170) — Create IIR interpolator from prototype
- [`audio\dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47171) — Destroy interpolator object and free internal memory
- [`audio\dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47172) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47173) — Execute interpolation on block of input samples
- [`audio\dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47174) — Compute and return group delay of object
- [`audio\dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L47175) — Print interpolator object internals to stdout
- [`audio\dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47176)
- [`audio\dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47177) — Copy object including all internal objects and state
- [`audio\dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L47178) — Create infinite impulse response interpolator from external coefficients.
- [`audio\dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47179) — Create interpolator object with default Butterworth prototype
- [`audio\dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47180) — Create IIR interpolator from prototype
- [`audio\dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47181) — Destroy interpolator object and free internal memory
- [`audio\dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47182) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47183) — Execute interpolation on block of input samples
- [`audio\dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47184) — Compute and return group delay of object
- [`audio\dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L47185) — Print interpolator object internals to stdout
- [`audio\dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47186)
- [`audio\dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47187) — Copy object including all internal objects and state
- [`audio\dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47188) — Create infinite impulse response interpolator from external coefficients.
- [`audio\dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L47189) — Create interpolator object with default Butterworth prototype
- [`audio\dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L47190) — Create IIR interpolator from prototype
- [`audio\dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47191) — Destroy interpolator object and free internal memory
- [`audio\dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47192) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47193) — Execute interpolation on block of input samples
- [`audio\dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L47194) — Compute and return group delay of object
- [`audio\dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47195) — Print interpolator object internals to stdout
- [`audio\dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47196)


<a id="family-dsp-filter-analysis"></a>
### Filter characteristics

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_g`, `_g_len`, `_lag` | Second filter and its length for correlation; `_lag` is a sample offset. |
| `_fc`, `_H`, `_nfft` | Normalized frequency, complex-response destination and FFT size for response evaluation. |
| `_rms`, `_max` | Output RMS and maximum values of the characteristic computed by the selected function. |

- [`audio\dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L47241)
- [`audio\dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L47242)
- [`audio\dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L47243) — Compute relative out-of-band energy
- [`audio\dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L47244)
- [`audio\dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L47266) — Get static frequency response from filter coefficients at particular frequency with complex coefficients
- [`audio\dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L47267) — Get static frequency response from filter coefficients at particular frequency with real-valued coefficients
- [`audio\dsp\liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L47289) — solve the Yule-Walker equations using Levinson-Durbin recursion for _symmetric_ autocorrelation
- [`audio\dsp\liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L47320) — compute the linear prediction coefficients for an input signal _x


<a id="family-dsp-ordfilt"></a>
### Order statistics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_n`, `_k`, `_m` | Window length and selected rank; the constructor specifies a window of `_n` or `2×_m+1`. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |

- [`audio\dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L47730) — Copy object including all internal objects and state
- [`audio\dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L47731) — Create a order-statistic filter (ordfilt) object by specifying the buffer size and appropriate sample index of order statistic.
- [`audio\dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L47732) — Create a median filter by specifying buffer semi-length.
- [`audio\dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L47733) — Destroy filter object and free all internal memory
- [`audio\dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L47734) — Execute on the filter's internal buffer
- [`audio\dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L47735) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L47736) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L47737) — Print filter object information to stdout
- [`audio\dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L47738) — Push sample into filter object's internal buffer
- [`audio\dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L47739) — Reset filter object's internal buffer
- [`audio\dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L47740) — Write block of samples into object's internal buffer


<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y0`, `_y1` | Two input samples `_x` and the bank’s low-pass `_y0` and high-pass `_y1` outputs. |

- [`audio\dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L47967) — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.
- [`audio\dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L47981) — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.
- [`audio\dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L47995) — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
