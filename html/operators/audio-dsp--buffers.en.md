# Buffers and delays

Buffers and delays — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-buffers"></a>
## Buffers and delays

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L607) — Copy object including all internal objects and state
- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L608) — Create circular buffer object of a particular maximum storage length
- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L609) — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L610) — Destroy cbuffer object, freeing all internal memory
- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L611)
- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L612)
- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L613) — Get the maximum number of elements you may read at once
- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L614) — Get the maximum number of elements the buffer can hold
- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L615) — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L616) — Print cbuffer object properties to stdout
- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L617) — Write a single sample into the buffer
- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L618) — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L619) — Release _n samples from the buffer
- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L620)
- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L621) — Get the number of elements currently in the buffer
- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L622) — Get the number of available slots (max_size - size)
- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L623) — Write a block of samples to the buffer
- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L624) — Copy object including all internal objects and state
- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L625) — Create circular buffer object of a particular maximum storage length
- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L626) — Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time
- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L627) — Destroy cbuffer object, freeing all internal memory
- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L628)
- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L629)
- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L630) — Get the maximum number of elements you may read at once
- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L631) — Get the maximum number of elements the buffer can hold
- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L632) — Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v
- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L633) — Print cbuffer object properties to stdout
- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L634) — Write a single sample into the buffer
- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L635) — Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object
- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L636) — Release _n samples from the buffer
- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L637)
- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L638) — Get the number of elements currently in the buffer
- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L639) — Get the number of available slots (max_size - size)
- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L640) — Write a block of samples to the buffer
- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L888) — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L889) — Copy a delay object including all internal objects and state
- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L890) — Create a delay object with a maximum offset and filter specification
- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L891) — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L892) — Destroy delay object and free all internal memory
- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L893) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L894) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L895) — Get current delay from object (number of samples), ignoring nominal filter delay
- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L896) — Get nominal filter delay (number of samples)
- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L897) — Get maximum delay allowable by object (number of samples)
- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L898) — Get number of filters in the polyphase filterbank
- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L899) — Print delay object internals
- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L900) — Push sample into filter object's internal buffer
- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L901) — Reset delay object internals
- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L902) — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L903) — Write a block of samples into filter object's internal buffer
- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L904) — Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay
- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L905) — Copy a delay object including all internal objects and state
- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L906) — Create a delay object with a maximum offset and filter specification
- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L907) — Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)
- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L908) — Destroy delay object and free all internal memory
- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L909) — Execute vector dot product on the filter's internal buffer and coefficients
- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L910) — Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)
- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L911) — Get current delay from object (number of samples), ignoring nominal filter delay
- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L912) — Get nominal filter delay (number of samples)
- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L913) — Get maximum delay allowable by object (number of samples)
- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L914) — Get number of filters in the polyphase filterbank
- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L915) — Print delay object internals
- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L916) — Push sample into filter object's internal buffer
- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L917) — Reset delay object internals
- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L918) — Set the absolute delay in object (number of samples), ignoring nominal filter delay.
- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L919) — Write a block of samples into filter object's internal buffer
- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2817) — Copy object including all internal objects and state
- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2818) — Create delay buffer object with a particular number of samples of delay
- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2819) — Destroy delay buffer object, freeing internal memory
- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2820) — Print delay buffer object's state to stdout
- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2821) — Push new sample into delay buffer object
- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2822) — Read delayed sample at the head of the buffer and store it to the output pointer
- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2823) — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2824) — Reset object's internal state
- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2825) — Copy object including all internal objects and state
- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2826) — Create delay buffer object with a particular number of samples of delay
- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2827) — Destroy delay buffer object, freeing internal memory
- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2828) — Print delay buffer object's state to stdout
- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2829) — Push new sample into delay buffer object
- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2830) — Read delayed sample at the head of the buffer and store it to the output pointer
- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2831) — Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object
- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2832) — Reset object's internal state

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
