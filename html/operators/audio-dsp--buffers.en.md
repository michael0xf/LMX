# Buffers and delays

Buffers and delays — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A circular buffer separates stream writes from reads. A sliding window retains recent samples, while a delay line returns them at a specified offset. Object size determines the available history.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L5157) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-buffers"></a>
## Buffers and delays


<a id="family-dsp-cbuffer"></a>
### Circular buffers

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_max_size`, `_max_read` | Ring capacity and maximum contiguous read length in elements. |
| `_v`, `_n` | Data and element count: write copies them into the ring, read returns a pointer to available elements. |
| `_num_requested`, `_num_read` | Requested element count and actual available output count. |

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46219) — Copy object including all internal objects and state
- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L46220) — Create circular buffer object of a particular maximum storage length
- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L46221) — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46222) — Destroy cbuffer object, freeing all internal memory
- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L46223)
- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L46224)
- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L46225) — Get the maximum number of elements you may read at once
- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L46226) — Get the maximum number of elements the buffer can hold
- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L46227) — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L46228) — Print cbuffer object properties to stdout
- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L46229) — Write a single sample into the buffer
- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L46230) — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L46231) — Release _n samples from the buffer
- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46232)
- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L46233) — Get the number of elements currently in the buffer
- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L46234) — Get the number of available slots (max_size - size)
- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L46235) — Write a block of samples to the buffer
- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46236) — Copy object including all internal objects and state
- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L46237) — Create circular buffer object of a particular maximum storage length
- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L46238) — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46239) — Destroy cbuffer object, freeing all internal memory
- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L46240)
- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L46241)
- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L46242) — Get the maximum number of elements you may read at once
- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L46243) — Get the maximum number of elements the buffer can hold
- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L46244) — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L46245) — Print cbuffer object properties to stdout
- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L46246) — Write a single sample into the buffer
- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L46247) — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L46248) — Release _n samples from the buffer
- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46249)
- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L46250) — Get the number of elements currently in the buffer
- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L46251) — Get the number of available slots (max_size - size)
- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L46252) — Write a block of samples to the buffer


<a id="family-dsp-fdelay"></a>
### Fractional delay

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_nmax`, `_delay`, `_delta` | Maximum delay, selected delay and delay adjustment in samples. |
| `_m`, `_npfb` | Filter semi-length and number of phases used for fractional delay. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L46500) — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46501) — Copy a delay object including all internal objects and state
- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46502) — Create a delay object with a maximum offset and filter specification
- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46503) — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46504) — Destroy delay object and free all internal memory
- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46505) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46506) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L46507) — Get current delay from object (number of samples), ignoring nominal filter delay
- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L46508) — Get nominal filter delay (number of samples)
- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L46509) — Get maximum delay allowable by object (number of samples)
- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L46510) — Get number of filters in the polyphase filterbank
- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46511) — Print delay object internals
- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46512) — Push sample into filter object's internal buffer
- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46513) — Reset delay object internals
- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L46514) — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L46515) — Write a block of samples into filter object's internal buffer
- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L46516) — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46517) — Copy a delay object including all internal objects and state
- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46518) — Create a delay object with a maximum offset and filter specification
- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46519) — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46520) — Destroy delay object and free all internal memory
- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46521) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46522) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L46523) — Get current delay from object (number of samples), ignoring nominal filter delay
- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L46524) — Get nominal filter delay (number of samples)
- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L46525) — Get maximum delay allowable by object (number of samples)
- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L46526) — Get number of filters in the polyphase filterbank
- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46527) — Print delay object internals
- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46528) — Push sample into filter object's internal buffer
- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46529) — Reset delay object internals
- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L46530) — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L46531) — Write a block of samples into filter object's internal buffer


<a id="family-dsp-wdelay"></a>
### Delay lines

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_delay` | Delay measured in samples. |
| `_v` | Sample to append or destination for the delayed sample. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48403) — Copy object including all internal objects and state
- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L48404) — Create delay buffer object with a particular number of samples of delay
- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48405) — Destroy delay buffer object, freeing internal memory
- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L48406) — Print delay buffer object's state to stdout
- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L48407) — Push new sample into delay buffer object
- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L48408) — Read delayed sample at the head of the buffer and store it to the output pointer
- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L48409) — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48410) — Reset object's internal state
- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48411) — Copy object including all internal objects and state
- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L48412) — Create delay buffer object with a particular number of samples of delay
- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48413) — Destroy delay buffer object, freeing internal memory
- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L48414) — Print delay buffer object's state to stdout
- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L48415) — Push new sample into delay buffer object
- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L48416) — Read delayed sample at the head of the buffer and store it to the output pointer
- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L48417) — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48418) — Reset object's internal state


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
