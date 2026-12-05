# Filters — 1

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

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

- `audio\dsp\bessel_azpkf`
- `audio\dsp\bilinear_nd` — compute bilinear z-transform using polynomial expansion in numerator and denominator
- `audio\dsp\bilinear_zpkf` — convert analog z/p/k form to discrete z/p/k form (bilinear z-transform)
- `audio\dsp\butter_azpkf` — compute analog zeros, poles, gain for specific filter types
- `audio\dsp\cheby1_azpkf`
- `audio\dsp\cheby2_azpkf`
- `audio\dsp\ellip_azpkf`
- `audio\dsp\estimate_req_filter_As` — estimate filter stop-band attenuation given
- `audio\dsp\estimate_req_filter_df` — estimate filter transition bandwidth given
- `audio\dsp\estimate_req_filter_len` — estimate required filter length given
- `audio\dsp\fir_group_delay` — Compute group delay for an FIR filter
- `audio\dsp\firdespm_copy` — Copy object including all internal objects and state
- `audio\dsp\firdespm_create`
- `audio\dsp\firdespm_create_callback` — create firdespm object with user-defined callback
- `audio\dsp\firdespm_destroy`
- `audio\dsp\firdespm_execute` — execute filter design, storing result in _h
- `audio\dsp\firdespm_lowpass` — run filter design for basic low-pass filter
- `audio\dsp\firdespm_print` — print firdespm object internals
- `audio\dsp\firdespm_run` — run filter design (full life cycle of object)
- `audio\dsp\iir_group_delay` — Compute group delay for an IIR filter


<a id="family-dsp-firdecim"></a>
### FIR decimation

- `audio\dsp\firdecim_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\firdecim_cccf_create` — Create decimator from external coefficients
- `audio\dsp\firdecim_cccf_create_kaiser` — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- `audio\dsp\firdecim_cccf_create_prototype` — Create decimator object from filter prototype
- `audio\dsp\firdecim_cccf_destroy` — Destroy decimator object, freeing all internal memory
- `audio\dsp\firdecim_cccf_execute` — Execute decimator on _M input samples
- `audio\dsp\firdecim_cccf_execute_block` — Execute decimator on block of _n*_M input samples
- `audio\dsp\firdecim_cccf_freqresp` — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- `audio\dsp\firdecim_cccf_get_decim_rate` — Get decimation rate as an integer value
- `audio\dsp\firdecim_cccf_get_scale` — Get output scaling for decimator
- `audio\dsp\firdecim_cccf_print` — Print decimator object properties to stdout
- `audio\dsp\firdecim_cccf_reset` — Reset decimator object internal state
- `audio\dsp\firdecim_cccf_set_scale` — Set output scaling for decimator
- `audio\dsp\firdecim_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\firdecim_crcf_create` — Create decimator from external coefficients
- `audio\dsp\firdecim_crcf_create_kaiser` — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- `audio\dsp\firdecim_crcf_create_prototype` — Create decimator object from filter prototype
- `audio\dsp\firdecim_crcf_destroy` — Destroy decimator object, freeing all internal memory
- `audio\dsp\firdecim_crcf_execute` — Execute decimator on _M input samples
- `audio\dsp\firdecim_crcf_execute_block` — Execute decimator on block of _n*_M input samples
- `audio\dsp\firdecim_crcf_freqresp` — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- `audio\dsp\firdecim_crcf_get_decim_rate` — Get decimation rate as an integer value
- `audio\dsp\firdecim_crcf_get_scale` — Get output scaling for decimator
- `audio\dsp\firdecim_crcf_print` — Print decimator object properties to stdout
- `audio\dsp\firdecim_crcf_reset` — Reset decimator object internal state
- `audio\dsp\firdecim_crcf_set_scale` — Set output scaling for decimator
- `audio\dsp\firdecim_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\firdecim_rrrf_create` — Create decimator from external coefficients
- `audio\dsp\firdecim_rrrf_create_kaiser` — Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- `audio\dsp\firdecim_rrrf_create_prototype` — Create decimator object from filter prototype
- `audio\dsp\firdecim_rrrf_destroy` — Destroy decimator object, freeing all internal memory
- `audio\dsp\firdecim_rrrf_execute` — Execute decimator on _M input samples
- `audio\dsp\firdecim_rrrf_execute_block` — Execute decimator on block of _n*_M input samples
- `audio\dsp\firdecim_rrrf_freqresp` — Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)
- `audio\dsp\firdecim_rrrf_get_decim_rate` — Get decimation rate as an integer value
- `audio\dsp\firdecim_rrrf_get_scale` — Get output scaling for decimator
- `audio\dsp\firdecim_rrrf_print` — Print decimator object properties to stdout
- `audio\dsp\firdecim_rrrf_reset` — Reset decimator object internal state
- `audio\dsp\firdecim_rrrf_set_scale` — Set output scaling for decimator


<a id="family-dsp-firfarrow"></a>
### Farrow filters

- `audio\dsp\firfarrow_crcf_create`
- `audio\dsp\firfarrow_crcf_destroy` — Destroy firfarrow object, freeing all internal memory
- `audio\dsp\firfarrow_crcf_execute` — Execute firfarrow internal dot product
- `audio\dsp\firfarrow_crcf_execute_block` — Execute firfarrow filter on block of samples.
- `audio\dsp\firfarrow_crcf_freqresponse` — Compute complex frequency response
- `audio\dsp\firfarrow_crcf_get_coefficients` — Get coefficients of firfarrow object
- `audio\dsp\firfarrow_crcf_get_length` — Get length of firfarrow object (number of filter taps)
- `audio\dsp\firfarrow_crcf_groupdelay` — Compute group delay [samples]
- `audio\dsp\firfarrow_crcf_print` — Print firfarrow object's internal properties
- `audio\dsp\firfarrow_crcf_push` — Push sample into firfarrow object
- `audio\dsp\firfarrow_crcf_reset` — Reset firfarrow object's internal state
- `audio\dsp\firfarrow_crcf_set_delay` — Set fractional delay of firfarrow object
- `audio\dsp\firfarrow_rrrf_create`
- `audio\dsp\firfarrow_rrrf_destroy` — Destroy firfarrow object, freeing all internal memory
- `audio\dsp\firfarrow_rrrf_execute` — Execute firfarrow internal dot product
- `audio\dsp\firfarrow_rrrf_execute_block` — Execute firfarrow filter on block of samples.
- `audio\dsp\firfarrow_rrrf_freqresponse` — Compute complex frequency response
- `audio\dsp\firfarrow_rrrf_get_coefficients` — Get coefficients of firfarrow object
- `audio\dsp\firfarrow_rrrf_get_length` — Get length of firfarrow object (number of filter taps)
- `audio\dsp\firfarrow_rrrf_groupdelay` — Compute group delay [samples]
- `audio\dsp\firfarrow_rrrf_print` — Print firfarrow object's internal properties
- `audio\dsp\firfarrow_rrrf_push` — Push sample into firfarrow object
- `audio\dsp\firfarrow_rrrf_reset` — Reset firfarrow object's internal state
- `audio\dsp\firfarrow_rrrf_set_delay` — Set fractional delay of firfarrow object


<a id="family-dsp-firfilt"></a>
### FIR filters

- `audio\dsp\firfilt_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\firfilt_cccf_copy_coefficients` — Copy internal coefficients to external buffer
- `audio\dsp\firfilt_cccf_create` — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- `audio\dsp\firfilt_cccf_create_dc_blocker` — Create DC blocking filter from prototype
- `audio\dsp\firfilt_cccf_create_firdespm` — Create object from Parks-McClellan algorithm prototype
- `audio\dsp\firfilt_cccf_create_kaiser` — Create object using Kaiser-Bessel windowed sinc method
- `audio\dsp\firfilt_cccf_create_notch` — Create notch filter from prototype
- `audio\dsp\firfilt_cccf_create_rect` — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- `audio\dsp\firfilt_cccf_create_rnyquist` — Create object from square-root Nyquist prototype.
- `audio\dsp\firfilt_cccf_destroy` — Destroy filter object and free all internal memory
- `audio\dsp\firfilt_cccf_execute` — Execute vector dot product on the filter's internal buffer and coefficients
- `audio\dsp\firfilt_cccf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\firfilt_cccf_execute_one` — Execute filter on one sample, equivalent to push() and execute()
- `audio\dsp\firfilt_cccf_freqresponse` — Compute complex frequency response of filter object
- `audio\dsp\firfilt_cccf_get_coefficients` — Get pointer to coefficients array
- `audio\dsp\firfilt_cccf_get_length` — Get length of filter object (number of internal coefficients)
- `audio\dsp\firfilt_cccf_get_scale` — Get output scaling for filter
- `audio\dsp\firfilt_cccf_groupdelay` — Compute and return group delay of filter object
- `audio\dsp\firfilt_cccf_print` — Print filter object information to stdout
- `audio\dsp\firfilt_cccf_push` — Push sample into filter object's internal buffer
- `audio\dsp\firfilt_cccf_recreate` — Re-create filter object of potentially a different length with different coefficients.
- `audio\dsp\firfilt_cccf_reset` — Reset filter object's internal buffer
- `audio\dsp\firfilt_cccf_set_scale` — Set output scaling for filter
- `audio\dsp\firfilt_cccf_write` — Write block of samples into filter object's internal buffer
- `audio\dsp\firfilt_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\firfilt_crcf_copy_coefficients` — Copy internal coefficients to external buffer
- `audio\dsp\firfilt_crcf_create` — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- `audio\dsp\firfilt_crcf_create_dc_blocker` — Create DC blocking filter from prototype
- `audio\dsp\firfilt_crcf_create_firdespm` — Create object from Parks-McClellan algorithm prototype
- `audio\dsp\firfilt_crcf_create_kaiser` — Create object using Kaiser-Bessel windowed sinc method
- `audio\dsp\firfilt_crcf_create_notch` — Create notch filter from prototype
- `audio\dsp\firfilt_crcf_create_rect` — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- `audio\dsp\firfilt_crcf_create_rnyquist` — Create object from square-root Nyquist prototype.
- `audio\dsp\firfilt_crcf_destroy` — Destroy filter object and free all internal memory
- `audio\dsp\firfilt_crcf_execute` — Execute vector dot product on the filter's internal buffer and coefficients
- `audio\dsp\firfilt_crcf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\firfilt_crcf_execute_one` — Execute filter on one sample, equivalent to push() and execute()
- `audio\dsp\firfilt_crcf_freqresponse` — Compute complex frequency response of filter object
- `audio\dsp\firfilt_crcf_get_coefficients` — Get pointer to coefficients array
- `audio\dsp\firfilt_crcf_get_length` — Get length of filter object (number of internal coefficients)
- `audio\dsp\firfilt_crcf_get_scale` — Get output scaling for filter
- `audio\dsp\firfilt_crcf_groupdelay` — Compute and return group delay of filter object
- `audio\dsp\firfilt_crcf_print` — Print filter object information to stdout
- `audio\dsp\firfilt_crcf_push` — Push sample into filter object's internal buffer
- `audio\dsp\firfilt_crcf_recreate` — Re-create filter object of potentially a different length with different coefficients.
- `audio\dsp\firfilt_crcf_reset` — Reset filter object's internal buffer
- `audio\dsp\firfilt_crcf_set_scale` — Set output scaling for filter
- `audio\dsp\firfilt_crcf_write` — Write block of samples into filter object's internal buffer
- `audio\dsp\firfilt_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\firfilt_rrrf_copy_coefficients` — Copy internal coefficients to external buffer
- `audio\dsp\firfilt_rrrf_create` — Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array
- `audio\dsp\firfilt_rrrf_create_dc_blocker` — Create DC blocking filter from prototype
- `audio\dsp\firfilt_rrrf_create_firdespm` — Create object from Parks-McClellan algorithm prototype
- `audio\dsp\firfilt_rrrf_create_kaiser` — Create object using Kaiser-Bessel windowed sinc method
- `audio\dsp\firfilt_rrrf_create_notch` — Create notch filter from prototype
- `audio\dsp\firfilt_rrrf_create_rect` — Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)
- `audio\dsp\firfilt_rrrf_create_rnyquist` — Create object from square-root Nyquist prototype.
- `audio\dsp\firfilt_rrrf_destroy` — Destroy filter object and free all internal memory
- `audio\dsp\firfilt_rrrf_execute` — Execute vector dot product on the filter's internal buffer and coefficients
- `audio\dsp\firfilt_rrrf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\firfilt_rrrf_execute_one` — Execute filter on one sample, equivalent to push() and execute()
- `audio\dsp\firfilt_rrrf_freqresponse` — Compute complex frequency response of filter object
- `audio\dsp\firfilt_rrrf_get_coefficients` — Get pointer to coefficients array
- `audio\dsp\firfilt_rrrf_get_length` — Get length of filter object (number of internal coefficients)
- `audio\dsp\firfilt_rrrf_get_scale` — Get output scaling for filter
- `audio\dsp\firfilt_rrrf_groupdelay` — Compute and return group delay of filter object
- `audio\dsp\firfilt_rrrf_print` — Print filter object information to stdout
- `audio\dsp\firfilt_rrrf_push` — Push sample into filter object's internal buffer
- `audio\dsp\firfilt_rrrf_recreate` — Re-create filter object of potentially a different length with different coefficients.
- `audio\dsp\firfilt_rrrf_reset` — Reset filter object's internal buffer
- `audio\dsp\firfilt_rrrf_set_scale` — Set output scaling for filter
- `audio\dsp\firfilt_rrrf_write` — Write block of samples into filter object's internal buffer


<a id="family-dsp-hilbert"></a>
### Hilbert transforms

- `audio\dsp\firhilbf_c2r_execute` — Execute Hilbert transform (complex to real)
- `audio\dsp\firhilbf_copy` — Copy object including all internal objects and state
- `audio\dsp\firhilbf_create` — Create a firhilb object with a particular filter semi-length and desired stop-band attenuation.
- `audio\dsp\firhilbf_decim_execute` — Execute Hilbert transform decimator (real to complex)
- `audio\dsp\firhilbf_decim_execute_block` — Execute Hilbert transform decimator (real to complex) on a block of samples
- `audio\dsp\firhilbf_destroy` — Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.
- `audio\dsp\firhilbf_interp_execute` — Run the Hilbert interpolator, converting one complex input sample into two real output samples.
- `audio\dsp\firhilbf_interp_execute_block` — Execute Hilbert transform interpolator (complex to real) on a block of samples
- `audio\dsp\firhilbf_print` — Print firhilb object internals to stdout
- `audio\dsp\firhilbf_r2c_execute` — Execute Hilbert transform (real to complex)
- `audio\dsp\firhilbf_reset` — Reset firhilb object internal state


<a id="family-dsp-firinterp"></a>
### FIR interpolation

- `audio\dsp\firinterp_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\firinterp_cccf_create` — Create interpolator from external coefficients.
- `audio\dsp\firinterp_cccf_create_kaiser` — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- `audio\dsp\firinterp_cccf_create_linear` — Create linear interpolator object
- `audio\dsp\firinterp_cccf_create_prototype` — Create interpolator object from filter prototype
- `audio\dsp\firinterp_cccf_create_window` — Create window interpolator object
- `audio\dsp\firinterp_cccf_destroy` — Destroy firinterp object, freeing all internal memory
- `audio\dsp\firinterp_cccf_execute` — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- `audio\dsp\firinterp_cccf_execute_block` — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- `audio\dsp\firinterp_cccf_flush` — Execute interpolation with zero-valued input (e.g. flush internal state)
- `audio\dsp\firinterp_cccf_get_interp_rate`
- `audio\dsp\firinterp_cccf_get_scale` — Get output scaling for interpolator
- `audio\dsp\firinterp_cccf_get_sub_len` — Get sub-filter length (length of each poly-phase filter)
- `audio\dsp\firinterp_cccf_print` — Print firinterp object's internal properties to stdout
- `audio\dsp\firinterp_cccf_reset`
- `audio\dsp\firinterp_cccf_set_scale` — Set output scaling for interpolator
- `audio\dsp\firinterp_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\firinterp_crcf_create` — Create interpolator from external coefficients.
- `audio\dsp\firinterp_crcf_create_kaiser` — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- `audio\dsp\firinterp_crcf_create_linear` — Create linear interpolator object
- `audio\dsp\firinterp_crcf_create_prototype` — Create interpolator object from filter prototype
- `audio\dsp\firinterp_crcf_create_window` — Create window interpolator object
- `audio\dsp\firinterp_crcf_destroy` — Destroy firinterp object, freeing all internal memory
- `audio\dsp\firinterp_crcf_execute` — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- `audio\dsp\firinterp_crcf_execute_block` — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- `audio\dsp\firinterp_crcf_flush` — Execute interpolation with zero-valued input (e.g. flush internal state)
- `audio\dsp\firinterp_crcf_get_interp_rate`
- `audio\dsp\firinterp_crcf_get_scale` — Get output scaling for interpolator
- `audio\dsp\firinterp_crcf_get_sub_len` — Get sub-filter length (length of each poly-phase filter)
- `audio\dsp\firinterp_crcf_print` — Print firinterp object's internal properties to stdout
- `audio\dsp\firinterp_crcf_reset`
- `audio\dsp\firinterp_crcf_set_scale` — Set output scaling for interpolator
- `audio\dsp\firinterp_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\firinterp_rrrf_create` — Create interpolator from external coefficients.
- `audio\dsp\firinterp_rrrf_create_kaiser` — Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)
- `audio\dsp\firinterp_rrrf_create_linear` — Create linear interpolator object
- `audio\dsp\firinterp_rrrf_create_prototype` — Create interpolator object from filter prototype
- `audio\dsp\firinterp_rrrf_create_window` — Create window interpolator object
- `audio\dsp\firinterp_rrrf_destroy` — Destroy firinterp object, freeing all internal memory
- `audio\dsp\firinterp_rrrf_execute` — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- `audio\dsp\firinterp_rrrf_execute_block` — Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).
- `audio\dsp\firinterp_rrrf_flush` — Execute interpolation with zero-valued input (e.g. flush internal state)
- `audio\dsp\firinterp_rrrf_get_interp_rate`
- `audio\dsp\firinterp_rrrf_get_scale` — Get output scaling for interpolator
- `audio\dsp\firinterp_rrrf_get_sub_len` — Get sub-filter length (length of each poly-phase filter)
- `audio\dsp\firinterp_rrrf_print` — Print firinterp object's internal properties to stdout
- `audio\dsp\firinterp_rrrf_reset`
- `audio\dsp\firinterp_rrrf_set_scale` — Set output scaling for interpolator


<a id="family-dsp-firpfb"></a>
### Polyphase filter bank

- `audio\dsp\firpfb_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\firpfb_cccf_create` — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- `audio\dsp\firpfb_cccf_create_default`
- `audio\dsp\firpfb_cccf_create_drnyquist` — Create from square-root derivative Nyquist prototype
- `audio\dsp\firpfb_cccf_create_kaiser`
- `audio\dsp\firpfb_cccf_create_rnyquist` — Create firpfb from square-root Nyquist prototype
- `audio\dsp\firpfb_cccf_destroy` — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- `audio\dsp\firpfb_cccf_execute` — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- `audio\dsp\firpfb_cccf_execute_block` — Execute the filter on a block of input samples, all using index _i.
- `audio\dsp\firpfb_cccf_get_scale` — Get output scaling for filter
- `audio\dsp\firpfb_cccf_print` — Print firpfb object's parameters to stdout
- `audio\dsp\firpfb_cccf_push` — Push sample into filter object's internal buffer
- `audio\dsp\firpfb_cccf_recreate` — Re-create firpfb object of potentially a different length with different coefficients.
- `audio\dsp\firpfb_cccf_reset` — Reset firpfb object's internal buffer
- `audio\dsp\firpfb_cccf_set_scale` — Set output scaling for filter
- `audio\dsp\firpfb_cccf_write` — Write a block of samples into object's internal buffer
- `audio\dsp\firpfb_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\firpfb_crcf_create` — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- `audio\dsp\firpfb_crcf_create_default`
- `audio\dsp\firpfb_crcf_create_drnyquist` — Create from square-root derivative Nyquist prototype
- `audio\dsp\firpfb_crcf_create_kaiser`
- `audio\dsp\firpfb_crcf_create_rnyquist` — Create firpfb from square-root Nyquist prototype
- `audio\dsp\firpfb_crcf_destroy` — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- `audio\dsp\firpfb_crcf_execute` — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- `audio\dsp\firpfb_crcf_execute_block` — Execute the filter on a block of input samples, all using index _i.
- `audio\dsp\firpfb_crcf_get_scale` — Get output scaling for filter
- `audio\dsp\firpfb_crcf_print` — Print firpfb object's parameters to stdout
- `audio\dsp\firpfb_crcf_push` — Push sample into filter object's internal buffer
- `audio\dsp\firpfb_crcf_recreate` — Re-create firpfb object of potentially a different length with different coefficients.
- `audio\dsp\firpfb_crcf_reset` — Reset firpfb object's internal buffer
- `audio\dsp\firpfb_crcf_set_scale` — Set output scaling for filter
- `audio\dsp\firpfb_crcf_write` — Write a block of samples into object's internal buffer
- `audio\dsp\firpfb_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\firpfb_rrrf_create` — Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients
- `audio\dsp\firpfb_rrrf_create_default`
- `audio\dsp\firpfb_rrrf_create_drnyquist` — Create from square-root derivative Nyquist prototype
- `audio\dsp\firpfb_rrrf_create_kaiser`
- `audio\dsp\firpfb_rrrf_create_rnyquist` — Create firpfb from square-root Nyquist prototype
- `audio\dsp\firpfb_rrrf_destroy` — Destroy firpfb object, freeing all internal memory and destroying all internal objects
- `audio\dsp\firpfb_rrrf_execute` — Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i
- `audio\dsp\firpfb_rrrf_execute_block` — Execute the filter on a block of input samples, all using index _i.
- `audio\dsp\firpfb_rrrf_get_scale` — Get output scaling for filter
- `audio\dsp\firpfb_rrrf_print` — Print firpfb object's parameters to stdout
- `audio\dsp\firpfb_rrrf_push` — Push sample into filter object's internal buffer
- `audio\dsp\firpfb_rrrf_recreate` — Re-create firpfb object of potentially a different length with different coefficients.
- `audio\dsp\firpfb_rrrf_reset` — Reset firpfb object's internal buffer
- `audio\dsp\firpfb_rrrf_set_scale` — Set output scaling for filter
- `audio\dsp\firpfb_rrrf_write` — Write a block of samples into object's internal buffer


<a id="family-dsp-firpfbch"></a>
### Channel analysis and synthesis

- `audio\dsp\firpfbch2_crcf_copy` — Copy object recursively including all internal objects and state
- `audio\dsp\firpfbch2_crcf_create` — Create firpfbch2 object with prototype filter from external coefficients
- `audio\dsp\firpfbch2_crcf_create_kaiser` — Create firpfbch2 object using Kaiser window prototype
- `audio\dsp\firpfbch2_crcf_destroy` — Destroy firpfbch2 object, freeing internal memory
- `audio\dsp\firpfbch2_crcf_execute`
- `audio\dsp\firpfbch2_crcf_get_M` — Get number of channels, M
- `audio\dsp\firpfbch2_crcf_get_m` — Get prototype filter semi-length, m
- `audio\dsp\firpfbch2_crcf_get_type` — Get type, either LIQUID_ANALYZER or LIQUID_SYNTHESIZER
- `audio\dsp\firpfbch2_crcf_print` — Print firpfbch2 object internals
- `audio\dsp\firpfbch2_crcf_reset` — Reset firpfbch2 object internals
- `audio\dsp\firpfbch_cccf_analyzer_execute` — Execute filterbank as analyzer on block of samples
- `audio\dsp\firpfbch_cccf_create` — Create finite impulse response polyphase filter-bank channelizer object from external coefficients
- `audio\dsp\firpfbch_cccf_create_kaiser`
- `audio\dsp\firpfbch_cccf_create_rnyquist`
- `audio\dsp\firpfbch_cccf_destroy`
- `audio\dsp\firpfbch_cccf_print` — Print firpfbch internal parameters to stdout
- `audio\dsp\firpfbch_cccf_reset` — Clear/reset firpfbch internal state
- `audio\dsp\firpfbch_cccf_synthesizer_execute` — Execute filterbank as synthesizer on block of samples
- `audio\dsp\firpfbch_crcf_analyzer_execute` — Execute filterbank as analyzer on block of samples
- `audio\dsp\firpfbch_crcf_create` — Create finite impulse response polyphase filter-bank channelizer object from external coefficients
- `audio\dsp\firpfbch_crcf_create_kaiser`
- `audio\dsp\firpfbch_crcf_create_rnyquist`
- `audio\dsp\firpfbch_crcf_destroy`
- `audio\dsp\firpfbch_crcf_print` — Print firpfbch internal parameters to stdout
- `audio\dsp\firpfbch_crcf_reset` — Clear/reset firpfbch internal state
- `audio\dsp\firpfbch_crcf_synthesizer_execute` — Execute filterbank as synthesizer on block of samples


<a id="family-dsp-firpfbchr"></a>
### Rational-rate channel filter bank

- `audio\dsp\firpfbchr_crcf_create`
- `audio\dsp\firpfbchr_crcf_create_kaiser`
- `audio\dsp\firpfbchr_crcf_destroy` — Destroy firpfbchr object, freeing internal memory
- `audio\dsp\firpfbchr_crcf_execute` — Execute filterbank channelizer, writing complex baseband samples for each channel into output array
- `audio\dsp\firpfbchr_crcf_get_M`
- `audio\dsp\firpfbchr_crcf_get_P`
- `audio\dsp\firpfbchr_crcf_get_decim_rate`
- `audio\dsp\firpfbchr_crcf_get_m` — get semi-length to channelizer filter prototype
- `audio\dsp\firpfbchr_crcf_get_num_channels`
- `audio\dsp\firpfbchr_crcf_print` — Print firpfbchr object internals to stdout
- `audio\dsp\firpfbchr_crcf_push` — Push buffer of samples into filter bank
- `audio\dsp\firpfbchr_crcf_reset` — Reset firpfbchr object internal state and buffers


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
