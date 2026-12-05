# Buffers and delays

Buffers and delays — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

A circular buffer separates stream writes from reads. A sliding window retains recent samples, while a delay line returns them at a specified offset. Object size determines the available history.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-buffers"></a>
## Buffers and delays


<a id="family-dsp-cbuffer"></a>
### Circular buffers

- `audio\dsp\cbuffercf_copy` — Copy object including all internal objects and state
- `audio\dsp\cbuffercf_create` — Create circular buffer object of a particular maximum storage length
- `audio\dsp\cbuffercf_create_max` — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- `audio\dsp\cbuffercf_destroy` — Destroy cbuffer object, freeing all internal memory
- `audio\dsp\cbuffercf_is_empty`
- `audio\dsp\cbuffercf_is_full`
- `audio\dsp\cbuffercf_max_read` — Get the maximum number of elements you may read at once
- `audio\dsp\cbuffercf_max_size` — Get the maximum number of elements the buffer can hold
- `audio\dsp\cbuffercf_pop` — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- `audio\dsp\cbuffercf_print` — Print cbuffer object properties to stdout
- `audio\dsp\cbuffercf_push` — Write a single sample into the buffer
- `audio\dsp\cbuffercf_read` — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- `audio\dsp\cbuffercf_release` — Release _n samples from the buffer
- `audio\dsp\cbuffercf_reset`
- `audio\dsp\cbuffercf_size` — Get the number of elements currently in the buffer
- `audio\dsp\cbuffercf_space_available` — Get the number of available slots (max_size - size)
- `audio\dsp\cbuffercf_write` — Write a block of samples to the buffer
- `audio\dsp\cbufferf_copy` — Copy object including all internal objects and state
- `audio\dsp\cbufferf_create` — Create circular buffer object of a particular maximum storage length
- `audio\dsp\cbufferf_create_max` — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- `audio\dsp\cbufferf_destroy` — Destroy cbuffer object, freeing all internal memory
- `audio\dsp\cbufferf_is_empty`
- `audio\dsp\cbufferf_is_full`
- `audio\dsp\cbufferf_max_read` — Get the maximum number of elements you may read at once
- `audio\dsp\cbufferf_max_size` — Get the maximum number of elements the buffer can hold
- `audio\dsp\cbufferf_pop` — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- `audio\dsp\cbufferf_print` — Print cbuffer object properties to stdout
- `audio\dsp\cbufferf_push` — Write a single sample into the buffer
- `audio\dsp\cbufferf_read` — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- `audio\dsp\cbufferf_release` — Release _n samples from the buffer
- `audio\dsp\cbufferf_reset`
- `audio\dsp\cbufferf_size` — Get the number of elements currently in the buffer
- `audio\dsp\cbufferf_space_available` — Get the number of available slots (max_size - size)
- `audio\dsp\cbufferf_write` — Write a block of samples to the buffer


<a id="family-dsp-fdelay"></a>
### Fractional delay

- `audio\dsp\fdelay_crcf_adjust_delay` — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- `audio\dsp\fdelay_crcf_copy` — Copy a delay object including all internal objects and state
- `audio\dsp\fdelay_crcf_create` — Create a delay object with a maximum offset and filter specification
- `audio\dsp\fdelay_crcf_create_default` — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- `audio\dsp\fdelay_crcf_destroy` — Destroy delay object and free all internal memory
- `audio\dsp\fdelay_crcf_execute` — Execute vector dot product on the filter's internal buffer and coefficients
- `audio\dsp\fdelay_crcf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\fdelay_crcf_get_delay` — Get current delay from object (number of samples), ignoring nominal filter delay
- `audio\dsp\fdelay_crcf_get_m` — Get nominal filter delay (number of samples)
- `audio\dsp\fdelay_crcf_get_nmax` — Get maximum delay allowable by object (number of samples)
- `audio\dsp\fdelay_crcf_get_npfb` — Get number of filters in the polyphase filterbank
- `audio\dsp\fdelay_crcf_print` — Print delay object internals
- `audio\dsp\fdelay_crcf_push` — Push sample into filter object's internal buffer
- `audio\dsp\fdelay_crcf_reset` — Reset delay object internals
- `audio\dsp\fdelay_crcf_set_delay` — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- `audio\dsp\fdelay_crcf_write` — Write a block of samples into filter object's internal buffer
- `audio\dsp\fdelay_rrrf_adjust_delay` — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- `audio\dsp\fdelay_rrrf_copy` — Copy a delay object including all internal objects and state
- `audio\dsp\fdelay_rrrf_create` — Create a delay object with a maximum offset and filter specification
- `audio\dsp\fdelay_rrrf_create_default` — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- `audio\dsp\fdelay_rrrf_destroy` — Destroy delay object and free all internal memory
- `audio\dsp\fdelay_rrrf_execute` — Execute vector dot product on the filter's internal buffer and coefficients
- `audio\dsp\fdelay_rrrf_execute_block` — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- `audio\dsp\fdelay_rrrf_get_delay` — Get current delay from object (number of samples), ignoring nominal filter delay
- `audio\dsp\fdelay_rrrf_get_m` — Get nominal filter delay (number of samples)
- `audio\dsp\fdelay_rrrf_get_nmax` — Get maximum delay allowable by object (number of samples)
- `audio\dsp\fdelay_rrrf_get_npfb` — Get number of filters in the polyphase filterbank
- `audio\dsp\fdelay_rrrf_print` — Print delay object internals
- `audio\dsp\fdelay_rrrf_push` — Push sample into filter object's internal buffer
- `audio\dsp\fdelay_rrrf_reset` — Reset delay object internals
- `audio\dsp\fdelay_rrrf_set_delay` — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- `audio\dsp\fdelay_rrrf_write` — Write a block of samples into filter object's internal buffer


<a id="family-dsp-wdelay"></a>
### Delay lines

- `audio\dsp\wdelaycf_copy` — Copy object including all internal objects and state
- `audio\dsp\wdelaycf_create` — Create delay buffer object with a particular number of samples of delay
- `audio\dsp\wdelaycf_destroy` — Destroy delay buffer object, freeing internal memory
- `audio\dsp\wdelaycf_print` — Print delay buffer object's state to stdout
- `audio\dsp\wdelaycf_push` — Push new sample into delay buffer object
- `audio\dsp\wdelaycf_read` — Read delayed sample at the head of the buffer and store it to the output pointer
- `audio\dsp\wdelaycf_recreate` — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- `audio\dsp\wdelaycf_reset` — Reset object's internal state
- `audio\dsp\wdelayf_copy` — Copy object including all internal objects and state
- `audio\dsp\wdelayf_create` — Create delay buffer object with a particular number of samples of delay
- `audio\dsp\wdelayf_destroy` — Destroy delay buffer object, freeing internal memory
- `audio\dsp\wdelayf_print` — Print delay buffer object's state to stdout
- `audio\dsp\wdelayf_push` — Push new sample into delay buffer object
- `audio\dsp\wdelayf_read` — Read delayed sample at the head of the buffer and store it to the output pointer
- `audio\dsp\wdelayf_recreate` — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- `audio\dsp\wdelayf_reset` — Reset object's internal state


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
