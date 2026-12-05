# Filters — 1

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An FIR filter stores coefficients and input history. Prototype design prepares the coefficients; processing applies them to the stream. A filter bank contains phases or channels selected by the corresponding operation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46162)
- [`audio\dsp\bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L46163) — compute bilinear z-transform using polynomial expansion in numerator and denominator
- [`audio\dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L46164) — convert analog z/p/k form to discrete z/p/k form (bilinear z-transform)
- [`audio\dsp\butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46217) — compute analog zeros, poles, gain for specific filter types
- [`audio\dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46263)
- [`audio\dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46264)
- [`audio\dsp\ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L46424)
- [`audio\dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L46495) — estimate filter stop-band attenuation given
- [`audio\dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L46496) — estimate filter transition bandwidth given
- [`audio\dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L46497) — estimate required filter length given
- [`audio\dsp\fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L46579) — Compute group delay for an FIR filter
- [`audio\dsp\firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L46619) — Copy object including all internal objects and state
- [`audio\dsp\firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L46620)
- [`audio\dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L46621) — create firdespm object with user-defined callback
- [`audio\dsp\firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46622)
- [`audio\dsp\firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L46623) — execute filter design, storing result in _h
- [`audio\dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L46624) — run filter design for basic low-pass filter
- [`audio\dsp\firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L46625) — print firdespm object internals
- [`audio\dsp\firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L46626) — run filter design (full life cycle of object)
- [`audio\dsp\iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L47024) — Compute group delay for an IIR filter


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

- [`audio\dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46580) — Copy object including all internal objects and state
- [`audio\dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46581) — Create decimator from external coefficients
- [`audio\dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46582) — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46583) — Create decimator object from filter prototype
- [`audio\dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46584) — Destroy decimator object, freeing all internal memory
- [`audio\dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46585) — Execute decimator on _M input samples
- [`audio\dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46586) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L46587) — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- [`audio\dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L46588) — Get decimation rate as an integer value
- [`audio\dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46589) — Get output scaling for decimator
- [`audio\dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46590) — Print decimator object properties to stdout
- [`audio\dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46591) — Reset decimator object internal state
- [`audio\dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46592) — Set output scaling for decimator
- [`audio\dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46593) — Copy object including all internal objects and state
- [`audio\dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46594) — Create decimator from external coefficients
- [`audio\dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46595) — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46596) — Create decimator object from filter prototype
- [`audio\dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46597) — Destroy decimator object, freeing all internal memory
- [`audio\dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46598) — Execute decimator on _M input samples
- [`audio\dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46599) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L46600) — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- [`audio\dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L46601) — Get decimation rate as an integer value
- [`audio\dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46602) — Get output scaling for decimator
- [`audio\dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46603) — Print decimator object properties to stdout
- [`audio\dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46604) — Reset decimator object internal state
- [`audio\dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46605) — Set output scaling for decimator
- [`audio\dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46606) — Copy object including all internal objects and state
- [`audio\dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46607) — Create decimator from external coefficients
- [`audio\dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46608) — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46609) — Create decimator object from filter prototype
- [`audio\dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46610) — Destroy decimator object, freeing all internal memory
- [`audio\dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46611) — Execute decimator on _M input samples
- [`audio\dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46612) — Execute decimator on block of _n*_M input samples
- [`audio\dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L46613) — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- [`audio\dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L46614) — Get decimation rate as an integer value
- [`audio\dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46615) — Get output scaling for decimator
- [`audio\dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46616) — Print decimator object properties to stdout
- [`audio\dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46617) — Reset decimator object internal state
- [`audio\dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46618) — Set output scaling for decimator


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

- [`audio\dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46627)
- [`audio\dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46628) — Destroy firfarrow object, freeing all internal memory
- [`audio\dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46629) — Execute firfarrow internal dot product
- [`audio\dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46630) — Execute firfarrow filter on block of samples.
- [`audio\dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46631) — Compute complex frequency response
- [`audio\dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46632) — Get coefficients of firfarrow object
- [`audio\dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46633) — Get length of firfarrow object (number of filter taps)
- [`audio\dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46634) — Compute group delay [samples]
- [`audio\dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46635) — Print firfarrow object's internal properties
- [`audio\dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46636) — Push sample into firfarrow object
- [`audio\dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46637) — Reset firfarrow object's internal state
- [`audio\dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L46638) — Set fractional delay of firfarrow object
- [`audio\dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46639)
- [`audio\dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46640) — Destroy firfarrow object, freeing all internal memory
- [`audio\dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46641) — Execute firfarrow internal dot product
- [`audio\dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46642) — Execute firfarrow filter on block of samples.
- [`audio\dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46643) — Compute complex frequency response
- [`audio\dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46644) — Get coefficients of firfarrow object
- [`audio\dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46645) — Get length of firfarrow object (number of filter taps)
- [`audio\dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46646) — Compute group delay [samples]
- [`audio\dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46647) — Print firfarrow object's internal properties
- [`audio\dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46648) — Push sample into firfarrow object
- [`audio\dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46649) — Reset firfarrow object's internal state
- [`audio\dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L46650) — Set fractional delay of firfarrow object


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

- [`audio\dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46651) — Copy object including all internal objects and state
- [`audio\dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46652) — Copy internal coefficients to external buffer
- [`audio\dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46653) — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- [`audio\dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L46654) — Create DC blocking filter from prototype
- [`audio\dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L46655) — Create object from Parks-McClellan algorithm prototype
- [`audio\dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46656) — Create object using Kaiser-Bessel windowed sinc method
- [`audio\dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L46657) — Create notch filter from prototype
- [`audio\dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L46658) — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- [`audio\dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46659) — Create object from square-root Nyquist prototype.
- [`audio\dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46660) — Destroy filter object and free all internal memory
- [`audio\dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46661) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46662) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L46663) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46664) — Compute complex frequency response of filter object
- [`audio\dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46665) — Get pointer to coefficients array
- [`audio\dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46666) — Get length of filter object (number of internal coefficients)
- [`audio\dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46667) — Get output scaling for filter
- [`audio\dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46668) — Compute and return group delay of filter object
- [`audio\dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46669) — Print filter object information to stdout
- [`audio\dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L46670) — Push sample into filter object's internal buffer
- [`audio\dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46671) — Re-create filter object of potentially a different length with different coefficients.
- [`audio\dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46672) — Reset filter object's internal buffer
- [`audio\dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46673) — Set output scaling for filter
- [`audio\dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L46674) — Write block of samples into filter object's internal buffer
- [`audio\dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46675) — Copy object including all internal objects and state
- [`audio\dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46676) — Copy internal coefficients to external buffer
- [`audio\dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46677) — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- [`audio\dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L46678) — Create DC blocking filter from prototype
- [`audio\dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L46679) — Create object from Parks-McClellan algorithm prototype
- [`audio\dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46680) — Create object using Kaiser-Bessel windowed sinc method
- [`audio\dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L46681) — Create notch filter from prototype
- [`audio\dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L46682) — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- [`audio\dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46683) — Create object from square-root Nyquist prototype.
- [`audio\dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46684) — Destroy filter object and free all internal memory
- [`audio\dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46685) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46686) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L46687) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46688) — Compute complex frequency response of filter object
- [`audio\dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46689) — Get pointer to coefficients array
- [`audio\dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46690) — Get length of filter object (number of internal coefficients)
- [`audio\dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46691) — Get output scaling for filter
- [`audio\dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46692) — Compute and return group delay of filter object
- [`audio\dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46693) — Print filter object information to stdout
- [`audio\dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46694) — Push sample into filter object's internal buffer
- [`audio\dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46695) — Re-create filter object of potentially a different length with different coefficients.
- [`audio\dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46696) — Reset filter object's internal buffer
- [`audio\dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46697) — Set output scaling for filter
- [`audio\dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L46698) — Write block of samples into filter object's internal buffer
- [`audio\dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46699) — Copy object including all internal objects and state
- [`audio\dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46700) — Copy internal coefficients to external buffer
- [`audio\dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46701) — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- [`audio\dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L46702) — Create DC blocking filter from prototype
- [`audio\dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L46703) — Create object from Parks-McClellan algorithm prototype
- [`audio\dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46704) — Create object using Kaiser-Bessel windowed sinc method
- [`audio\dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L46705) — Create notch filter from prototype
- [`audio\dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L46706) — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- [`audio\dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46707) — Create object from square-root Nyquist prototype.
- [`audio\dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46708) — Destroy filter object and free all internal memory
- [`audio\dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46709) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46710) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L46711) — Execute filter on one sample, equivalent to push() and execute()
- [`audio\dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L46712) — Compute complex frequency response of filter object
- [`audio\dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L46713) — Get pointer to coefficients array
- [`audio\dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L46714) — Get length of filter object (number of internal coefficients)
- [`audio\dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46715) — Get output scaling for filter
- [`audio\dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L46716) — Compute and return group delay of filter object
- [`audio\dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46717) — Print filter object information to stdout
- [`audio\dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46718) — Push sample into filter object's internal buffer
- [`audio\dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46719) — Re-create filter object of potentially a different length with different coefficients.
- [`audio\dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46720) — Reset filter object's internal buffer
- [`audio\dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46721) — Set output scaling for filter
- [`audio\dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L46722) — Write block of samples into filter object's internal buffer


<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_y0`, `_y1` | Two real `c2r` outputs retaining the lower and upper sidebands. |
| `_m`, `_as` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio\dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L46723) — Execute Hilbert transform (complex to real)
- [`audio\dsp\firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46724) — Copy object including all internal objects and state
- [`audio\dsp\firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L46725) — Create a firhilb object with a particular filter semi-length and desired stop-band attenuation.
- [`audio\dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L46726) — Execute Hilbert transform decimator (real to complex)
- [`audio\dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46727) — Execute Hilbert transform decimator (real to complex) on a block of samples
- [`audio\dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46728) — Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.
- [`audio\dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L46729) — Run the Hilbert interpolator, converting one complex input sample into two real output samples.
- [`audio\dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46730) — Execute Hilbert transform interpolator (complex to real) on a block of samples
- [`audio\dsp\firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L46731) — Print firhilb object internals to stdout
- [`audio\dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L46732) — Execute Hilbert transform (real to complex)
- [`audio\dsp\firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46733) — Reset firhilb object internal state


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

- [`audio\dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46734) — Copy object including all internal objects and state
- [`audio\dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46735) — Create interpolator from external coefficients.
- [`audio\dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46736) — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L46737) — Create linear interpolator object
- [`audio\dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46738) — Create interpolator object from filter prototype
- [`audio\dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L46739) — Create window interpolator object
- [`audio\dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46740) — Destroy firinterp object, freeing all internal memory
- [`audio\dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46741) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46742) — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- [`audio\dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L46743) — Execute interpolation with zero-valued input (e.g. flush internal state)
- [`audio\dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L46744)
- [`audio\dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46745) — Get output scaling for interpolator
- [`audio\dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L46746) — Get sub-filter length (length of each poly-phase filter)
- [`audio\dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46747) — Print firinterp object's internal properties to stdout
- [`audio\dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46748)
- [`audio\dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46749) — Set output scaling for interpolator
- [`audio\dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46750) — Copy object including all internal objects and state
- [`audio\dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46751) — Create interpolator from external coefficients.
- [`audio\dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46752) — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L46753) — Create linear interpolator object
- [`audio\dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46754) — Create interpolator object from filter prototype
- [`audio\dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L46755) — Create window interpolator object
- [`audio\dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46756) — Destroy firinterp object, freeing all internal memory
- [`audio\dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46757) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46758) — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- [`audio\dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L46759) — Execute interpolation with zero-valued input (e.g. flush internal state)
- [`audio\dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L46760)
- [`audio\dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46761) — Get output scaling for interpolator
- [`audio\dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L46762) — Get sub-filter length (length of each poly-phase filter)
- [`audio\dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46763) — Print firinterp object's internal properties to stdout
- [`audio\dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46764)
- [`audio\dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46765) — Set output scaling for interpolator
- [`audio\dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46766) — Copy object including all internal objects and state
- [`audio\dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46767) — Create interpolator from external coefficients.
- [`audio\dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46768) — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- [`audio\dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L46769) — Create linear interpolator object
- [`audio\dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L46770) — Create interpolator object from filter prototype
- [`audio\dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L46771) — Create window interpolator object
- [`audio\dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46772) — Destroy firinterp object, freeing all internal memory
- [`audio\dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46773) — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- [`audio\dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46774) — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- [`audio\dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L46775) — Execute interpolation with zero-valued input (e.g. flush internal state)
- [`audio\dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L46776)
- [`audio\dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46777) — Get output scaling for interpolator
- [`audio\dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L46778) — Get sub-filter length (length of each poly-phase filter)
- [`audio\dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46779) — Print firinterp object's internal properties to stdout
- [`audio\dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46780)
- [`audio\dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46781) — Set output scaling for interpolator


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

- [`audio\dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46782) — Copy object including all internal objects and state
- [`audio\dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46783) — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- [`audio\dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46784)
- [`audio\dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46785) — Create from square-root derivative Nyquist prototype
- [`audio\dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46786)
- [`audio\dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46787) — Create firpfb from square-root Nyquist prototype
- [`audio\dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46788) — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- [`audio\dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46789) — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- [`audio\dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46790) — Execute the filter on a block of input samples, all using index _i.
- [`audio\dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46791) — Get output scaling for filter
- [`audio\dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46792) — Print firpfb object's parameters to stdout
- [`audio\dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L46793) — Push sample into filter object's internal buffer
- [`audio\dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46794) — Re-create firpfb object of potentially a different length with different coefficients.
- [`audio\dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46795) — Reset firpfb object's internal buffer
- [`audio\dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46796) — Set output scaling for filter
- [`audio\dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L46797) — Write a block of samples into object's internal buffer
- [`audio\dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46798) — Copy object including all internal objects and state
- [`audio\dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46799) — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- [`audio\dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46800)
- [`audio\dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46801) — Create from square-root derivative Nyquist prototype
- [`audio\dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46802)
- [`audio\dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46803) — Create firpfb from square-root Nyquist prototype
- [`audio\dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46804) — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- [`audio\dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46805) — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- [`audio\dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46806) — Execute the filter on a block of input samples, all using index _i.
- [`audio\dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46807) — Get output scaling for filter
- [`audio\dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46808) — Print firpfb object's parameters to stdout
- [`audio\dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46809) — Push sample into filter object's internal buffer
- [`audio\dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46810) — Re-create firpfb object of potentially a different length with different coefficients.
- [`audio\dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46811) — Reset firpfb object's internal buffer
- [`audio\dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46812) — Set output scaling for filter
- [`audio\dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L46813) — Write a block of samples into object's internal buffer
- [`audio\dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46814) — Copy object including all internal objects and state
- [`audio\dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46815) — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- [`audio\dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46816)
- [`audio\dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46817) — Create from square-root derivative Nyquist prototype
- [`audio\dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46818)
- [`audio\dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46819) — Create firpfb from square-root Nyquist prototype
- [`audio\dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46820) — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- [`audio\dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46821) — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- [`audio\dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46822) — Execute the filter on a block of input samples, all using index _i.
- [`audio\dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L46823) — Get output scaling for filter
- [`audio\dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46824) — Print firpfb object's parameters to stdout
- [`audio\dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46825) — Push sample into filter object's internal buffer
- [`audio\dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L46826) — Re-create firpfb object of potentially a different length with different coefficients.
- [`audio\dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46827) — Reset firpfb object's internal buffer
- [`audio\dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L46828) — Set output scaling for filter
- [`audio\dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L46829) — Write a block of samples into object's internal buffer


<a id="family-dsp-firpfbch"></a>
### Channel analysis and synthesis

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_M`, `_m` | Channel count and filter-prototype semi-length. |
| `_x`, `_y` | Channel-analysis/synthesis buffers. `firpfbch` processes M-sample blocks; `firpfbch2` has M/2 samples on one side and M on the other. |
| `_h`, `_p` | `_p` is the coefficient count per channel; `_h` contains `_M × _p` prototype coefficients. |
| `_type`, `_ftype`, `_beta`, `_As` | Analysis/synthesis mode, prototype type, roll-off and attenuation in dB. |

- [`audio\dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46830) — Copy object recursively including all internal objects and state
- [`audio\dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46831) — Create firpfbch2 object with prototype filter from external coefficients
- [`audio\dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46832) — Create firpfbch2 object using Kaiser window prototype
- [`audio\dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46833) — Destroy firpfbch2 object, freeing internal memory
- [`audio\dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46834)
- [`audio\dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L46835) — Get number of channels, M
- [`audio\dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L46836) — Get prototype filter semi-length, m
- [`audio\dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L46837) — Get type, either LIQUID_ANALYZER or LIQUID_SYNTHESIZER
- [`audio\dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46838) — Print firpfbch2 object internals
- [`audio\dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46839) — Reset firpfbch2 object internals
- [`audio\dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L46840) — Execute filterbank as analyzer on block of samples
- [`audio\dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L46841) — Create finite impulse response polyphase filter-bank channelizer object from external coefficients
- [`audio\dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46842)
- [`audio\dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46843)
- [`audio\dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46844)
- [`audio\dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L46845) — Print firpfbch internal parameters to stdout
- [`audio\dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46846) — Clear/reset firpfbch internal state
- [`audio\dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L46847) — Execute filterbank as synthesizer on block of samples
- [`audio\dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L46848) — Execute filterbank as analyzer on block of samples
- [`audio\dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46849) — Create finite impulse response polyphase filter-bank channelizer object from external coefficients
- [`audio\dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46850)
- [`audio\dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L46851)
- [`audio\dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46852)
- [`audio\dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46853) — Print firpfbch internal parameters to stdout
- [`audio\dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46854) — Clear/reset firpfbch internal state
- [`audio\dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L46855) — Execute filterbank as synthesizer on block of samples


<a id="family-dsp-firpfbchr"></a>
### Rational-rate channel filter bank

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_chans`, `_decim` | Channel count P and decimation factor M: each step processes M input and P output samples. |
| `_x`, `_y` | Input buffer of M samples and output buffer of P samples. |
| `_m`, `_h`, `_as` | Prototype semi-length, coefficients or required attenuation in dB. |

- [`audio\dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46856)
- [`audio\dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L46857)
- [`audio\dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46858) — Destroy firpfbchr object, freeing internal memory
- [`audio\dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46859) — Execute filterbank channelizer, writing complex baseband samples for each channel into output array
- [`audio\dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L46860)
- [`audio\dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L46861)
- [`audio\dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L46862)
- [`audio\dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L46863) — get semi-length to channelizer filter prototype
- [`audio\dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L46864)
- [`audio\dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46865) — Print firpfbchr object internals to stdout
- [`audio\dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46866) — Push buffer of samples into filter bank
- [`audio\dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46867) — Reset firpfbchr object internal state and buffers


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
