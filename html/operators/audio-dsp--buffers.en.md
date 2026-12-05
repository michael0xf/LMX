# Buffers and delays

Buffers and delays — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A circular buffer separates stream writes from reads. A sliding window retains recent samples, while a delay line returns them at a specified offset. Object size determines the available history.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4636) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15684) — Copy object including all internal objects and state
- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L20655) — Create circular buffer object of a particular maximum storage length
- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L20671) — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15689) — Destroy cbuffer object, freeing all internal memory
- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L15694)
- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L15699)
- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L15704) — Get the maximum number of elements you may read at once
- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L15709) — Get the maximum number of elements the buffer can hold
- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L9105) — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L15714) — Print cbuffer object properties to stdout
- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L19802) — Write a single sample into the buffer
- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L10570) — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L10212) — Release _n samples from the buffer
- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15719)
- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L15724) — Get the number of elements currently in the buffer
- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L15729) — Get the number of available slots (max_size - size)
- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L9874) — Write a block of samples to the buffer
- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L15734) — Copy object including all internal objects and state
- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L20660) — Create circular buffer object of a particular maximum storage length
- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L20676) — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L15739) — Destroy cbuffer object, freeing all internal memory
- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L15744)
- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L15749)
- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L15754) — Get the maximum number of elements you may read at once
- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L15759) — Get the maximum number of elements the buffer can hold
- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L8120) — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L15764) — Print cbuffer object properties to stdout
- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L6442) — Write a single sample into the buffer
- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L10437) — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L10217) — Release _n samples from the buffer
- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L15769)
- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L15774) — Get the number of elements currently in the buffer
- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L15779) — Get the number of available slots (max_size - size)
- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L8871) — Write a block of samples to the buffer


<a id="family-dsp-fdelay"></a>
### Fractional delay

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_nmax`, `_delay`, `_delta` | Maximum delay, selected delay and delay adjustment in samples. |
| `_m`, `_npfb` | Filter semi-length and number of phases used for fractional delay. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L5805) — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19913) — Copy a delay object including all internal objects and state
- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20830) — Create a delay object with a maximum offset and filter specification
- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20813) — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16239) — Destroy delay object and free all internal memory
- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9194) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9286) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L16244) — Get current delay from object (number of samples), ignoring nominal filter delay
- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L16249) — Get nominal filter delay (number of samples)
- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L16254) — Get maximum delay allowable by object (number of samples)
- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L16259) — Get number of filters in the polyphase filterbank
- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L16264) — Print delay object internals
- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L19848) — Push sample into filter object's internal buffer
- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16269) — Reset delay object internals
- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L5789) — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L9926) — Write a block of samples into filter object's internal buffer
- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L5810) — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19918) — Copy a delay object including all internal objects and state
- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20835) — Create a delay object with a maximum offset and filter specification
- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L20818) — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L16274) — Destroy delay object and free all internal memory
- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L8172) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L8685) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L16279) — Get current delay from object (number of samples), ignoring nominal filter delay
- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L16284) — Get nominal filter delay (number of samples)
- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L16289) — Get maximum delay allowable by object (number of samples)
- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L16294) — Get number of filters in the polyphase filterbank
- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L16299) — Print delay object internals
- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L6494) — Push sample into filter object's internal buffer
- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L16304) — Reset delay object internals
- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L5794) — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L8928) — Write a block of samples into filter object's internal buffer


<a id="family-dsp-wdelay"></a>
### Delay lines

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_delay` | Delay measured in samples. |
| `_v` | Sample to append or destination for the delayed sample. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19574) — Copy object including all internal objects and state
- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L20389) — Create delay buffer object with a particular number of samples of delay
- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19579) — Destroy delay buffer object, freeing internal memory
- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L19584) — Print delay buffer object's state to stdout
- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L19807) — Push new sample into delay buffer object
- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L9110) — Read delayed sample at the head of the buffer and store it to the output pointer
- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10123) — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19589) — Reset object's internal state
- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L19594) — Copy object including all internal objects and state
- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L20394) — Create delay buffer object with a particular number of samples of delay
- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L19599) — Destroy delay buffer object, freeing internal memory
- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L19604) — Print delay buffer object's state to stdout
- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L6447) — Push new sample into delay buffer object
- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L8125) — Read delayed sample at the head of the buffer and store it to the output pointer
- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L10128) — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L19609) — Reset object's internal state


[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
