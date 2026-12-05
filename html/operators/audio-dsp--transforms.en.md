# Spectral transforms

Spectral transforms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-transforms"></a>
## Spectral transforms

Transform signals and estimate their spectral characteristics.

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L506) — Disable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L507) — Enable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L508) — Copy object including all internal objects and state
- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L509) — Create asgram object with size _nfft
- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L510) — Destroy asgram object, freeing all internally-allocated memory
- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L511) — Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location
- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L512) — Compute spectral periodogram output from current buffer contents and print standard format to stdout
- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L513) — Push a single sample into the asgram object, executing internal transform as necessary.
- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L514) — Reset the internal state of the asgram object
- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L515) — Set the display's 10 characters for output string starting from the weakest and ending with the strongest
- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L516) — Set the scale and offset for spectrogram in terms of dB for display purposes
- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L517) — Write a block of samples to the asgram object, executing internal transforms as necessary.
- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L518) — Disable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L519) — Enable automatic display scaling based on noise floor estimation
- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L520) — Copy object including all internal objects and state
- [`audio\dsp\asgramf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L521) — Create asgram object with size _nfft
- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L522) — Destroy asgram object, freeing all internally-allocated memory
- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L523) — Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location
- [`audio\dsp\asgramf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L524) — Compute spectral periodogram output from current buffer contents and print standard format to stdout
- [`audio\dsp\asgramf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L525) — Push a single sample into the asgram object, executing internal transform as necessary.
- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L526) — Reset the internal state of the asgram object
- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L527) — Set the display's 10 characters for output string starting from the weakest and ending with the strongest
- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L528) — Set the scale and offset for spectrogram in terms of dB for display purposes
- [`audio\dsp\asgramf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L529) — Write a block of samples to the asgram object, executing internal transforms as necessary.
- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L930) — Create regular complex one-dimensional transform
- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L931) — Create real-to-real one-dimensional transform
- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L932) — Destroy transform and free all internally-allocated memory
- [`audio\dsp\fft_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L933) — Run the transform on the assigned input buffer and write the result to the assigned output buffer.
- [`audio\dsp\fft_free`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L934) — Free the one-dimensional array allocated by fft_malloc.
- [`audio\dsp\fft_malloc`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L935) — Allocate a one-dimensional array similar to the ordinary malloc.
- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L936) — Print transform plan and internal strategy to stdout.
- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L937) — Perform n-point real one-dimensional FFT allocating plan internally
- [`audio\dsp\fft_run`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L938) — Perform n-point FFT allocating plan internally
- [`audio\dsp\fft_shift`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L939) — Perform _n-point FFT shift in O(n) time and O(1) memory
- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L940) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L941) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L942) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L943) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L944) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L945) — Get output scaling for filter
- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L946) — Print filter object information to stdout
- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L947) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L948) — Set output scaling for filter
- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L949) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L950) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L951) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L952) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L953) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L954) — Get output scaling for filter
- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L955) — Print filter object information to stdout
- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L956) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L957) — Set output scaling for filter
- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L958) — Copy object including all internal objects and state
- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L959) — Create FFT-based FIR filter using external coefficients
- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L960) — Destroy filter object and free all internal memory
- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L961) — Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L962) — Get length of filter object's internal coefficients
- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L963) — Get output scaling for filter
- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L964) — Print filter object information to stdout
- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L965) — Reset filter object's internal buffer
- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L966) — Set output scaling for filter
- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L1635) — If using fftw library (and not overridden with configuration), clean up planner's persistent data.
- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2580) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2581) — Copy object including all internal objects and state
- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2582) — Create spgram object, fully defined
- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2583) — Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4
- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2584) — Destroy spgram object, freeing all internally-allocated memory
- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2585) — Estimate spectrum on input signal (create temporary object for convenience
- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2586) — Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure
- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2587) — Get the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2588) — Get delay between transforms
- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2589) — Get transform (FFT) size
- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2590) — Get number of samples processed since reset
- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2591) — Get number of samples processed since object was created
- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2592) — Get number of transforms processed since reset
- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2593) — Get number of transforms processed since object was created
- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2594) — Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents
- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2595) — Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents
- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2596) — Get length of input tapering window
- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2597) — Get window type used for spectral estimation
- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2598) — Print internal state of the object to stdout
- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2599) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2600) — Reset the object to its original state completely.
- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2601) — Set the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2602) — Set the center frequency of the received signal.
- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2603) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2604) — Write a block of samples to the object, executing internal transform as necessary.
- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2605) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2606) — Copy object including all internal objects and state
- [`audio\dsp\spgramf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2607) — Create spgram object, fully defined
- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2608) — Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4
- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2609) — Destroy spgram object, freeing all internally-allocated memory
- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2610) — Estimate spectrum on input signal (create temporary object for convenience
- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2611) — Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure
- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2612) — Get the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2613) — Get delay between transforms
- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2614) — Get transform (FFT) size
- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2615) — Get number of samples processed since reset
- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2616) — Get number of samples processed since object was created
- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2617) — Get number of transforms processed since reset
- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2618) — Get number of transforms processed since object was created
- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2619) — Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents
- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2620) — Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents
- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2621) — Get length of input tapering window
- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2622) — Get window type used for spectral estimation
- [`audio\dsp\spgramf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2623) — Print internal state of the object to stdout
- [`audio\dsp\spgramf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2624) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2625) — Reset the object to its original state completely.
- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2626) — Set the filter bandwidth for accumulating independent transform squared magnitude outputs.
- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2627) — Set the center frequency of the received signal.
- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2628) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spgramf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2629) — Write a block of samples to the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2630) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2631) — Copy object including all internal objects and state
- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2632) — Create spwaterfall object, fully defined
- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2633) — Create default spwaterfall object (Kaiser-Bessel window)
- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2634) — Destroy spwaterfall object, freeing all internally-allocated memory
- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2635) — Export set of files for plotting
- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2636) — Get delay between transforms used in spectral estimation
- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2637) — Get FFT size (columns in PSD output)
- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2638) — Get number of samples processed since object was created
- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2639) — Get number of accumulated FFTs (rows in PSD output)
- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2640) — Get power spectral density (PSD), size: nfft x time
- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2641) — Get window length used in spectral estimation
- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2642) — Get window type used in spectral estimation
- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2643) — Print internal state of the object to stdout
- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2644) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2645) — Reset the object to its original state completely.
- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2646) — Set commands for executing directly before 'plot' statement.
- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2647) — Set the canvas size.
- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2648) — Set the center frequency of the received signal.
- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2649) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2650) — Write a block of samples to the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2651) — Clears the internal state of the object, but not the internal buffer
- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2652) — Copy object including all internal objects and state
- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2653) — Create spwaterfall object, fully defined
- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2654) — Create default spwaterfall object (Kaiser-Bessel window)
- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2655) — Destroy spwaterfall object, freeing all internally-allocated memory
- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2656) — Export set of files for plotting
- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2657) — Get delay between transforms used in spectral estimation
- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2658) — Get FFT size (columns in PSD output)
- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2659) — Get number of samples processed since object was created
- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2660) — Get number of accumulated FFTs (rows in PSD output)
- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2661) — Get power spectral density (PSD), size: nfft x time
- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2662) — Get window length used in spectral estimation
- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2663) — Get window type used in spectral estimation
- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2664) — Print internal state of the object to stdout
- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2665) — Push a single sample into the object, executing internal transform as necessary.
- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2666) — Reset the object to its original state completely.
- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2667) — Set commands for executing directly before 'plot' statement.
- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2668) — Set the canvas size.
- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2669) — Set the center frequency of the received signal.
- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2670) — Set the sample rate (frequency) of the received signal.
- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2671) — Write a block of samples to the object, executing internal transform as necessary.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
