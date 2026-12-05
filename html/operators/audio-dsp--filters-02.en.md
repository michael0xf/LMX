# Filters — 2

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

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

- `audio\dsp\iirdecim_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirdecim_cccf_create` — Create infinite impulse response decimator from external coefficients.
- `audio\dsp\iirdecim_cccf_create_default` — Create decimator object with default Butterworth prototype
- `audio\dsp\iirdecim_cccf_create_prototype` — Create IIR decimator from prototype
- `audio\dsp\iirdecim_cccf_destroy` — Destroy decimator object and free internal memory
- `audio\dsp\iirdecim_cccf_execute` — Execute decimator on _M input samples
- `audio\dsp\iirdecim_cccf_execute_block` — Execute decimator on block of _n*_M input samples
- `audio\dsp\iirdecim_cccf_groupdelay` — Compute and return group delay of object
- `audio\dsp\iirdecim_cccf_print` — Print decimator object internals
- `audio\dsp\iirdecim_cccf_reset`
- `audio\dsp\iirdecim_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirdecim_crcf_create` — Create infinite impulse response decimator from external coefficients.
- `audio\dsp\iirdecim_crcf_create_default` — Create decimator object with default Butterworth prototype
- `audio\dsp\iirdecim_crcf_create_prototype` — Create IIR decimator from prototype
- `audio\dsp\iirdecim_crcf_destroy` — Destroy decimator object and free internal memory
- `audio\dsp\iirdecim_crcf_execute` — Execute decimator on _M input samples
- `audio\dsp\iirdecim_crcf_execute_block` — Execute decimator on block of _n*_M input samples
- `audio\dsp\iirdecim_crcf_groupdelay` — Compute and return group delay of object
- `audio\dsp\iirdecim_crcf_print` — Print decimator object internals
- `audio\dsp\iirdecim_crcf_reset`
- `audio\dsp\iirdecim_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirdecim_rrrf_create` — Create infinite impulse response decimator from external coefficients.
- `audio\dsp\iirdecim_rrrf_create_default` — Create decimator object with default Butterworth prototype
- `audio\dsp\iirdecim_rrrf_create_prototype` — Create IIR decimator from prototype
- `audio\dsp\iirdecim_rrrf_destroy` — Destroy decimator object and free internal memory
- `audio\dsp\iirdecim_rrrf_execute` — Execute decimator on _M input samples
- `audio\dsp\iirdecim_rrrf_execute_block` — Execute decimator on block of _n*_M input samples
- `audio\dsp\iirdecim_rrrf_groupdelay` — Compute and return group delay of object
- `audio\dsp\iirdecim_rrrf_print` — Print decimator object internals
- `audio\dsp\iirdecim_rrrf_reset`


<a id="family-dsp-design"></a>
### Filter coefficients and prototypes

- `audio\dsp\iirdes_dzpk2sosf` — convert discrete z/p/k form to second-order sections
- `audio\dsp\iirdes_dzpk2tff` — convert discrete z/p/k form to transfer function
- `audio\dsp\iirdes_dzpk_lp2bp` — digital z/p/k low-pass to band-pass
- `audio\dsp\iirdes_dzpk_lp2hp` — digital z/p/k low-pass to high-pass
- `audio\dsp\iirdes_freqprewarp` — compute frequency pre-warping factor
- `audio\dsp\iirdes_isstable` — checks stability of iir filter
- `audio\dsp\iirdes_pll_active_PI`
- `audio\dsp\iirdes_pll_active_lag`
- `audio\dsp\liquid_firdes_arkaiser` — Design (approximate) root-Nyquist Kaiser filter
- `audio\dsp\liquid_firdes_doppler` — Design FIR doppler filter
- `audio\dsp\liquid_firdes_farcsech` — Design flipped arc-hyperbolic secant Nyquist/root-Nyquist filters
- `audio\dsp\liquid_firdes_fexp` — Design flipped exponential Nyquist/root-Nyquist filters
- `audio\dsp\liquid_firdes_fsech` — Design flipped hyperbolic secant Nyquist/root-Nyquist filters
- `audio\dsp\liquid_firdes_gmskrx`
- `audio\dsp\liquid_firdes_gmsktx` — Design GMSK transmit and receive filters
- `audio\dsp\liquid_firdes_hM3` — Design root-Nyquist harris-Moerder filter
- `audio\dsp\liquid_firdes_kaiser` — Design FIR using Kaiser window
- `audio\dsp\liquid_firdes_notch` — Design finite impulse response notch filter
- `audio\dsp\liquid_firdes_prototype` — Design (root-)Nyquist filter from prototype
- `audio\dsp\liquid_firdes_rcos` — Design Nyquist raised-cosine filter
- `audio\dsp\liquid_firdes_rfarcsech`
- `audio\dsp\liquid_firdes_rfexp`
- `audio\dsp\liquid_firdes_rfsech`
- `audio\dsp\liquid_firdes_rkaiser` — Design root-Nyquist Kaiser filter
- `audio\dsp\liquid_firdes_rrcos` — Design root-Nyquist raised-cosine filter
- `audio\dsp\liquid_firdes_windowf` — Design FIR filter using generic window/taper method
- `audio\dsp\liquid_firdespm_halfband_as` — Design halfband filter using Parks-McClellan algorithm given the filter length and desired stop-band suppression
- `audio\dsp\liquid_firdespm_halfband_ft` — Design halfband filter using Parks-McClellan algorithm given the filter length and desired transition band
- `audio\dsp\liquid_iirdes` — IIR filter design template


<a id="family-dsp-iirfilt"></a>
### IIR filters

- `audio\dsp\iirfilt_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirfilt_cccf_create` — Create infinite impulse response filter from external coefficients.
- `audio\dsp\iirfilt_cccf_create_dc_blocker` — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- `audio\dsp\iirfilt_cccf_create_differentiator` — Create 8th-order differentiator filter
- `audio\dsp\iirfilt_cccf_create_integrator` — Create 8th-order integrator filter
- `audio\dsp\iirfilt_cccf_create_lowpass` — Create simplified low-pass Butterworth IIR filter
- `audio\dsp\iirfilt_cccf_create_pll` — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- `audio\dsp\iirfilt_cccf_create_prototype` — Create IIR filter from design template
- `audio\dsp\iirfilt_cccf_create_sos` — Create IIR filter using 2nd-order sections from external coefficients.
- `audio\dsp\iirfilt_cccf_destroy` — Destroy iirfilt object, freeing all internal memory
- `audio\dsp\iirfilt_cccf_execute` — Compute filter output given a single input sample
- `audio\dsp\iirfilt_cccf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- `audio\dsp\iirfilt_cccf_freqresponse` — Compute complex frequency response of filter object
- `audio\dsp\iirfilt_cccf_get_length`
- `audio\dsp\iirfilt_cccf_get_psd` — Compute power spectral density response of filter object in dB
- `audio\dsp\iirfilt_cccf_get_scale` — Get output scaling for filter
- `audio\dsp\iirfilt_cccf_groupdelay` — Compute and return group delay of filter object
- `audio\dsp\iirfilt_cccf_print` — Print iirfilt object properties to stdout
- `audio\dsp\iirfilt_cccf_reset` — Reset iirfilt object internals
- `audio\dsp\iirfilt_cccf_set_scale` — Set output scaling for filter
- `audio\dsp\iirfilt_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirfilt_crcf_create` — Create infinite impulse response filter from external coefficients.
- `audio\dsp\iirfilt_crcf_create_dc_blocker` — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- `audio\dsp\iirfilt_crcf_create_differentiator` — Create 8th-order differentiator filter
- `audio\dsp\iirfilt_crcf_create_integrator` — Create 8th-order integrator filter
- `audio\dsp\iirfilt_crcf_create_lowpass` — Create simplified low-pass Butterworth IIR filter
- `audio\dsp\iirfilt_crcf_create_pll` — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- `audio\dsp\iirfilt_crcf_create_prototype` — Create IIR filter from design template
- `audio\dsp\iirfilt_crcf_create_sos` — Create IIR filter using 2nd-order sections from external coefficients.
- `audio\dsp\iirfilt_crcf_destroy` — Destroy iirfilt object, freeing all internal memory
- `audio\dsp\iirfilt_crcf_execute` — Compute filter output given a single input sample
- `audio\dsp\iirfilt_crcf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- `audio\dsp\iirfilt_crcf_freqresponse` — Compute complex frequency response of filter object
- `audio\dsp\iirfilt_crcf_get_length`
- `audio\dsp\iirfilt_crcf_get_psd` — Compute power spectral density response of filter object in dB
- `audio\dsp\iirfilt_crcf_get_scale` — Get output scaling for filter
- `audio\dsp\iirfilt_crcf_groupdelay` — Compute and return group delay of filter object
- `audio\dsp\iirfilt_crcf_print` — Print iirfilt object properties to stdout
- `audio\dsp\iirfilt_crcf_reset` — Reset iirfilt object internals
- `audio\dsp\iirfilt_crcf_set_scale` — Set output scaling for filter
- `audio\dsp\iirfilt_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirfilt_rrrf_create` — Create infinite impulse response filter from external coefficients.
- `audio\dsp\iirfilt_rrrf_create_dc_blocker` — Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)
- `audio\dsp\iirfilt_rrrf_create_differentiator` — Create 8th-order differentiator filter
- `audio\dsp\iirfilt_rrrf_create_integrator` — Create 8th-order integrator filter
- `audio\dsp\iirfilt_rrrf_create_lowpass` — Create simplified low-pass Butterworth IIR filter
- `audio\dsp\iirfilt_rrrf_create_pll` — Create filter to operate as second-order integrating phase-locked loop (active lag design)
- `audio\dsp\iirfilt_rrrf_create_prototype` — Create IIR filter from design template
- `audio\dsp\iirfilt_rrrf_create_sos` — Create IIR filter using 2nd-order sections from external coefficients.
- `audio\dsp\iirfilt_rrrf_destroy` — Destroy iirfilt object, freeing all internal memory
- `audio\dsp\iirfilt_rrrf_execute` — Compute filter output given a single input sample
- `audio\dsp\iirfilt_rrrf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)
- `audio\dsp\iirfilt_rrrf_freqresponse` — Compute complex frequency response of filter object
- `audio\dsp\iirfilt_rrrf_get_length`
- `audio\dsp\iirfilt_rrrf_get_psd` — Compute power spectral density response of filter object in dB
- `audio\dsp\iirfilt_rrrf_get_scale` — Get output scaling for filter
- `audio\dsp\iirfilt_rrrf_groupdelay` — Compute and return group delay of filter object
- `audio\dsp\iirfilt_rrrf_print` — Print iirfilt object properties to stdout
- `audio\dsp\iirfilt_rrrf_reset` — Reset iirfilt object internals
- `audio\dsp\iirfilt_rrrf_set_scale` — Set output scaling for filter


<a id="family-dsp-iirfiltsos"></a>
### Second-order sections

- `audio\dsp\iirfiltsos_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirfiltsos_cccf_create` — create 2nd-order infinite impulse response filter
- `audio\dsp\iirfiltsos_cccf_destroy` — destroy iirfiltsos object, freeing all internal memory
- `audio\dsp\iirfiltsos_cccf_execute`
- `audio\dsp\iirfiltsos_cccf_execute_df1` — compute filter output, direct-form I method
- `audio\dsp\iirfiltsos_cccf_execute_df2` — compute filter output, direct-form II method
- `audio\dsp\iirfiltsos_cccf_groupdelay` — compute and return group delay of filter object
- `audio\dsp\iirfiltsos_cccf_print` — print iirfiltsos object properties to stdout
- `audio\dsp\iirfiltsos_cccf_reset` — clear/reset iirfiltsos object internals
- `audio\dsp\iirfiltsos_cccf_set_coefficients` — explicitly set 2nd-order IIR filter coefficients
- `audio\dsp\iirfiltsos_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirfiltsos_crcf_create` — create 2nd-order infinite impulse response filter
- `audio\dsp\iirfiltsos_crcf_destroy` — destroy iirfiltsos object, freeing all internal memory
- `audio\dsp\iirfiltsos_crcf_execute`
- `audio\dsp\iirfiltsos_crcf_execute_df1` — compute filter output, direct-form I method
- `audio\dsp\iirfiltsos_crcf_execute_df2` — compute filter output, direct-form II method
- `audio\dsp\iirfiltsos_crcf_groupdelay` — compute and return group delay of filter object
- `audio\dsp\iirfiltsos_crcf_print` — print iirfiltsos object properties to stdout
- `audio\dsp\iirfiltsos_crcf_reset` — clear/reset iirfiltsos object internals
- `audio\dsp\iirfiltsos_crcf_set_coefficients` — explicitly set 2nd-order IIR filter coefficients
- `audio\dsp\iirfiltsos_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirfiltsos_rrrf_create` — create 2nd-order infinite impulse response filter
- `audio\dsp\iirfiltsos_rrrf_destroy` — destroy iirfiltsos object, freeing all internal memory
- `audio\dsp\iirfiltsos_rrrf_execute`
- `audio\dsp\iirfiltsos_rrrf_execute_df1` — compute filter output, direct-form I method
- `audio\dsp\iirfiltsos_rrrf_execute_df2` — compute filter output, direct-form II method
- `audio\dsp\iirfiltsos_rrrf_groupdelay` — compute and return group delay of filter object
- `audio\dsp\iirfiltsos_rrrf_print` — print iirfiltsos object properties to stdout
- `audio\dsp\iirfiltsos_rrrf_reset` — clear/reset iirfiltsos object internals
- `audio\dsp\iirfiltsos_rrrf_set_coefficients` — explicitly set 2nd-order IIR filter coefficients


<a id="family-dsp-hilbert"></a>
### Hilbert transforms

- `audio\dsp\iirhilbf_c2r_execute` — Execute Hilbert transform (complex to real)
- `audio\dsp\iirhilbf_c2r_execute_block` — Execute Hilbert transform (complex to real) on a block of samples
- `audio\dsp\iirhilbf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirhilbf_create` — Create a iirhilb object with a particular filter type, order, and desired pass- and stop-band attenuation.
- `audio\dsp\iirhilbf_create_default` — Create a default iirhilb object with a particular filter order.
- `audio\dsp\iirhilbf_decim_execute` — Execute Hilbert transform decimator (real to complex)
- `audio\dsp\iirhilbf_decim_execute_block` — Execute Hilbert transform decimator (real to complex) on a block of samples
- `audio\dsp\iirhilbf_destroy` — Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.
- `audio\dsp\iirhilbf_interp_execute` — Run the Hilbert interpolator, converting one complex input sample into two real output samples.
- `audio\dsp\iirhilbf_interp_execute_block` — Execute Hilbert transform interpolator (complex to real) on a block of samples
- `audio\dsp\iirhilbf_print` — Print iirhilb object internals to stdout
- `audio\dsp\iirhilbf_r2c_execute` — Execute Hilbert transform (real to complex)
- `audio\dsp\iirhilbf_r2c_execute_block` — Execute Hilbert transform (real to complex) on a block of samples
- `audio\dsp\iirhilbf_reset` — Reset iirhilb object internal state


<a id="family-dsp-iirinterp"></a>
### IIR interpolation

- `audio\dsp\iirinterp_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirinterp_cccf_create` — Create infinite impulse response interpolator from external coefficients.
- `audio\dsp\iirinterp_cccf_create_default` — Create interpolator object with default Butterworth prototype
- `audio\dsp\iirinterp_cccf_create_prototype` — Create IIR interpolator from prototype
- `audio\dsp\iirinterp_cccf_destroy` — Destroy interpolator object and free internal memory
- `audio\dsp\iirinterp_cccf_execute` — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- `audio\dsp\iirinterp_cccf_execute_block` — Execute interpolation on block of input samples
- `audio\dsp\iirinterp_cccf_groupdelay` — Compute and return group delay of object
- `audio\dsp\iirinterp_cccf_print` — Print interpolator object internals to stdout
- `audio\dsp\iirinterp_cccf_reset`
- `audio\dsp\iirinterp_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirinterp_crcf_create` — Create infinite impulse response interpolator from external coefficients.
- `audio\dsp\iirinterp_crcf_create_default` — Create interpolator object with default Butterworth prototype
- `audio\dsp\iirinterp_crcf_create_prototype` — Create IIR interpolator from prototype
- `audio\dsp\iirinterp_crcf_destroy` — Destroy interpolator object and free internal memory
- `audio\dsp\iirinterp_crcf_execute` — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- `audio\dsp\iirinterp_crcf_execute_block` — Execute interpolation on block of input samples
- `audio\dsp\iirinterp_crcf_groupdelay` — Compute and return group delay of object
- `audio\dsp\iirinterp_crcf_print` — Print interpolator object internals to stdout
- `audio\dsp\iirinterp_crcf_reset`
- `audio\dsp\iirinterp_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\iirinterp_rrrf_create` — Create infinite impulse response interpolator from external coefficients.
- `audio\dsp\iirinterp_rrrf_create_default` — Create interpolator object with default Butterworth prototype
- `audio\dsp\iirinterp_rrrf_create_prototype` — Create IIR interpolator from prototype
- `audio\dsp\iirinterp_rrrf_destroy` — Destroy interpolator object and free internal memory
- `audio\dsp\iirinterp_rrrf_execute` — Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)
- `audio\dsp\iirinterp_rrrf_execute_block` — Execute interpolation on block of input samples
- `audio\dsp\iirinterp_rrrf_groupdelay` — Compute and return group delay of object
- `audio\dsp\iirinterp_rrrf_print` — Print interpolator object internals to stdout
- `audio\dsp\iirinterp_rrrf_reset`


<a id="family-dsp-filter-analysis"></a>
### Filter characteristics

- `audio\dsp\liquid_filter_autocorr`
- `audio\dsp\liquid_filter_crosscorr`
- `audio\dsp\liquid_filter_energy` — Compute relative out-of-band energy
- `audio\dsp\liquid_filter_isi`
- `audio\dsp\liquid_freqrespcf` — Get static frequency response from filter coefficients at particular frequency with complex coefficients
- `audio\dsp\liquid_freqrespf` — Get static frequency response from filter coefficients at particular frequency with real-valued coefficients
- `audio\dsp\liquid_levinson` — solve the Yule-Walker equations using Levinson-Durbin recursion for _symmetric_ autocorrelation
- `audio\dsp\liquid_lpc` — compute the linear prediction coefficients for an input signal _x


<a id="family-dsp-ordfilt"></a>
### Order statistics

- `audio\dsp\ordfilt_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\ordfilt_rrrf_create` — Create a order-statistic filter (ordfilt) object by specifying the buffer size and appropriate sample index of order statistic.
- `audio\dsp\ordfilt_rrrf_create_medfilt` — Create a median filter by specifying buffer semi-length.
- `audio\dsp\ordfilt_rrrf_destroy` — Destroy filter object and free all internal memory
- `audio\dsp\ordfilt_rrrf_execute` — Execute on the filter's internal buffer
- `audio\dsp\ordfilt_rrrf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\ordfilt_rrrf_execute_one` — Execute filter on one sample, equivalent to push() and execute()
- `audio\dsp\ordfilt_rrrf_print` — Print filter object information to stdout
- `audio\dsp\ordfilt_rrrf_push` — Push sample into filter object's internal buffer
- `audio\dsp\ordfilt_rrrf_reset` — Reset filter object's internal buffer
- `audio\dsp\ordfilt_rrrf_write` — Write block of samples into object's internal buffer


<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

- `audio\dsp\resamp2_cccf_filter_execute` — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.
- `audio\dsp\resamp2_crcf_filter_execute` — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.
- `audio\dsp\resamp2_rrrf_filter_execute` — Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
