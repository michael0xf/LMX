# Spectral transforms

Spectral transforms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

FFT converts a block between time and frequency representations. Spectrum analyzers accumulate estimates across successive blocks; spectrogram and waterfall operations also relate the spectrum to time.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4636) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L15509) — Disable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L15514) — Enable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15519) — Copy object including all internal objects and state
- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20772) — Create asgram object with size _nfft
- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15524) — Destroy asgram object, freeing all internally-allocated memory
- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8389) — Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location
- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L15529) — Compute spectral periodogram output from current buffer contents and print standard format to stdout
- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19823) — Push a single sample into the asgram object, executing internal transform as necessary.
- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15534) — Reset the internal state of the asgram object
- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L7715) — Set the display's 10 characters for output string starting from the weakest and ending with the strongest
- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6606) — Set the scale and offset for spectrogram in terms of dB for display purposes
- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9906) — Write a block of samples to the asgram object, executing internal transforms as necessary.
- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L15539) — Disable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L15544) — Enable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15549) — Copy object including all internal objects and state
- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L20777) — Create asgram object with size _nfft
- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15554) — Destroy asgram object, freeing all internally-allocated memory
- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8394) — Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location
- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L15559) — Compute spectral periodogram output from current buffer contents and print standard format to stdout
- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L6474) — Push a single sample into the asgram object, executing internal transform as necessary.
- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15564) — Reset the internal state of the asgram object
- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L7720) — Set the display's 10 characters for output string starting from the weakest and ending with the strongest
- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6611) — Set the scale and offset for spectrogram in terms of dB for display purposes
- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L8913) — Write a block of samples to the asgram object, executing internal transforms as necessary.


<a id="family-dsp-fft"></a>
### Fourier transforms

| Arguments | Meaning and use |
| --- | --- |
| `_p` | Prepared FFT plan retained between executions. |
| `_n`, `_x`, `_y` | Transform length and input/output arrays of the appropriate type. |
| `_dir`, `_type`, `_flags` | FFT direction or real-transform type, and planning flags. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L14179) — Create regular complex one-dimensional transform
- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L14008) — Create real-to-real one-dimensional transform
- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L15223) — Destroy transform and free all internally-allocated memory
- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L15228) — Run the transform on the assigned input buffer and write the result to the assigned output buffer.
- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L20219) — Free the one-dimensional array allocated by fft_malloc.
- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L20686) — Allocate a one-dimensional array similar to the ordinary malloc.
- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L15233) — Print transform plan and internal strategy to stdout.
- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L14013) — Perform n-point real one-dimensional FFT allocating plan internally
- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L14184) — Perform n-point FFT allocating plan internally
- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L12735) — Perform _n-point FFT shift in O(n) time and O(1) memory
- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L14887) — If using fftw library (and not overridden with configuration), clean up planner's persistent data.


<a id="family-dsp-fftfilt"></a>
### FFT block filtering

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_x`, `_y`, `_n` | Input/output blocks of `_n` samples; `_n` is selected when creating the FFT filter. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16324) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L13132) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16329) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9621) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16334) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L9054) — Get output scaling for filter
- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L16339) — Print filter object information to stdout
- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16344) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L19703) — Set output scaling for filter
- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16349) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L11857) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16354) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9626) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16359) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8008) — Get output scaling for filter
- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16364) — Print filter object information to stdout
- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16369) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6272) — Set output scaling for filter
- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L16374) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L11862) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16379) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8598) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L16384) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L8013) — Get output scaling for filter
- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16389) — Print filter object information to stdout
- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16394) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L6277) — Set output scaling for filter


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

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L18914) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18919) — Copy object including all internal objects and state
- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L13849) — Create spgram object, fully defined
- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20782) — Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4
- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18924) — Destroy spgram object, freeing all internally-allocated memory
- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L14255) — Estimate spectrum on input signal (create temporary object for convenience
- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L7836) — Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure
- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L18929) — Get the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L18934) — Get delay between transforms
- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L18939) — Get transform (FFT) size
- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L18944) — Get number of samples processed since reset
- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L18949) — Get number of samples processed since object was created
- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L18954) — Get number of transforms processed since reset
- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L18959) — Get number of transforms processed since object was created
- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L7971) — Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents
- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L7976) — Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents
- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L18964) — Get length of input tapering window
- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L18969) — Get window type used for spectral estimation
- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L18974) — Print internal state of the object to stdout
- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19893) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L18979) — Reset the object to its original state completely.
- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L5656) — Set the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L6032) — Set the center frequency of the received signal.
- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6210) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9976) — Write a block of samples to the object, executing internal transform as necessary.
- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L18984) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L18989) — Copy object including all internal objects and state
- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L13854) — Create spgram object, fully defined
- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20787) — Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4
- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L18994) — Destroy spgram object, freeing all internally-allocated memory
- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L14079) — Estimate spectrum on input signal (create temporary object for convenience
- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L7841) — Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure
- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L18999) — Get the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L19004) — Get delay between transforms
- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L19009) — Get transform (FFT) size
- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L19014) — Get number of samples processed since reset
- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L19019) — Get number of samples processed since object was created
- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L19024) — Get number of transforms processed since reset
- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L19029) — Get number of transforms processed since object was created
- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L7981) — Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents
- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L7986) — Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents
- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L19034) — Get length of input tapering window
- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L19039) — Get window type used for spectral estimation
- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L19044) — Print internal state of the object to stdout
- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L6519) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19049) — Reset the object to its original state completely.
- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L5661) — Set the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L6037) — Set the center frequency of the received signal.
- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6215) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L8948) — Write a block of samples to the object, executing internal transform as necessary.


<a id="family-dsp-spwaterfall"></a>
### Spectrum over time

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L19054) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19059) — Copy object including all internal objects and state
- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L13869) — Create spwaterfall object, fully defined
- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20798) — Create default spwaterfall object (Kaiser-Bessel window)
- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19064) — Destroy spwaterfall object, freeing all internally-allocated memory
- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L7731) — Export set of files for plotting
- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L19069) — Get delay between transforms used in spectral estimation
- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L19074) — Get FFT size (columns in PSD output)
- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L19079) — Get number of samples processed since object was created
- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L19084) — Get number of accumulated FFTs (rows in PSD output)
- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L19089) — Get power spectral density (PSD), size: nfft x time
- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L19094) — Get window length used in spectral estimation
- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L19099) — Get window type used in spectral estimation
- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L19104) — Print internal state of the object to stdout
- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19898) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19109) — Reset the object to its original state completely.
- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L7758) — Set commands for executing directly before 'plot' statement.
- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L10778) — Set the canvas size.
- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L6042) — Set the center frequency of the received signal.
- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6220) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9981) — Write a block of samples to the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L19114) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19119) — Copy object including all internal objects and state
- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L13874) — Create spwaterfall object, fully defined
- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20803) — Create default spwaterfall object (Kaiser-Bessel window)
- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19124) — Destroy spwaterfall object, freeing all internally-allocated memory
- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L7736) — Export set of files for plotting
- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L19129) — Get delay between transforms used in spectral estimation
- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L19134) — Get FFT size (columns in PSD output)
- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L19139) — Get number of samples processed since object was created
- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L19144) — Get number of accumulated FFTs (rows in PSD output)
- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L19149) — Get power spectral density (PSD), size: nfft x time
- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L19154) — Get window length used in spectral estimation
- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L19159) — Get window type used in spectral estimation
- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L19164) — Print internal state of the object to stdout
- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L6524) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19169) — Reset the object to its original state completely.
- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L7763) — Set commands for executing directly before 'plot' statement.
- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L10783) — Set the canvas size.
- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L6047) — Set the center frequency of the received signal.
- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L6225) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L8953) — Write a block of samples to the object, executing internal transform as necessary.


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
