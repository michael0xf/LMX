# Filters — 1

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An FIR filter stores coefficients and input history. Prototype design prepares the coefficients; processing applies them to the stream. A filter bank contains phases or channels selected by the corresponding operation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-filters"></a>
## Filters

Design filters and process sample sequences.


<a id="family-dsp-design"></a>
### Filter coefficients and prototypes

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_h_len`, `_n` | FIR coefficients and the designed filter’s length/order as specified by the function. |
| `_num_bands`, `_bands` | Frequency-band count and pairs of normalized band boundaries. |
| `_z`, `_p`, `_k`, `_za`, `_pa`, `_ka` | Zeros, poles and gain; arrays hold the input or constructed filter representation. |
| `_b`, `_a` | Transfer-function numerator and denominator coefficients. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_ep`, `_es` | Analog-prototype ripple/attenuation parameters. |

- [`audio\dsp\bessel_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22924)
- [`audio\dsp\bilinear_nd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22939) — compute bilinear z-transform using polynomial expansion in numerator and denominator
- [`audio\dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22957) — convert analog z/p/k form to discrete z/p/k form (bilinear z-transform)
- [`audio\dsp\butter_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23650) — compute analog zeros, poles, gain for specific filter types
- [`audio\dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24236)
- [`audio\dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24252)
- [`audio\dsp\ellip_azpkf`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L26314)
- [`audio\dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27255) — estimate filter stop-band attenuation given
- [`audio\dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27268) — estimate filter transition bandwidth given
- [`audio\dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27281) — estimate required filter length given
- [`audio\dsp\fir_group_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28339) — Compute group delay for an FIR filter
- [`audio\dsp\firdespm_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28872) — Copy object including all internal objects and state
- [`audio\dsp\firdespm_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28884)
- [`audio\dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28902) — create firdespm object with user-defined callback
- [`audio\dsp\firdespm_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28919)
- [`audio\dsp\firdespm_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28931) — execute filter design, storing result in _h
- [`audio\dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28944) — run filter design for basic low-pass filter
- [`audio\dsp\firdespm_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28960) — print firdespm object internals
- [`audio\dsp\firdespm_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28972) — run filter design (full life cycle of object)
- [`audio\dsp\iir_group_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L34176) — Compute group delay for an IIR filter


<a id="family-dsp-firdecim"></a>
### FIR decimation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | One output sample requires M input samples. In `execute_block`, `_n` counts outputs: input `_n×M`, output `_n`. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_M` | Integer sample-rate change factor. |
| `_type`, `_m`, `_beta`, `_dt` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28353) — Copy object including all internal objects and state
- [`audio\dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28365) — Create decimator from external coefficients
- [`audio\dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28379) — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28393) — Create decimator object from filter prototype
- [`audio\dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28409) — Destroy decimator object, freeing all internal memory
- [`audio\dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28421) — Execute decimator on _M input samples
- [`audio\dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28435) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28450) — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- [`audio\dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28464) — Get decimation rate as an integer value
- [`audio\dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28476) — Get output scaling for decimator
- [`audio\dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28489) — Print decimator object properties to stdout
- [`audio\dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28501) — Reset decimator object internal state
- [`audio\dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28513) — Set output scaling for decimator
- [`audio\dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28526) — Copy object including all internal objects and state
- [`audio\dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28538) — Create decimator from external coefficients
- [`audio\dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28552) — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28566) — Create decimator object from filter prototype
- [`audio\dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28582) — Destroy decimator object, freeing all internal memory
- [`audio\dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28594) — Execute decimator on _M input samples
- [`audio\dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28608) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28623) — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- [`audio\dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28637) — Get decimation rate as an integer value
- [`audio\dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28649) — Get output scaling for decimator
- [`audio\dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28662) — Print decimator object properties to stdout
- [`audio\dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28674) — Reset decimator object internal state
- [`audio\dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28686) — Set output scaling for decimator
- [`audio\dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28699) — Copy object including all internal objects and state
- [`audio\dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28711) — Create decimator from external coefficients
- [`audio\dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28725) — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28739) — Create decimator object from filter prototype
- [`audio\dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28755) — Destroy decimator object, freeing all internal memory
- [`audio\dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28767) — Execute decimator on _M input samples
- [`audio\dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28781) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28796) — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- [`audio\dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28810) — Get decimation rate as an integer value
- [`audio\dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28822) — Get output scaling for decimator
- [`audio\dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28835) — Print decimator object properties to stdout
- [`audio\dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28847) — Reset decimator object internal state
- [`audio\dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28859) — Set output scaling for decimator


<a id="family-dsp-firfarrow"></a>
### Farrow filters

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_p` | Farrow fractional-delay polynomial order. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_mu` | Fractional delay in samples. |
| `_H` | Destination for the complex frequency response. |

- [`audio\dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28991)
- [`audio\dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29006) — Destroy firfarrow object, freeing all internal memory
- [`audio\dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29018) — Execute firfarrow internal dot product
- [`audio\dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29031) — Execute firfarrow filter on block of samples.
- [`audio\dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29046) — Compute complex frequency response
- [`audio\dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29060) — Get coefficients of firfarrow object
- [`audio\dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29073) — Get length of firfarrow object (number of filter taps)
- [`audio\dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29085) — Compute group delay [samples]
- [`audio\dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29098) — Print firfarrow object's internal properties
- [`audio\dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29110) — Push sample into firfarrow object
- [`audio\dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29123) — Reset firfarrow object's internal state
- [`audio\dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29135) — Set fractional delay of firfarrow object
- [`audio\dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29148)
- [`audio\dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29163) — Destroy firfarrow object, freeing all internal memory
- [`audio\dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29175) — Execute firfarrow internal dot product
- [`audio\dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29188) — Execute firfarrow filter on block of samples.
- [`audio\dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29203) — Compute complex frequency response
- [`audio\dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29217) — Get coefficients of firfarrow object
- [`audio\dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29230) — Get length of firfarrow object (number of filter taps)
- [`audio\dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29242) — Compute group delay [samples]
- [`audio\dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29255) — Print firfarrow object's internal properties
- [`audio\dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29267) — Push sample into firfarrow object
- [`audio\dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29280) — Reset firfarrow object's internal state
- [`audio\dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29292) — Set fractional delay of firfarrow object


<a id="family-dsp-firfilt"></a>
### FIR filters

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | In `execute_block`, `_n` input and output samples; in constructors, `_n` specifies coefficient count. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_type`, `_k`, `_m`, `_beta`, `_mu` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_f0`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |
| `_H` | Destination for the complex frequency response at the specified frequency. |

- [`audio\dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29305) — Copy object including all internal objects and state
- [`audio\dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29317) — Copy internal coefficients to external buffer
- [`audio\dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29330) — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- [`audio\dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29343) — Create DC blocking filter from prototype
- [`audio\dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29356) — Create object from Parks-McClellan algorithm prototype
- [`audio\dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29370) — Create object using Kaiser-Bessel windowed sinc method
- [`audio\dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29385) — Create notch filter from prototype
- [`audio\dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29399) — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- [`audio\dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29411) — Create object from square-root Nyquist prototype.
- [`audio\dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29427) — Destroy filter object and free all internal memory
- [`audio\dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29439) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29452) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29467) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29481) — Compute complex frequency response of filter object
- [`audio\dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29495) — Get pointer to coefficients array
- [`audio\dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29507) — Get length of filter object (number of internal coefficients)
- [`audio\dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29519) — Get output scaling for filter
- [`audio\dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29532) — Compute and return group delay of filter object
- [`audio\dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29545) — Print filter object information to stdout
- [`audio\dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29557) — Push sample into filter object's internal buffer
- [`audio\dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29570) — Re-create filter object of potentially a different length with different coefficients.
- [`audio\dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29584) — Reset filter object's internal buffer
- [`audio\dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29596) — Set output scaling for filter
- [`audio\dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29609) — Write block of samples into filter object's internal buffer
- [`audio\dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29623) — Copy object including all internal objects and state
- [`audio\dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29635) — Copy internal coefficients to external buffer
- [`audio\dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29648) — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- [`audio\dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29661) — Create DC blocking filter from prototype
- [`audio\dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29674) — Create object from Parks-McClellan algorithm prototype
- [`audio\dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29688) — Create object using Kaiser-Bessel windowed sinc method
- [`audio\dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29703) — Create notch filter from prototype
- [`audio\dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29717) — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- [`audio\dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29729) — Create object from square-root Nyquist prototype.
- [`audio\dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29745) — Destroy filter object and free all internal memory
- [`audio\dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29757) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29770) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29785) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29799) — Compute complex frequency response of filter object
- [`audio\dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29813) — Get pointer to coefficients array
- [`audio\dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29825) — Get length of filter object (number of internal coefficients)
- [`audio\dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29837) — Get output scaling for filter
- [`audio\dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29850) — Compute and return group delay of filter object
- [`audio\dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29863) — Print filter object information to stdout
- [`audio\dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29875) — Push sample into filter object's internal buffer
- [`audio\dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29888) — Re-create filter object of potentially a different length with different coefficients.
- [`audio\dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29902) — Reset filter object's internal buffer
- [`audio\dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29914) — Set output scaling for filter
- [`audio\dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29927) — Write block of samples into filter object's internal buffer
- [`audio\dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29941) — Copy object including all internal objects and state
- [`audio\dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29953) — Copy internal coefficients to external buffer
- [`audio\dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29966) — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- [`audio\dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29979) — Create DC blocking filter from prototype
- [`audio\dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L29992) — Create object from Parks-McClellan algorithm prototype
- [`audio\dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30006) — Create object using Kaiser-Bessel windowed sinc method
- [`audio\dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30021) — Create notch filter from prototype
- [`audio\dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30035) — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- [`audio\dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30047) — Create object from square-root Nyquist prototype.
- [`audio\dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30063) — Destroy filter object and free all internal memory
- [`audio\dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30075) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30088) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30103) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30117) — Compute complex frequency response of filter object
- [`audio\dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30131) — Get pointer to coefficients array
- [`audio\dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30143) — Get length of filter object (number of internal coefficients)
- [`audio\dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30155) — Get output scaling for filter
- [`audio\dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30168) — Compute and return group delay of filter object
- [`audio\dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30181) — Print filter object information to stdout
- [`audio\dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30193) — Push sample into filter object's internal buffer
- [`audio\dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30206) — Re-create filter object of potentially a different length with different coefficients.
- [`audio\dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30220) — Reset filter object's internal buffer
- [`audio\dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30232) — Set output scaling for filter
- [`audio\dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30245) — Write block of samples into filter object's internal buffer


<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_y0`, `_y1` | Two real `c2r` outputs retaining the lower and upper sidebands. |
| `_m`, `_as` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio\dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30259) — Execute Hilbert transform (complex to real)
- [`audio\dsp\firhilbf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30274) — Copy object including all internal objects and state
- [`audio\dsp\firhilbf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30286) — Create a firhilb object with a particular filter semi-length and desired stop-band attenuation.
- [`audio\dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30299) — Execute Hilbert transform decimator (real to complex)
- [`audio\dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30313) — Execute Hilbert transform decimator (real to complex) on a block of samples
- [`audio\dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30328) — Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.
- [`audio\dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30340) — Run the Hilbert interpolator, converting one complex input sample into two real output samples.
- [`audio\dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30354) — Execute Hilbert transform interpolator (complex to real) on a block of samples
- [`audio\dsp\firhilbf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30369) — Print firhilb object internals to stdout
- [`audio\dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30381) — Execute Hilbert transform (real to complex)
- [`audio\dsp\firhilbf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30395) — Reset firhilb object internal state


<a id="family-dsp-firinterp"></a>
### FIR interpolation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | One input sample produces M outputs. In `execute_block`, the input has `_n` elements and the output `_n×M`. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_interp` | Integer sample-rate change factor. |
| `_type`, `_m`, `_beta`, `_dt` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30407) — Copy object including all internal objects and state
- [`audio\dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30419) — Create interpolator from external coefficients.
- [`audio\dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30433) — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30447) — Create linear interpolator object
- [`audio\dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30459) — Create interpolator object from filter prototype
- [`audio\dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30475) — Create window interpolator object
- [`audio\dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30488) — Destroy firinterp object, freeing all internal memory
- [`audio\dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30500) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30514) — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- [`audio\dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30529) — Execute interpolation with zero-valued input (e.g. flush internal state)
- [`audio\dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30542)
- [`audio\dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30554) — Get output scaling for interpolator
- [`audio\dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30567) — Get sub-filter length (length of each poly-phase filter)
- [`audio\dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30579) — Print firinterp object's internal properties to stdout
- [`audio\dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30591)
- [`audio\dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30603) — Set output scaling for interpolator
- [`audio\dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30616) — Copy object including all internal objects and state
- [`audio\dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30628) — Create interpolator from external coefficients.
- [`audio\dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30642) — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30656) — Create linear interpolator object
- [`audio\dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30668) — Create interpolator object from filter prototype
- [`audio\dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30684) — Create window interpolator object
- [`audio\dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30697) — Destroy firinterp object, freeing all internal memory
- [`audio\dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30709) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30723) — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- [`audio\dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30738) — Execute interpolation with zero-valued input (e.g. flush internal state)
- [`audio\dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30751)
- [`audio\dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30763) — Get output scaling for interpolator
- [`audio\dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30776) — Get sub-filter length (length of each poly-phase filter)
- [`audio\dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30788) — Print firinterp object's internal properties to stdout
- [`audio\dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30800)
- [`audio\dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30812) — Set output scaling for interpolator
- [`audio\dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30825) — Copy object including all internal objects and state
- [`audio\dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30837) — Create interpolator from external coefficients.
- [`audio\dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30851) — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30865) — Create linear interpolator object
- [`audio\dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30877) — Create interpolator object from filter prototype
- [`audio\dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30893) — Create window interpolator object
- [`audio\dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30906) — Destroy firinterp object, freeing all internal memory
- [`audio\dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30918) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30932) — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- [`audio\dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30947) — Execute interpolation with zero-valued input (e.g. flush internal state)
- [`audio\dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30960)
- [`audio\dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30972) — Get output scaling for interpolator
- [`audio\dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30985) — Get sub-filter length (length of each poly-phase filter)
- [`audio\dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L30997) — Print firinterp object's internal properties to stdout
- [`audio\dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31009)
- [`audio\dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31021) — Set output scaling for interpolator


<a id="family-dsp-firpfb"></a>
### Polyphase filter bank

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_num_filters`, `_i` | Number of bank phases and selected phase index. |
| `_x`, `_y`, `_n` | Input/output samples; a block processes `_n` samples using the selected phase. |
| `_type`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31034) — Copy object including all internal objects and state
- [`audio\dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31046) — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- [`audio\dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31060)
- [`audio\dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31073) — Create from square-root derivative Nyquist prototype
- [`audio\dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31089)
- [`audio\dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31104) — Create firpfb from square-root Nyquist prototype
- [`audio\dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31120) — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- [`audio\dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31132) — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- [`audio\dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31146) — Execute the filter on a block of input samples, all using index _i.
- [`audio\dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31162) — Get output scaling for filter
- [`audio\dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31175) — Print firpfb object's parameters to stdout
- [`audio\dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31187) — Push sample into filter object's internal buffer
- [`audio\dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31200) — Re-create firpfb object of potentially a different length with different coefficients.
- [`audio\dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31215) — Reset firpfb object's internal buffer
- [`audio\dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31227) — Set output scaling for filter
- [`audio\dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31240) — Write a block of samples into object's internal buffer
- [`audio\dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31254) — Copy object including all internal objects and state
- [`audio\dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31266) — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- [`audio\dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31280)
- [`audio\dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31293) — Create from square-root derivative Nyquist prototype
- [`audio\dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31309)
- [`audio\dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31324) — Create firpfb from square-root Nyquist prototype
- [`audio\dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31340) — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- [`audio\dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31352) — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- [`audio\dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31366) — Execute the filter on a block of input samples, all using index _i.
- [`audio\dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31382) — Get output scaling for filter
- [`audio\dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31395) — Print firpfb object's parameters to stdout
- [`audio\dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31407) — Push sample into filter object's internal buffer
- [`audio\dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31420) — Re-create firpfb object of potentially a different length with different coefficients.
- [`audio\dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31435) — Reset firpfb object's internal buffer
- [`audio\dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31447) — Set output scaling for filter
- [`audio\dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31460) — Write a block of samples into object's internal buffer
- [`audio\dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31474) — Copy object including all internal objects and state
- [`audio\dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31486) — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- [`audio\dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31500)
- [`audio\dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31513) — Create from square-root derivative Nyquist prototype
- [`audio\dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31529)
- [`audio\dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31544) — Create firpfb from square-root Nyquist prototype
- [`audio\dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31560) — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- [`audio\dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31572) — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- [`audio\dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31586) — Execute the filter on a block of input samples, all using index _i.
- [`audio\dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31602) — Get output scaling for filter
- [`audio\dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31615) — Print firpfb object's parameters to stdout
- [`audio\dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31627) — Push sample into filter object's internal buffer
- [`audio\dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31640) — Re-create firpfb object of potentially a different length with different coefficients.
- [`audio\dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31655) — Reset firpfb object's internal buffer
- [`audio\dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31667) — Set output scaling for filter
- [`audio\dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31680) — Write a block of samples into object's internal buffer


<a id="family-dsp-firpfbch"></a>
### Channel analysis and synthesis

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_M`, `_m` | Channel count and filter-prototype semi-length. |
| `_x`, `_y` | Channel-analysis/synthesis buffers. `firpfbch` processes M-sample blocks; `firpfbch2` has M/2 samples on one side and M on the other. |
| `_h`, `_p` | `_p` is the coefficient count per channel; `_h` contains `_M × _p` prototype coefficients. |
| `_type`, `_ftype`, `_beta`, `_As` | Analysis/synthesis mode, prototype type, roll-off and attenuation in dB. |

- [`audio\dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31694) — Copy object recursively including all internal objects and state
- [`audio\dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31706) — Create firpfbch2 object with prototype filter from external coefficients
- [`audio\dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31721) — Create firpfbch2 object using Kaiser window prototype
- [`audio\dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31736) — Destroy firpfbch2 object, freeing internal memory
- [`audio\dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31748)
- [`audio\dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31762) — Get number of channels, M
- [`audio\dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31774) — Get prototype filter semi-length, m
- [`audio\dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31786) — Get type, either LIQUID_ANALYZER or LIQUID_SYNTHESIZER
- [`audio\dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31798) — Print firpfbch2 object internals
- [`audio\dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31810) — Reset firpfbch2 object internals
- [`audio\dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31822) — Execute filterbank as analyzer on block of samples
- [`audio\dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31836) — Create finite impulse response polyphase filter-bank channelizer object from external coefficients
- [`audio\dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31851)
- [`audio\dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31866)
- [`audio\dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31882)
- [`audio\dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31894) — Print firpfbch internal parameters to stdout
- [`audio\dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31906) — Clear/reset firpfbch internal state
- [`audio\dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31918) — Execute filterbank as synthesizer on block of samples
- [`audio\dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31932) — Execute filterbank as analyzer on block of samples
- [`audio\dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31946) — Create finite impulse response polyphase filter-bank channelizer object from external coefficients
- [`audio\dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31961)
- [`audio\dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31976)
- [`audio\dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L31992)
- [`audio\dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32004) — Print firpfbch internal parameters to stdout
- [`audio\dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32016) — Clear/reset firpfbch internal state
- [`audio\dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32028) — Execute filterbank as synthesizer on block of samples


<a id="family-dsp-firpfbchr"></a>
### Rational-rate channel filter bank

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_chans`, `_decim` | Channel count P and decimation factor M: each step processes M input and P output samples. |
| `_x`, `_y` | Input buffer of M samples and output buffer of P samples. |
| `_m`, `_h`, `_as` | Prototype semi-length, coefficients or required attenuation in dB. |

- [`audio\dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32042)
- [`audio\dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32057)
- [`audio\dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32072) — Destroy firpfbchr object, freeing internal memory
- [`audio\dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32084) — Execute filterbank channelizer, writing complex baseband samples for each channel into output array
- [`audio\dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32097)
- [`audio\dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32109)
- [`audio\dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32121)
- [`audio\dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32133) — get semi-length to channelizer filter prototype
- [`audio\dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32145)
- [`audio\dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32157) — Print firpfbchr object internals to stdout
- [`audio\dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32169) — Push buffer of samples into filter bank
- [`audio\dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L32182) — Reset firpfbchr object internal state and buffers


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
