# Buffers and delays

Buffers and delays — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A circular buffer separates stream writes from reads. A sliding window retains recent samples, while a delay line returns them at a specified offset. Object size determines the available history.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23678) — Copy object including all internal objects and state
- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23690) — Create circular buffer object of a particular maximum storage length
- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23702) — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23715) — Destroy cbuffer object, freeing all internal memory
- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23727)
- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23739)
- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23751) — Get the maximum number of elements you may read at once
- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23763) — Get the maximum number of elements the buffer can hold
- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23775) — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23788) — Print cbuffer object properties to stdout
- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23800) — Write a single sample into the buffer
- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23813) — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23828) — Release _n samples from the buffer
- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23841)
- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23853) — Get the number of elements currently in the buffer
- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23865) — Get the number of available slots (max_size - size)
- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23877) — Write a block of samples to the buffer
- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23891) — Copy object including all internal objects and state
- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23903) — Create circular buffer object of a particular maximum storage length
- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23915) — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23928) — Destroy cbuffer object, freeing all internal memory
- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23940)
- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23952)
- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23964) — Get the maximum number of elements you may read at once
- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23976) — Get the maximum number of elements the buffer can hold
- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23988) — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24001) — Print cbuffer object properties to stdout
- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24013) — Write a single sample into the buffer
- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24026) — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24041) — Release _n samples from the buffer
- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24054)
- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24066) — Get the number of elements currently in the buffer
- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24078) — Get the number of available slots (max_size - size)
- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24090) — Write a block of samples to the buffer


<a id="family-dsp-fdelay"></a>
### Fractional delay

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_nmax`, `_delay`, `_delta` | Maximum delay, selected delay and delay adjustment in samples. |
| `_m`, `_npfb` | Filter semi-length and number of phases used for fractional delay. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27321) — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27334) — Copy a delay object including all internal objects and state
- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27346) — Create a delay object with a maximum offset and filter specification
- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27360) — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27372) — Destroy delay object and free all internal memory
- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27384) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27397) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27412) — Get current delay from object (number of samples), ignoring nominal filter delay
- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27424) — Get nominal filter delay (number of samples)
- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27436) — Get maximum delay allowable by object (number of samples)
- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27448) — Get number of filters in the polyphase filterbank
- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27460) — Print delay object internals
- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27472) — Push sample into filter object's internal buffer
- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27485) — Reset delay object internals
- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27497) — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27510) — Write a block of samples into filter object's internal buffer
- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27524) — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27537) — Copy a delay object including all internal objects and state
- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27549) — Create a delay object with a maximum offset and filter specification
- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27563) — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27575) — Destroy delay object and free all internal memory
- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27587) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27600) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27615) — Get current delay from object (number of samples), ignoring nominal filter delay
- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27627) — Get nominal filter delay (number of samples)
- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27639) — Get maximum delay allowable by object (number of samples)
- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27651) — Get number of filters in the polyphase filterbank
- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27663) — Print delay object internals
- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27675) — Push sample into filter object's internal buffer
- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27688) — Reset delay object internals
- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27700) — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27713) — Write a block of samples into filter object's internal buffer


<a id="family-dsp-wdelay"></a>
### Delay lines

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_delay` | Delay measured in samples. |
| `_v` | Sample to append or destination for the delayed sample. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52618) — Copy object including all internal objects and state
- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52630) — Create delay buffer object with a particular number of samples of delay
- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52642) — Destroy delay buffer object, freeing internal memory
- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52654) — Print delay buffer object's state to stdout
- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52666) — Push new sample into delay buffer object
- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52679) — Read delayed sample at the head of the buffer and store it to the output pointer
- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52692) — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52705) — Reset object's internal state
- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52717) — Copy object including all internal objects and state
- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52729) — Create delay buffer object with a particular number of samples of delay
- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52741) — Destroy delay buffer object, freeing internal memory
- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52753) — Print delay buffer object's state to stdout
- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52765) — Push new sample into delay buffer object
- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52778) — Read delayed sample at the head of the buffer and store it to the output pointer
- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52791) — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52804) — Reset object's internal state


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
