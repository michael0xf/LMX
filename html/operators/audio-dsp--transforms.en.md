# Spectral transforms

Spectral transforms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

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

- `audio\dsp\asgramcf_autoscale_disable` — Disable automatic display scaling based on noise floor estimation
- `audio\dsp\asgramcf_autoscale_enable` — Enable automatic display scaling based on noise floor estimation
- `audio\dsp\asgramcf_copy` — Copy object including all internal objects and state
- `audio\dsp\asgramcf_create` — Create asgram object with size _nfft
- `audio\dsp\asgramcf_destroy` — Destroy asgram object, freeing all internally-allocated memory
- `audio\dsp\asgramcf_execute` — Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location
- `audio\dsp\asgramcf_print` — Compute spectral periodogram output from current buffer contents and print standard format to stdout
- `audio\dsp\asgramcf_push` — Push a single sample into the asgram object, executing internal transform as necessary.
- `audio\dsp\asgramcf_reset` — Reset the internal state of the asgram object
- `audio\dsp\asgramcf_set_display` — Set the display's 10 characters for output string starting from the weakest and ending with the strongest
- `audio\dsp\asgramcf_set_scale` — Set the scale and offset for spectrogram in terms of dB for display purposes
- `audio\dsp\asgramcf_write` — Write a block of samples to the asgram object, executing internal transforms as necessary.
- `audio\dsp\asgramf_autoscale_disable` — Disable automatic display scaling based on noise floor estimation
- `audio\dsp\asgramf_autoscale_enable` — Enable automatic display scaling based on noise floor estimation
- `audio\dsp\asgramf_copy` — Copy object including all internal objects and state
- `audio\dsp\asgramf_create` — Create asgram object with size _nfft
- `audio\dsp\asgramf_destroy` — Destroy asgram object, freeing all internally-allocated memory
- `audio\dsp\asgramf_execute` — Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location
- `audio\dsp\asgramf_print` — Compute spectral periodogram output from current buffer contents and print standard format to stdout
- `audio\dsp\asgramf_push` — Push a single sample into the asgram object, executing internal transform as necessary.
- `audio\dsp\asgramf_reset` — Reset the internal state of the asgram object
- `audio\dsp\asgramf_set_display` — Set the display's 10 characters for output string starting from the weakest and ending with the strongest
- `audio\dsp\asgramf_set_scale` — Set the scale and offset for spectrogram in terms of dB for display purposes
- `audio\dsp\asgramf_write` — Write a block of samples to the asgram object, executing internal transforms as necessary.


<a id="family-dsp-fft"></a>
### Fourier transforms

- `audio\dsp\fft_create_plan` — Create regular complex one-dimensional transform
- `audio\dsp\fft_create_plan_r2r_1d` — Create real-to-real one-dimensional transform
- `audio\dsp\fft_destroy_plan` — Destroy transform and free all internally-allocated memory
- `audio\dsp\fft_execute` — Run the transform on the assigned input buffer and write the result to the assigned output buffer.
- `audio\dsp\fft_free` — Free the one-dimensional array allocated by fft_malloc.
- `audio\dsp\fft_malloc` — Allocate a one-dimensional array similar to the ordinary malloc.
- `audio\dsp\fft_print_plan` — Print transform plan and internal strategy to stdout.
- `audio\dsp\fft_r2r_1d_run` — Perform n-point real one-dimensional FFT allocating plan internally
- `audio\dsp\fft_run` — Perform n-point FFT allocating plan internally
- `audio\dsp\fft_shift` — Perform _n-point FFT shift in O(n) time and O(1) memory
- `audio\dsp\liquid_fftwf_cleanup_wrapper` — If using fftw library (and not overridden with configuration), clean up planner's persistent data.


<a id="family-dsp-fftfilt"></a>
### FFT block filtering

- `audio\dsp\fftfilt_cccf_copy` — Copy object including all internal objects and state
- `audio\dsp\fftfilt_cccf_create` — Create FFT-based FIR filter using external coefficients
- `audio\dsp\fftfilt_cccf_destroy` — Destroy filter object and free all internal memory
- `audio\dsp\fftfilt_cccf_execute` — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\fftfilt_cccf_get_length` — Get length of filter object's internal coefficients
- `audio\dsp\fftfilt_cccf_get_scale` — Get output scaling for filter
- `audio\dsp\fftfilt_cccf_print` — Print filter object information to stdout
- `audio\dsp\fftfilt_cccf_reset` — Reset filter object's internal buffer
- `audio\dsp\fftfilt_cccf_set_scale` — Set output scaling for filter
- `audio\dsp\fftfilt_crcf_copy` — Copy object including all internal objects and state
- `audio\dsp\fftfilt_crcf_create` — Create FFT-based FIR filter using external coefficients
- `audio\dsp\fftfilt_crcf_destroy` — Destroy filter object and free all internal memory
- `audio\dsp\fftfilt_crcf_execute` — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\fftfilt_crcf_get_length` — Get length of filter object's internal coefficients
- `audio\dsp\fftfilt_crcf_get_scale` — Get output scaling for filter
- `audio\dsp\fftfilt_crcf_print` — Print filter object information to stdout
- `audio\dsp\fftfilt_crcf_reset` — Reset filter object's internal buffer
- `audio\dsp\fftfilt_crcf_set_scale` — Set output scaling for filter
- `audio\dsp\fftfilt_rrrf_copy` — Copy object including all internal objects and state
- `audio\dsp\fftfilt_rrrf_create` — Create FFT-based FIR filter using external coefficients
- `audio\dsp\fftfilt_rrrf_destroy` — Destroy filter object and free all internal memory
- `audio\dsp\fftfilt_rrrf_execute` — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\fftfilt_rrrf_get_length` — Get length of filter object's internal coefficients
- `audio\dsp\fftfilt_rrrf_get_scale` — Get output scaling for filter
- `audio\dsp\fftfilt_rrrf_print` — Print filter object information to stdout
- `audio\dsp\fftfilt_rrrf_reset` — Reset filter object's internal buffer
- `audio\dsp\fftfilt_rrrf_set_scale` — Set output scaling for filter


<a id="family-dsp-spgram"></a>
### Spectrum estimation

- `audio\dsp\spgramcf_clear` — Clears the internal state of the object, but not the internal buffer
- `audio\dsp\spgramcf_copy` — Copy object including all internal objects and state
- `audio\dsp\spgramcf_create` — Create spgram object, fully defined
- `audio\dsp\spgramcf_create_default` — Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4
- `audio\dsp\spgramcf_destroy` — Destroy spgram object, freeing all internally-allocated memory
- `audio\dsp\spgramcf_estimate_psd` — Estimate spectrum on input signal (create temporary object for convenience
- `audio\dsp\spgramcf_export_gnuplot` — Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure
- `audio\dsp\spgramcf_get_alpha` — Get the filter bandwidth for accumulating independent transform squared magnitude outputs.
- `audio\dsp\spgramcf_get_delay` — Get delay between transforms
- `audio\dsp\spgramcf_get_nfft` — Get transform (FFT) size
- `audio\dsp\spgramcf_get_num_samples` — Get number of samples processed since reset
- `audio\dsp\spgramcf_get_num_samples_total` — Get number of samples processed since object was created
- `audio\dsp\spgramcf_get_num_transforms` — Get number of transforms processed since reset
- `audio\dsp\spgramcf_get_num_transforms_total` — Get number of transforms processed since object was created
- `audio\dsp\spgramcf_get_psd` — Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents
- `audio\dsp\spgramcf_get_psd_mag` — Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents
- `audio\dsp\spgramcf_get_window_len` — Get length of input tapering window
- `audio\dsp\spgramcf_get_wtype` — Get window type used for spectral estimation
- `audio\dsp\spgramcf_print` — Print internal state of the object to stdout
- `audio\dsp\spgramcf_push` — Push a single sample into the object, executing internal transform as necessary.
- `audio\dsp\spgramcf_reset` — Reset the object to its original state completely.
- `audio\dsp\spgramcf_set_alpha` — Set the filter bandwidth for accumulating independent transform squared magnitude outputs.
- `audio\dsp\spgramcf_set_freq` — Set the center frequency of the received signal.
- `audio\dsp\spgramcf_set_rate` — Set the sample rate (frequency) of the received signal.
- `audio\dsp\spgramcf_write` — Write a block of samples to the object, executing internal transform as necessary.
- `audio\dsp\spgramf_clear` — Clears the internal state of the object, but not the internal buffer
- `audio\dsp\spgramf_copy` — Copy object including all internal objects and state
- `audio\dsp\spgramf_create` — Create spgram object, fully defined
- `audio\dsp\spgramf_create_default` — Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4
- `audio\dsp\spgramf_destroy` — Destroy spgram object, freeing all internally-allocated memory
- `audio\dsp\spgramf_estimate_psd` — Estimate spectrum on input signal (create temporary object for convenience
- `audio\dsp\spgramf_export_gnuplot` — Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure
- `audio\dsp\spgramf_get_alpha` — Get the filter bandwidth for accumulating independent transform squared magnitude outputs.
- `audio\dsp\spgramf_get_delay` — Get delay between transforms
- `audio\dsp\spgramf_get_nfft` — Get transform (FFT) size
- `audio\dsp\spgramf_get_num_samples` — Get number of samples processed since reset
- `audio\dsp\spgramf_get_num_samples_total` — Get number of samples processed since object was created
- `audio\dsp\spgramf_get_num_transforms` — Get number of transforms processed since reset
- `audio\dsp\spgramf_get_num_transforms_total` — Get number of transforms processed since object was created
- `audio\dsp\spgramf_get_psd` — Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents
- `audio\dsp\spgramf_get_psd_mag` — Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents
- `audio\dsp\spgramf_get_window_len` — Get length of input tapering window
- `audio\dsp\spgramf_get_wtype` — Get window type used for spectral estimation
- `audio\dsp\spgramf_print` — Print internal state of the object to stdout
- `audio\dsp\spgramf_push` — Push a single sample into the object, executing internal transform as necessary.
- `audio\dsp\spgramf_reset` — Reset the object to its original state completely.
- `audio\dsp\spgramf_set_alpha` — Set the filter bandwidth for accumulating independent transform squared magnitude outputs.
- `audio\dsp\spgramf_set_freq` — Set the center frequency of the received signal.
- `audio\dsp\spgramf_set_rate` — Set the sample rate (frequency) of the received signal.
- `audio\dsp\spgramf_write` — Write a block of samples to the object, executing internal transform as necessary.


<a id="family-dsp-spwaterfall"></a>
### Spectrum over time

- `audio\dsp\spwaterfallcf_clear` — Clears the internal state of the object, but not the internal buffer
- `audio\dsp\spwaterfallcf_copy` — Copy object including all internal objects and state
- `audio\dsp\spwaterfallcf_create` — Create spwaterfall object, fully defined
- `audio\dsp\spwaterfallcf_create_default` — Create default spwaterfall object (Kaiser-Bessel window)
- `audio\dsp\spwaterfallcf_destroy` — Destroy spwaterfall object, freeing all internally-allocated memory
- `audio\dsp\spwaterfallcf_export` — Export set of files for plotting
- `audio\dsp\spwaterfallcf_get_delay` — Get delay between transforms used in spectral estimation
- `audio\dsp\spwaterfallcf_get_num_freq` — Get FFT size (columns in PSD output)
- `audio\dsp\spwaterfallcf_get_num_samples_total` — Get number of samples processed since object was created
- `audio\dsp\spwaterfallcf_get_num_time` — Get number of accumulated FFTs (rows in PSD output)
- `audio\dsp\spwaterfallcf_get_psd` — Get power spectral density (PSD), size: nfft x time
- `audio\dsp\spwaterfallcf_get_window_len` — Get window length used in spectral estimation
- `audio\dsp\spwaterfallcf_get_wtype` — Get window type used in spectral estimation
- `audio\dsp\spwaterfallcf_print` — Print internal state of the object to stdout
- `audio\dsp\spwaterfallcf_push` — Push a single sample into the object, executing internal transform as necessary.
- `audio\dsp\spwaterfallcf_reset` — Reset the object to its original state completely.
- `audio\dsp\spwaterfallcf_set_commands` — Set commands for executing directly before 'plot' statement.
- `audio\dsp\spwaterfallcf_set_dims` — Set the canvas size.
- `audio\dsp\spwaterfallcf_set_freq` — Set the center frequency of the received signal.
- `audio\dsp\spwaterfallcf_set_rate` — Set the sample rate (frequency) of the received signal.
- `audio\dsp\spwaterfallcf_write` — Write a block of samples to the object, executing internal transform as necessary.
- `audio\dsp\spwaterfallf_clear` — Clears the internal state of the object, but not the internal buffer
- `audio\dsp\spwaterfallf_copy` — Copy object including all internal objects and state
- `audio\dsp\spwaterfallf_create` — Create spwaterfall object, fully defined
- `audio\dsp\spwaterfallf_create_default` — Create default spwaterfall object (Kaiser-Bessel window)
- `audio\dsp\spwaterfallf_destroy` — Destroy spwaterfall object, freeing all internally-allocated memory
- `audio\dsp\spwaterfallf_export` — Export set of files for plotting
- `audio\dsp\spwaterfallf_get_delay` — Get delay between transforms used in spectral estimation
- `audio\dsp\spwaterfallf_get_num_freq` — Get FFT size (columns in PSD output)
- `audio\dsp\spwaterfallf_get_num_samples_total` — Get number of samples processed since object was created
- `audio\dsp\spwaterfallf_get_num_time` — Get number of accumulated FFTs (rows in PSD output)
- `audio\dsp\spwaterfallf_get_psd` — Get power spectral density (PSD), size: nfft x time
- `audio\dsp\spwaterfallf_get_window_len` — Get window length used in spectral estimation
- `audio\dsp\spwaterfallf_get_wtype` — Get window type used in spectral estimation
- `audio\dsp\spwaterfallf_print` — Print internal state of the object to stdout
- `audio\dsp\spwaterfallf_push` — Push a single sample into the object, executing internal transform as necessary.
- `audio\dsp\spwaterfallf_reset` — Reset the object to its original state completely.
- `audio\dsp\spwaterfallf_set_commands` — Set commands for executing directly before 'plot' statement.
- `audio\dsp\spwaterfallf_set_dims` — Set the canvas size.
- `audio\dsp\spwaterfallf_set_freq` — Set the center frequency of the received signal.
- `audio\dsp\spwaterfallf_set_rate` — Set the sample rate (frequency) of the received signal.
- `audio\dsp\spwaterfallf_write` — Write a block of samples to the object, executing internal transform as necessary.


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
