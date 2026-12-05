# Filters — 2

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An IIR filter uses feedback and retains internal state. SOS variants represent it as a cascade of second-order sections; order-statistic filters select a result from a sample window. Prepare an object once for successive processing of a stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34192) — Copy object including all internal objects and state
- [`audio\dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34204) — Create infinite impulse response decimator from external coefficients.
- [`audio\dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34220) — Create decimator object with default Butterworth prototype
- [`audio\dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34233) — Create IIR decimator from prototype
- [`audio\dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34253) — Destroy decimator object and free internal memory
- [`audio\dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34265) — Execute decimator on _M input samples
- [`audio\dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34279) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34294) — Compute and return group delay of object
- [`audio\dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34307) — Print decimator object internals
- [`audio\dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34319)
- [`audio\dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34331) — Copy object including all internal objects and state
- [`audio\dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34343) — Create infinite impulse response decimator from external coefficients.
- [`audio\dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34359) — Create decimator object with default Butterworth prototype
- [`audio\dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34372) — Create IIR decimator from prototype
- [`audio\dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34392) — Destroy decimator object and free internal memory
- [`audio\dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34404) — Execute decimator on _M input samples
- [`audio\dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34418) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34433) — Compute and return group delay of object
- [`audio\dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34446) — Print decimator object internals
- [`audio\dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34458)
- [`audio\dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34470) — Copy object including all internal objects and state
- [`audio\dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34482) — Create infinite impulse response decimator from external coefficients.
- [`audio\dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34498) — Create decimator object with default Butterworth prototype
- [`audio\dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34511) — Create IIR decimator from prototype
- [`audio\dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34531) — Destroy decimator object and free internal memory
- [`audio\dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34543) — Execute decimator on _M input samples
- [`audio\dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34557) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34572) — Compute and return group delay of object
- [`audio\dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34585) — Print decimator object internals
- [`audio\dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34597)


<a id="family-dsp-design"></a>
### Filter coefficients and prototypes

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Pulse-filter coefficients; `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off and `_dt` fractional offset. |
| `_b`, `_a`, `_n` | Numerator/denominator coefficients and filter order. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Digital zeros, poles and gain before/after prototype transformation. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_w`, `_zeta`, `_K` | Frequency, damping ratio and gain for PLL-loop design. |

- [`audio\dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34609) — convert discrete z/p/k form to second-order sections
- [`audio\dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34626) — convert discrete z/p/k form to transfer function
- [`audio\dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34643) — digital z/p/k low-pass to band-pass
- [`audio\dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34660) — digital z/p/k low-pass to high-pass
- [`audio\dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34676) — compute frequency pre-warping factor
- [`audio\dsp\iirdes_isstable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34690) — checks stability of iir filter
- [`audio\dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34704)
- [`audio\dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34720)
- [`audio\dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37151) — Design (approximate) root-Nyquist Kaiser filter
- [`audio\dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37167) — Design FIR doppler filter
- [`audio\dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37183) — Design flipped arc-hyperbolic secant Nyquist/root-Nyquist filters
- [`audio\dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37199) — Design flipped exponential Nyquist/root-Nyquist filters
- [`audio\dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37215) — Design flipped hyperbolic secant Nyquist/root-Nyquist filters
- [`audio\dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37231)
- [`audio\dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37247) — Design GMSK transmit and receive filters
- [`audio\dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37263) — Design root-Nyquist harris-Moerder filter
- [`audio\dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37279) — Design FIR using Kaiser window
- [`audio\dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37295) — Design finite impulse response notch filter
- [`audio\dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37310) — Design (root-)Nyquist filter from prototype
- [`audio\dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37327) — Design Nyquist raised-cosine filter
- [`audio\dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37343)
- [`audio\dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37359)
- [`audio\dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37375)
- [`audio\dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37391) — Design root-Nyquist Kaiser filter
- [`audio\dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37407) — Design root-Nyquist raised-cosine filter
- [`audio\dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37423) — Design FIR filter using generic window/taper method
- [`audio\dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37439) — Design halfband filter using Parks-McClellan algorithm given the filter length and desired stop-band suppression
- [`audio\dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37453) — Design halfband filter using Parks-McClellan algorithm given the filter length and desired transition band
- [`audio\dsp\liquid_iirdes`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37647) — IIR filter design template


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

- [`audio\dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34736) — Copy object including all internal objects and state
- [`audio\dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34748) — Create infinite impulse response filter from external coefficients.
- [`audio\dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34763) — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- [`audio\dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34775) — Create 8th-order differentiator filter
- [`audio\dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34786) — Create 8th-order integrator filter
- [`audio\dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34797) — Create simplified low-pass Butterworth IIR filter
- [`audio\dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34810) — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- [`audio\dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34824) — Create IIR filter from design template
- [`audio\dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34843) — Create IIR filter using 2nd-order sections from external coefficients.
- [`audio\dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34857) — Destroy iirfilt object, freeing all internal memory
- [`audio\dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34869) — Compute filter output given a single input sample
- [`audio\dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34883) — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- [`audio\dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34898) — Compute complex frequency response of filter object
- [`audio\dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34912)
- [`audio\dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34924) — Compute power spectral density response of filter object in dB
- [`audio\dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34937) — Get output scaling for filter
- [`audio\dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34950) — Compute and return group delay of filter object
- [`audio\dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34963) — Print iirfilt object properties to stdout
- [`audio\dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34975) — Reset iirfilt object internals
- [`audio\dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34987) — Set output scaling for filter
- [`audio\dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35000) — Copy object including all internal objects and state
- [`audio\dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35012) — Create infinite impulse response filter from external coefficients.
- [`audio\dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35027) — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- [`audio\dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35039) — Create 8th-order differentiator filter
- [`audio\dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35050) — Create 8th-order integrator filter
- [`audio\dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35061) — Create simplified low-pass Butterworth IIR filter
- [`audio\dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35074) — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- [`audio\dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35088) — Create IIR filter from design template
- [`audio\dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35107) — Create IIR filter using 2nd-order sections from external coefficients.
- [`audio\dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35121) — Destroy iirfilt object, freeing all internal memory
- [`audio\dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35133) — Compute filter output given a single input sample
- [`audio\dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35147) — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- [`audio\dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35162) — Compute complex frequency response of filter object
- [`audio\dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35176)
- [`audio\dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35188) — Compute power spectral density response of filter object in dB
- [`audio\dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35201) — Get output scaling for filter
- [`audio\dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35214) — Compute and return group delay of filter object
- [`audio\dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35227) — Print iirfilt object properties to stdout
- [`audio\dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35239) — Reset iirfilt object internals
- [`audio\dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35251) — Set output scaling for filter
- [`audio\dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35264) — Copy object including all internal objects and state
- [`audio\dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35276) — Create infinite impulse response filter from external coefficients.
- [`audio\dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35291) — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- [`audio\dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35303) — Create 8th-order differentiator filter
- [`audio\dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35314) — Create 8th-order integrator filter
- [`audio\dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35325) — Create simplified low-pass Butterworth IIR filter
- [`audio\dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35338) — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- [`audio\dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35352) — Create IIR filter from design template
- [`audio\dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35371) — Create IIR filter using 2nd-order sections from external coefficients.
- [`audio\dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35385) — Destroy iirfilt object, freeing all internal memory
- [`audio\dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35397) — Compute filter output given a single input sample
- [`audio\dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35411) — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- [`audio\dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35426) — Compute complex frequency response of filter object
- [`audio\dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35440)
- [`audio\dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35452) — Compute power spectral density response of filter object in dB
- [`audio\dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35465) — Get output scaling for filter
- [`audio\dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35478) — Compute and return group delay of filter object
- [`audio\dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35491) — Print iirfilt object properties to stdout
- [`audio\dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35503) — Reset iirfilt object internals
- [`audio\dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35515) — Set output scaling for filter


<a id="family-dsp-iirfiltsos"></a>
### Second-order sections

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_b`, `_a` | Three numerator and three denominator coefficients of the second-order section. |
| `_x`, `_y` | One input sample and destination for one output sample. |
| `_fc` | Normalized frequency for evaluating group delay. |

- [`audio\dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35528) — Copy object including all internal objects and state
- [`audio\dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35540) — create 2nd-order infinite impulse response filter
- [`audio\dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35553) — destroy iirfiltsos object, freeing all internal memory
- [`audio\dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35565)
- [`audio\dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35579) — compute filter output, direct-form I method
- [`audio\dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35593) — compute filter output, direct-form II method
- [`audio\dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35607) — compute and return group delay of filter object
- [`audio\dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35620) — print iirfiltsos object properties to stdout
- [`audio\dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35632) — clear/reset iirfiltsos object internals
- [`audio\dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35644) — explicitly set 2nd-order IIR filter coefficients
- [`audio\dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35658) — Copy object including all internal objects and state
- [`audio\dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35670) — create 2nd-order infinite impulse response filter
- [`audio\dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35683) — destroy iirfiltsos object, freeing all internal memory
- [`audio\dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35695)
- [`audio\dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35709) — compute filter output, direct-form I method
- [`audio\dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35723) — compute filter output, direct-form II method
- [`audio\dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35737) — compute and return group delay of filter object
- [`audio\dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35750) — print iirfiltsos object properties to stdout
- [`audio\dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35762) — clear/reset iirfiltsos object internals
- [`audio\dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35774) — explicitly set 2nd-order IIR filter coefficients
- [`audio\dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35788) — Copy object including all internal objects and state
- [`audio\dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35800) — create 2nd-order infinite impulse response filter
- [`audio\dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35813) — destroy iirfiltsos object, freeing all internal memory
- [`audio\dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35825)
- [`audio\dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35839) — compute filter output, direct-form I method
- [`audio\dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35853) — compute filter output, direct-form II method
- [`audio\dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35867) — compute and return group delay of filter object
- [`audio\dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35880) — print iirfiltsos object properties to stdout
- [`audio\dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35892) — clear/reset iirfiltsos object internals
- [`audio\dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35904) — explicitly set 2nd-order IIR filter coefficients


<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_ftype`, `_as`, `_ap` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio\dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35918) — Execute Hilbert transform (complex to real)
- [`audio\dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35932) — Execute Hilbert transform (complex to real) on a block of samples
- [`audio\dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35947) — Copy object including all internal objects and state
- [`audio\dsp\iirhilbf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35959) — Create a iirhilb object with a particular filter type, order, and desired pass- and stop-band attenuation.
- [`audio\dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35974) — Create a default iirhilb object with a particular filter order.
- [`audio\dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L35986) — Execute Hilbert transform decimator (real to complex)
- [`audio\dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36000) — Execute Hilbert transform decimator (real to complex) on a block of samples
- [`audio\dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36015) — Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.
- [`audio\dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36027) — Run the Hilbert interpolator, converting one complex input sample into two real output samples.
- [`audio\dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36041) — Execute Hilbert transform interpolator (complex to real) on a block of samples
- [`audio\dsp\iirhilbf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36056) — Print iirhilb object internals to stdout
- [`audio\dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36068) — Execute Hilbert transform (real to complex)
- [`audio\dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36082) — Execute Hilbert transform (real to complex) on a block of samples
- [`audio\dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36097) — Reset iirhilb object internal state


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

- [`audio\dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36109) — Copy object including all internal objects and state
- [`audio\dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36121) — Create infinite impulse response interpolator from external coefficients.
- [`audio\dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36137) — Create interpolator object with default Butterworth prototype
- [`audio\dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36150) — Create IIR interpolator from prototype
- [`audio\dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36170) — Destroy interpolator object and free internal memory
- [`audio\dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36182) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36196) — Execute interpolation on block of input samples
- [`audio\dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36211) — Compute and return group delay of object
- [`audio\dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36224) — Print interpolator object internals to stdout
- [`audio\dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36236)
- [`audio\dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36248) — Copy object including all internal objects and state
- [`audio\dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36260) — Create infinite impulse response interpolator from external coefficients.
- [`audio\dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36276) — Create interpolator object with default Butterworth prototype
- [`audio\dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36289) — Create IIR interpolator from prototype
- [`audio\dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36309) — Destroy interpolator object and free internal memory
- [`audio\dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36321) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36335) — Execute interpolation on block of input samples
- [`audio\dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36350) — Compute and return group delay of object
- [`audio\dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36363) — Print interpolator object internals to stdout
- [`audio\dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36375)
- [`audio\dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36387) — Copy object including all internal objects and state
- [`audio\dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36399) — Create infinite impulse response interpolator from external coefficients.
- [`audio\dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36415) — Create interpolator object with default Butterworth prototype
- [`audio\dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36428) — Create IIR interpolator from prototype
- [`audio\dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36448) — Destroy interpolator object and free internal memory
- [`audio\dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36460) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36474) — Execute interpolation on block of input samples
- [`audio\dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36489) — Compute and return group delay of object
- [`audio\dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36502) — Print interpolator object internals to stdout
- [`audio\dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L36514)


<a id="family-dsp-filter-analysis"></a>
### Filter characteristics

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_g`, `_g_len`, `_lag` | Second filter and its length for correlation; `_lag` is a sample offset. |
| `_fc`, `_H`, `_nfft` | Normalized frequency, complex-response destination and FFT size for response evaluation. |
| `_rms`, `_max` | Output RMS and maximum values of the characteristic computed by the selected function. |

- [`audio\dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37090)
- [`audio\dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37104)
- [`audio\dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37120) — Compute relative out-of-band energy
- [`audio\dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37135)
- [`audio\dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37480) — Get static frequency response from filter coefficients at particular frequency with complex coefficients
- [`audio\dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37495) — Get static frequency response from filter coefficients at particular frequency with real-valued coefficients
- [`audio\dsp\liquid_levinson`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37791) — solve the Yule-Walker equations using Levinson-Durbin recursion for _symmetric_ autocorrelation
- [`audio\dsp\liquid_lpc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L38185) — compute the linear prediction coefficients for an input signal _x


<a id="family-dsp-ordfilt"></a>
### Order statistics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_n`, `_k`, `_m` | Window length and selected rank; the constructor specifies a window of `_n` or `2×_m+1`. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |

- [`audio\dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43815) — Copy object including all internal objects and state
- [`audio\dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43827) — Create a order-statistic filter (ordfilt) object by specifying the buffer size and appropriate sample index of order statistic.
- [`audio\dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43840) — Create a median filter by specifying buffer semi-length.
- [`audio\dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43852) — Destroy filter object and free all internal memory
- [`audio\dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43864) — Execute on the filter's internal buffer
- [`audio\dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43877) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43892) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43906) — Print filter object information to stdout
- [`audio\dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43918) — Push sample into filter object's internal buffer
- [`audio\dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43931) — Reset filter object's internal buffer
- [`audio\dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L43943) — Write block of samples into object's internal buffer


<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y0`, `_y1` | Two input samples `_x` and the bank’s low-pass `_y0` and high-pass `_y1` outputs. |

- [`audio\dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L46978) — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.
- [`audio\dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47164) — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.
- [`audio\dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L47350) — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
