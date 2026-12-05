# Spectral transforms

Spectral transforms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

FFT converts a block between time and frequency representations. Spectrum analyzers accumulate estimates across successive blocks; spectrogram and waterfall operations also relate the spectrum to time.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-transforms"></a>
## Spectral transforms

Transform signals and estimate their spectral characteristics.


<a id="family-dsp-asgram"></a>
### Text spectrum display

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft` | Number of spectral bins and width of the ASCII line. |
| `_x`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_ascii`, `_peakval`, `_peakfreq` | Output line and peak values: level in dB and normalized frequency. |
| `_ref`, `_div` | ASCII reference level and scale step in dB. |

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22373) — Disable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22385) — Enable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22397) — Copy object including all internal objects and state
- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22409) — Create asgram object with size _nfft
- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22421) — Destroy asgram object, freeing all internally-allocated memory
- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22433) — Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location
- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22448) — Compute spectral periodogram output from current buffer contents and print standard format to stdout
- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22460) — Push a single sample into the asgram object, executing internal transform as necessary.
- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22473) — Reset the internal state of the asgram object
- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22485) — Set the display's 10 characters for output string starting from the weakest and ending with the strongest
- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22498) — Set the scale and offset for spectrogram in terms of dB for display purposes
- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22512) — Write a block of samples to the asgram object, executing internal transforms as necessary.
- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22526) — Disable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22538) — Enable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22550) — Copy object including all internal objects and state
- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22562) — Create asgram object with size _nfft
- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22574) — Destroy asgram object, freeing all internally-allocated memory
- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22586) — Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location
- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22601) — Compute spectral periodogram output from current buffer contents and print standard format to stdout
- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22613) — Push a single sample into the asgram object, executing internal transform as necessary.
- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22626) — Reset the internal state of the asgram object
- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22638) — Set the display's 10 characters for output string starting from the weakest and ending with the strongest
- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22651) — Set the scale and offset for spectrogram in terms of dB for display purposes
- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L22665) — Write a block of samples to the asgram object, executing internal transforms as necessary.


<a id="family-dsp-fft"></a>
### Fourier transforms

| Arguments | Meaning and use |
| --- | --- |
| `_p` | Prepared FFT plan retained between executions. |
| `_n`, `_x`, `_y` | Transform length and input/output arrays of the appropriate type. |
| `_dir`, `_type`, `_flags` | FFT direction or real-transform type, and planning flags. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27860) — Create regular complex one-dimensional transform
- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27876) — Create real-to-real one-dimensional transform
- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27892) — Destroy transform and free all internally-allocated memory
- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27904) — Run the transform on the assigned input buffer and write the result to the assigned output buffer.
- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27916) — Free the one-dimensional array allocated by fft_malloc.
- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27928) — Allocate a one-dimensional array similar to the ordinary malloc.
- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27940) — Print transform plan and internal strategy to stdout.
- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27952) — Perform n-point real one-dimensional FFT allocating plan internally
- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27968) — Perform n-point FFT allocating plan internally
- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27984) — Perform _n-point FFT shift in O(n) time and O(1) memory
- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L37079) — If using fftw library (and not overridden with configuration), clean up planner's persistent data.


<a id="family-dsp-fftfilt"></a>
### FFT block filtering

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_x`, `_y`, `_n` | Input/output blocks of `_n` samples; `_n` is selected when creating the FFT filter. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27997) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28009) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28023) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28035) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28049) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28061) — Get output scaling for filter
- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28074) — Print filter object information to stdout
- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28086) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28098) — Set output scaling for filter
- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28111) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28123) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28137) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28149) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28163) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28175) — Get output scaling for filter
- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28188) — Print filter object information to stdout
- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28200) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28212) — Set output scaling for filter
- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28225) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28237) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28251) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28263) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28277) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28289) — Get output scaling for filter
- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28302) — Print filter object information to stdout
- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28314) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L28326) — Set output scaling for filter


<a id="family-dsp-spgram"></a>
### Spectrum estimation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_psd` | Array of `_nfft` spectral-density values; `get_psd` returns dB and `get_psd_mag` linear values. |
| `_alpha` | Spectral-estimate accumulation/smoothing coefficient. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_filename` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49612) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49624) — Copy object including all internal objects and state
- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49636) — Create spgram object, fully defined
- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49651) — Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4
- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49663) — Destroy spgram object, freeing all internally-allocated memory
- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49675) — Estimate spectrum on input signal (create temporary object for convenience
- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49690) — Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure
- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49703) — Get the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49715) — Get delay between transforms
- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49727) — Get transform (FFT) size
- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49739) — Get number of samples processed since reset
- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49751) — Get number of samples processed since object was created
- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49763) — Get number of transforms processed since reset
- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49775) — Get number of transforms processed since object was created
- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49787) — Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents
- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49800) — Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents
- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49813) — Get length of input tapering window
- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49825) — Get window type used for spectral estimation
- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49837) — Print internal state of the object to stdout
- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49849) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49862) — Reset the object to its original state completely.
- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49874) — Set the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49887) — Set the center frequency of the received signal.
- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49900) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49913) — Write a block of samples to the object, executing internal transform as necessary.
- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49927) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49939) — Copy object including all internal objects and state
- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49951) — Create spgram object, fully defined
- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49966) — Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4
- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49978) — Destroy spgram object, freeing all internally-allocated memory
- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L49990) — Estimate spectrum on input signal (create temporary object for convenience
- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50005) — Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure
- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50018) — Get the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50030) — Get delay between transforms
- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50042) — Get transform (FFT) size
- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50054) — Get number of samples processed since reset
- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50066) — Get number of samples processed since object was created
- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50078) — Get number of transforms processed since reset
- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50090) — Get number of transforms processed since object was created
- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50102) — Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents
- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50115) — Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents
- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50128) — Get length of input tapering window
- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50140) — Get window type used for spectral estimation
- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50152) — Print internal state of the object to stdout
- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50164) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50177) — Reset the object to its original state completely.
- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50189) — Set the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50202) — Set the center frequency of the received signal.
- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50215) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50228) — Write a block of samples to the object, executing internal transform as necessary.


<a id="family-dsp-spwaterfall"></a>
### Spectrum over time

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50242) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50254) — Copy object including all internal objects and state
- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50266) — Create spwaterfall object, fully defined
- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50282) — Create default spwaterfall object (Kaiser-Bessel window)
- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50295) — Destroy spwaterfall object, freeing all internally-allocated memory
- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50307) — Export set of files for plotting
- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50320) — Get delay between transforms used in spectral estimation
- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50332) — Get FFT size (columns in PSD output)
- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50344) — Get number of samples processed since object was created
- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50356) — Get number of accumulated FFTs (rows in PSD output)
- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50368) — Get power spectral density (PSD), size: nfft x time
- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50380) — Get window length used in spectral estimation
- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50392) — Get window type used in spectral estimation
- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50404) — Print internal state of the object to stdout
- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50416) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50429) — Reset the object to its original state completely.
- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50441) — Set commands for executing directly before 'plot' statement.
- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50454) — Set the canvas size.
- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50468) — Set the center frequency of the received signal.
- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50481) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50494) — Write a block of samples to the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50508) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50520) — Copy object including all internal objects and state
- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50532) — Create spwaterfall object, fully defined
- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50548) — Create default spwaterfall object (Kaiser-Bessel window)
- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50561) — Destroy spwaterfall object, freeing all internally-allocated memory
- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50573) — Export set of files for plotting
- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50586) — Get delay between transforms used in spectral estimation
- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50598) — Get FFT size (columns in PSD output)
- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50610) — Get number of samples processed since object was created
- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50622) — Get number of accumulated FFTs (rows in PSD output)
- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50634) — Get power spectral density (PSD), size: nfft x time
- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50646) — Get window length used in spectral estimation
- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50658) — Get window type used in spectral estimation
- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50670) — Print internal state of the object to stdout
- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50682) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50695) — Reset the object to its original state completely.
- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50707) — Set commands for executing directly before 'plot' statement.
- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50720) — Set the canvas size.
- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50734) — Set the center frequency of the received signal.
- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50747) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L50760) — Write a block of samples to the object, executing internal transform as necessary.


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
