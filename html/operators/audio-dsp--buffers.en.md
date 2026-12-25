# Buffers and delays

Buffers and delays — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

A circular buffer separates stream writes from reads. A sliding window retains recent samples, while a delay line returns them at a specified offset. Object size determines the available history.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio.dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5596)

  Copy object including all internal objects and state

  **Call shape [`cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5596):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_copy(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-95)

  Source: [liquid.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-913) · [LMX adapter: audio.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5590) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5590)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2a6e282033f8c7a1).

  <a id="reading-method-capi_2a6e282033f8c7a1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30835)

  Create circular buffer object of a particular maximum storage length

  **Call shape [`cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30835):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_create(input__max_size)
  ```

  **C implementation:** [cbuffer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-59)

  Source: [liquid.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-901) · [LMX adapter: audio.lm2:30829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30829) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:30829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30829)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8255bf0861e2800a).

  <a id="reading-method-capi_8255bf0861e2800a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30813)

  Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time

  **Call shape [`cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30813):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_create_max(input__max_size input__max_read)
  ```

  **C implementation:** [cbuffer.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-71)

  Source: [liquid.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-905) · [LMX adapter: audio.lm2:30805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30805) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:30805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b11b1844a8d2030).

  <a id="reading-method-capi_2b11b1844a8d2030"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5606)

  Destroy cbuffer object, freeing all internal memory

  **Call shape [`cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5606):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_destroy(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-114)

  Source: [liquid.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-916) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_628a8035a81beefe).

  <a id="reading-method-capi_628a8035a81beefe"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5612)

  Return flag indicating if the buffer is empty or not

  **Call shape [`cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5612):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_is_empty(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-164)

  Source: [liquid.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-937) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d0204d5777fb3a45).

  <a id="reading-method-capi_d0204d5777fb3a45"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5618)

  Return flag indicating if the buffer is full or not

  **Call shape [`cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5618):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_is_full(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-170)

  Source: [liquid.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-940) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e4e8920738c82012).

  <a id="reading-method-capi_e4e8920738c82012"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5640)

  Get the maximum number of elements you may read at once

  **Call shape [`cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5640):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_max_read(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-152)

  Source: [liquid.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-931) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5634) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5634)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f90305b1aab4716).

  <a id="reading-method-capi_1f90305b1aab4716"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5646)

  Get the maximum number of elements the buffer can hold

  **Call shape [`cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5646):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_max_size(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-145)

  Source: [liquid.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-928) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5634) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5634)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a67cb9047bf79447).

  <a id="reading-method-capi_a67cb9047bf79447"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10507)

  Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v

  **Call shape [`cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10507):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_pop(input__q input__v)
  ```

  **C implementation:** [cbuffer.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-230)

  Source: [liquid.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-957) · [LMX adapter: audio.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10499) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10499)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d77e0cd99c35de6e).

  <a id="reading-method-capi_d77e0cd99c35de6e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L5624)

  Print cbuffer object properties to stdout

  **Call shape [`cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L5624):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_print(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-122)

  Source: [liquid.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-919) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02bbb342ee0afb76).

  <a id="reading-method-capi_02bbb342ee0afb76"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L10494)

  Write a single sample into the buffer

  **Call shape [`cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L10494):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_push(input__q input__v)
  ```

  **C implementation:** [cbuffer.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-178)

  Source: [liquid.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-943) · [LMX adapter: audio.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10486) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10486)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db2a08d8b75b9abf).

  <a id="reading-method-capi_db2a08d8b75b9abf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L10553)

  Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object

  **Call shape [`cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L10553):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_read(input__q input__num_requested input__v input__num_read)
  ```

  **C implementation:** [cbuffer.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-255)

  Source: [liquid.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-964) · [LMX adapter: audio.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10540) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10540)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_188dad38f27b212f).

  <a id="reading-method-capi_188dad38f27b212f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L10535)

  Release _n samples from the buffer

  **Call shape [`cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L10535):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_release(input__q input__n)
  ```

  **C implementation:** [cbuffer.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-279)

  Source: [liquid.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-976) · [LMX adapter: audio.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10527) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10527)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6eec88032bbb1e13).

  <a id="reading-method-capi_6eec88032bbb1e13"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5630)

  Clear internal buffer

  **Call shape [`cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5630):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_reset(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-130)

  Source: [liquid.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-922) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dcd280480883817f).

  <a id="reading-method-capi_dcd280480883817f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L5652)

  Get the number of elements currently in the buffer

  **Call shape [`cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L5652):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_size(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-139)

  Source: [liquid.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-925) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5634) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5634)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3d401664772f1f1).

  <a id="reading-method-capi_d3d401664772f1f1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5658)

  Get the number of available slots (max_size - size)

  **Call shape [`cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5658):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_space_available(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-158)

  Source: [liquid.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-934) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5634) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5634)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_379f59a12c49c07f).

  <a id="reading-method-capi_379f59a12c49c07f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L10522)

  Write a block of samples to the buffer

  **Call shape [`cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L10522):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_write(input__q input__v input__n)
  ```

  **C implementation:** [cbuffer.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-201)

  Source: [liquid.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-949) · [LMX adapter: audio.lm2:10512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10512) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10512)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cedeb821ab3a0f84).

  <a id="reading-method-capi_cedeb821ab3a0f84"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5669)

  Copy object including all internal objects and state

  **Call shape [`cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5669):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_copy(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-95)

  Source: [liquid.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-913) · [LMX adapter: audio.lm2:5663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5663) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5663)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90800434b2b57cd5).

  <a id="reading-method-capi_90800434b2b57cd5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30845)

  Create circular buffer object of a particular maximum storage length

  **Call shape [`cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30845):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_create(input__max_size)
  ```

  **C implementation:** [cbuffer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-59)

  Source: [liquid.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-901) · [LMX adapter: audio.lm2:30839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30839) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:30839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da09f298810cda04).

  <a id="reading-method-capi_da09f298810cda04"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30825)

  Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time

  **Call shape [`cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30825):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_create_max(input__max_size input__max_read)
  ```

  **C implementation:** [cbuffer.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-71)

  Source: [liquid.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-905) · [LMX adapter: audio.lm2:30817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30817) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:30817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fecbbde441e6261e).

  <a id="reading-method-capi_fecbbde441e6261e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5679)

  Destroy cbuffer object, freeing all internal memory

  **Call shape [`cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5679):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_destroy(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-114)

  Source: [liquid.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-916) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b3fbbe64a1b778b3).

  <a id="reading-method-capi_b3fbbe64a1b778b3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5685)

  Return flag indicating if the buffer is empty or not

  **Call shape [`cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5685):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_is_empty(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-164)

  Source: [liquid.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-937) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f6298fe374db60c0).

  <a id="reading-method-capi_f6298fe374db60c0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5691)

  Return flag indicating if the buffer is full or not

  **Call shape [`cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5691):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_is_full(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-170)

  Source: [liquid.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-940) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3610c56140dfc24e).

  <a id="reading-method-capi_3610c56140dfc24e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5713)

  Get the maximum number of elements you may read at once

  **Call shape [`cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5713):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_max_read(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-152)

  Source: [liquid.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-931) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5707) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5707)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_120c67f94a4437c6).

  <a id="reading-method-capi_120c67f94a4437c6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5719)

  Get the maximum number of elements the buffer can hold

  **Call shape [`cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5719):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_max_size(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-145)

  Source: [liquid.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-928) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5707) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5707)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad107cc97fcffc2a).

  <a id="reading-method-capi_ad107cc97fcffc2a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10579)

  Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v

  **Call shape [`cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10579):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_pop(input__q input__v)
  ```

  **C implementation:** [cbuffer.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-230)

  Source: [liquid.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-957) · [LMX adapter: audio.lm2:10571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10571) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5299eb97983cc30).

  <a id="reading-method-capi_a5299eb97983cc30"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L5697)

  Print cbuffer object properties to stdout

  **Call shape [`cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L5697):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_print(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-122)

  Source: [liquid.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-919) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8516436bc05db3fa).

  <a id="reading-method-capi_8516436bc05db3fa"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L10566)

  Write a single sample into the buffer

  **Call shape [`cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L10566):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_push(input__q input__v)
  ```

  **C implementation:** [cbuffer.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-178)

  Source: [liquid.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-943) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3879c0752d35272).

  <a id="reading-method-capi_a3879c0752d35272"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L10625)

  Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object

  **Call shape [`cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L10625):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_read(input__q input__num_requested input__v input__num_read)
  ```

  **C implementation:** [cbuffer.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-255)

  Source: [liquid.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-964) · [LMX adapter: audio.lm2:10612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10612) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10612)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12e696a17d98cc49).

  <a id="reading-method-capi_12e696a17d98cc49"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L10607)

  Release _n samples from the buffer

  **Call shape [`cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L10607):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_release(input__q input__n)
  ```

  **C implementation:** [cbuffer.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-279)

  Source: [liquid.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-976) · [LMX adapter: audio.lm2:10599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10599) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10599)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a239bbd9c2e33e2a).

  <a id="reading-method-capi_a239bbd9c2e33e2a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5703)

  Clear internal buffer

  **Call shape [`cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5703):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_reset(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-130)

  Source: [liquid.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-922) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ddd878fd940f3cb).

  <a id="reading-method-capi_6ddd878fd940f3cb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L5725)

  Get the number of elements currently in the buffer

  **Call shape [`cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L5725):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_size(input__q)
  ```

  <a id="worked-capi_a17d209e9a48d225"></a>
  **LMX example · `cbufferf_size`**

  Compare the result of `cbufferf_size` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\cbufferf_size(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [cbuffer.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-139)

  Source: [liquid.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-925) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5707) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5707)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a17d209e9a48d225).

  <a id="reading-method-capi_a17d209e9a48d225"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5731)

  Get the number of available slots (max_size - size)

  **Call shape [`cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5731):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_space_available(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-158)

  Source: [liquid.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-934) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5707) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5707)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff4bda4d279bdfd9).

  <a id="reading-method-capi_ff4bda4d279bdfd9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L10594)

  Write a block of samples to the buffer

  **Call shape [`cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L10594):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_write(input__q input__v input__n)
  ```

  **C implementation:** [cbuffer.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-201)

  Source: [liquid.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-949) · [LMX adapter: audio.lm2:10584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10584) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10584)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ced643a251dc0cb).

  <a id="reading-method-capi_7ced643a251dc0cb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-fdelay"></a>
### Fractional delay

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_nmax`, `_delay`, `_delta` | Maximum delay, selected delay and delay adjustment in samples. |
| `_m`, `_npfb` | Filter semi-length and number of phases used for fractional delay. |

- [`audio.dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L11935)

  Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay

  **Call shape [`fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L11935):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_adjust_delay(input__q input__delta)
  ```

  **C implementation:** [fdelay.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-172)

  Source: [liquid.h:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3526) · [LMX adapter: audio.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11926) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11926)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ac5b598a81cbfed).

  <a id="reading-method-capi_5ac5b598a81cbfed"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6659)

  Copy a delay object including all internal objects and state

  **Call shape [`fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6659):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_copy(input__q_orig)
  ```

  **C implementation:** [fdelay.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-86)

  Source: [liquid.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3505) · [LMX adapter: audio.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6652) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6652)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fab8391c2151bc4d).

  <a id="reading-method-capi_fab8391c2151bc4d"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31070)

  Create a delay object with a maximum offset and filter specification

  **Call shape [`fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31070):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_create(input__nmax input__m input__npfb)
  ```

  **C implementation:** [fdelay.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-47)

  Source: [liquid.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3492) · [LMX adapter: audio.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31062) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f51c24385c68574b).

  <a id="reading-method-capi_f51c24385c68574b"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31092)

  Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)

  **Call shape [`fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31092):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_create_default(input__nmax)
  ```

  **C implementation:** [fdelay.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-80)

  Source: [liquid.h:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3500) · [LMX adapter: audio.lm2:31086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31086) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:31086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31086)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8a6acf20e95ca0f).

  <a id="reading-method-capi_c8a6acf20e95ca0f"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6681)

  Destroy delay object and free all internal memory

  **Call shape [`fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6681):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_destroy(input__q)
  ```

  **C implementation:** [fdelay.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-103)

  Source: [liquid.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3508) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6674) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f102d26f05bf7e5e).

  <a id="reading-method-capi_f102d26f05bf7e5e"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11961)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11961):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_execute(input__q input__y)
  ```

  **C implementation:** [fdelay.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-230)

  Source: [liquid.h:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3553) · [LMX adapter: audio.lm2:11953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11953) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11953)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_486487877a80f9ff).

  <a id="reading-method-capi_486487877a80f9ff"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11994)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11994):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [fdelay.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-243)

  Source: [liquid.h:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3560) · [LMX adapter: audio.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11981) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11981)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f951f40d1964f98f).

  <a id="reading-method-capi_f951f40d1964f98f"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6670)

  Get current delay from object (number of samples), ignoring nominal filter delay

  **Call shape [`fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6670):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_get_delay(input__q)
  ```

  **C implementation:** [fdelay.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-131)

  Source: [liquid.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3517) · [LMX adapter: audio.lm2:6663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6663) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6663)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f03f1bca5ec48ec5).

  <a id="reading-method-capi_f03f1bca5ec48ec5"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6706)

  Get nominal filter delay (number of samples)

  **Call shape [`fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6706):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_get_m(input__q)
  ```

  <a id="worked-capi_d75c3b8ef9f52252"></a>
  **LMX example · `fdelay_crcf_get_m`**

  Compare the result of `fdelay_crcf_get_m` with a reference value `expected` of the same type.

  ```lm2
  observed :uint audio.dsp\liquid_dsp\fdelay_crcf_get_m(_q)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [fdelay.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-182)

  Source: [liquid.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3533) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6699) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d75c3b8ef9f52252).

  <a id="reading-method-capi_d75c3b8ef9f52252"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6713)

  Get maximum delay allowable by object (number of samples)

  **Call shape [`fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6713):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_get_nmax(input__q)
  ```

  **C implementation:** [fdelay.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-177)

  Source: [liquid.h:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3530) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6699) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_17b2035bf7e3eba8).

  <a id="reading-method-capi_17b2035bf7e3eba8"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6720)

  Get number of filters in the polyphase filterbank

  **Call shape [`fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6720):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_get_npfb(input__q)
  ```

  **C implementation:** [fdelay.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-187)

  Source: [liquid.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3536) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6699) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1466dbacfaa85e2).

  <a id="reading-method-capi_d1466dbacfaa85e2"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6688)

  Print delay object internals

  **Call shape [`fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6688):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_print(input__q)
  ```

  **C implementation:** [fdelay.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-123)

  Source: [liquid.h:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3514) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6674) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8408300a7dd4c1e).

  <a id="reading-method-capi_b8408300a7dd4c1e"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L11948)

  Push sample into filter object's internal buffer

  **Call shape [`fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L11948):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_push(input__q input__x)
  ```

  **C implementation:** [fdelay.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-195)

  Source: [liquid.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3539) · [LMX adapter: audio.lm2:11940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11940) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11940)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c63465deb3518544).

  <a id="reading-method-capi_c63465deb3518544"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6695)

  Reset delay object internals

  **Call shape [`fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6695):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_reset(input__q)
  ```

  **C implementation:** [fdelay.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-112)

  Source: [liquid.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3511) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6674) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93bcc30acd3f7630).

  <a id="reading-method-capi_93bcc30acd3f7630"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L11922)

  Set the absolute delay in object (number of samples), ignoring nominal filter delay.

  **Call shape [`fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L11922):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_set_delay(input__q input__delay)
  ```

  **C implementation:** [fdelay.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-136)

  Source: [liquid.h:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3521) · [LMX adapter: audio.lm2:11913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11913) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11913)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d835e6015a1e17db).

  <a id="reading-method-capi_d835e6015a1e17db"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L11976)

  Write a block of samples into filter object's internal buffer

  **Call shape [`fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L11976):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_write(input__q input__x input__n)
  ```

  **C implementation:** [fdelay.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-213)

  Source: [liquid.h:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3545) · [LMX adapter: audio.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11966) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_def0fe862d65d56f).

  <a id="reading-method-capi_def0fe862d65d56f"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L12021)

  Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay

  **Call shape [`fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L12021):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_adjust_delay(input__q input__delta)
  ```

  **C implementation:** [fdelay.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-172)

  Source: [liquid.h:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3526) · [LMX adapter: audio.lm2:12012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12012) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_906e61a0e3127316).

  <a id="reading-method-capi_906e61a0e3127316"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6732)

  Copy a delay object including all internal objects and state

  **Call shape [`fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6732):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_copy(input__q_orig)
  ```

  **C implementation:** [fdelay.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-86)

  Source: [liquid.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3505) · [LMX adapter: audio.lm2:6725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6725) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6725)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e4f8f5f55d1e8df).

  <a id="reading-method-capi_1e4f8f5f55d1e8df"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L31082)

  Create a delay object with a maximum offset and filter specification

  **Call shape [`fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L31082):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_create(input__nmax input__m input__npfb)
  ```

  **C implementation:** [fdelay.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-47)

  Source: [liquid.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3492) · [LMX adapter: audio.lm2:31074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31074) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:31074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31074)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38cd6e91c0003ceb).

  <a id="reading-method-capi_38cd6e91c0003ceb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31102)

  Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)

  **Call shape [`fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31102):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_create_default(input__nmax)
  ```

  **C implementation:** [fdelay.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-80)

  Source: [liquid.h:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3500) · [LMX adapter: audio.lm2:31096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31096) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:31096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0ead471d42df2a3).

  <a id="reading-method-capi_f0ead471d42df2a3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6754)

  Destroy delay object and free all internal memory

  **Call shape [`fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6754):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_destroy(input__q)
  ```

  **C implementation:** [fdelay.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-103)

  Source: [liquid.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3508) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6747) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd4b689030d9c3a3).

  <a id="reading-method-capi_dd4b689030d9c3a3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12046)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12046):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [fdelay.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-230)

  Source: [liquid.h:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3553) · [LMX adapter: audio.lm2:12038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12038) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12038)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67baa26218bf9e7b).

  <a id="reading-method-capi_67baa26218bf9e7b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12079)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12079):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [fdelay.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-243)

  Source: [liquid.h:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3560) · [LMX adapter: audio.lm2:12066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12066) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12066)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f02c330f3d9b44c).

  <a id="reading-method-capi_1f02c330f3d9b44c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6743)

  Get current delay from object (number of samples), ignoring nominal filter delay

  **Call shape [`fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6743):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_get_delay(input__q)
  ```

  **C implementation:** [fdelay.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-131)

  Source: [liquid.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3517) · [LMX adapter: audio.lm2:6736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6736) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6736)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfbd77acb62a6490).

  <a id="reading-method-capi_dfbd77acb62a6490"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6779)

  Get nominal filter delay (number of samples)

  **Call shape [`fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6779):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_get_m(input__q)
  ```

  **C implementation:** [fdelay.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-182)

  Source: [liquid.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3533) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6772) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a1600dbb7f89d14).

  <a id="reading-method-capi_0a1600dbb7f89d14"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6786)

  Get maximum delay allowable by object (number of samples)

  **Call shape [`fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6786):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_get_nmax(input__q)
  ```

  **C implementation:** [fdelay.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-177)

  Source: [liquid.h:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3530) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6772) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5d3a19400269ecc).

  <a id="reading-method-capi_f5d3a19400269ecc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6793)

  Get number of filters in the polyphase filterbank

  **Call shape [`fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6793):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_get_npfb(input__q)
  ```

  **C implementation:** [fdelay.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-187)

  Source: [liquid.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3536) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6772) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb3586be56b16ba8).

  <a id="reading-method-capi_cb3586be56b16ba8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6761)

  Print delay object internals

  **Call shape [`fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6761):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_print(input__q)
  ```

  **C implementation:** [fdelay.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-123)

  Source: [liquid.h:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3514) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6747) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75a9aecb875ebba8).

  <a id="reading-method-capi_75a9aecb875ebba8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12033)

  Push sample into filter object's internal buffer

  **Call shape [`fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12033):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_push(input__q input__x)
  ```

  **C implementation:** [fdelay.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-195)

  Source: [liquid.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3539) · [LMX adapter: audio.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12025) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12025)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dc2ed487f7690db).

  <a id="reading-method-capi_2dc2ed487f7690db"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6768)

  Reset delay object internals

  **Call shape [`fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6768):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_reset(input__q)
  ```

  **C implementation:** [fdelay.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-112)

  Source: [liquid.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3511) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6747) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63900a02301f40f2).

  <a id="reading-method-capi_63900a02301f40f2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12008)

  Set the absolute delay in object (number of samples), ignoring nominal filter delay.

  **Call shape [`fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12008):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_set_delay(input__q input__delay)
  ```

  **C implementation:** [fdelay.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-136)

  Source: [liquid.h:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3521) · [LMX adapter: audio.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11999) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9aa3603e2c5e677).

  <a id="reading-method-capi_b9aa3603e2c5e677"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L12061)

  Write a block of samples into filter object's internal buffer

  **Call shape [`fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L12061):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [fdelay.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-213)

  Source: [liquid.h:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3545) · [LMX adapter: audio.lm2:12051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12051) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12051)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_019149f6a123761f).

  <a id="reading-method-capi_019149f6a123761f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-wdelay"></a>
### Delay lines

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_delay` | Delay measured in samples. |
| `_v` | Sample to append or destination for the delayed sample. |

- [`audio.dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31430)

  Copy object including all internal objects and state

  **Call shape [`wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31430):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_copy(input__q)
  ```

  **C implementation:** [wdelay.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-87)

  Source: [liquid.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1100) · [LMX adapter: audio.lm2:31424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31424) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31424)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7aa33eba06c1ebc).

  <a id="reading-method-capi_f7aa33eba06c1ebc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L30440)

  Create delay buffer object with a particular number of samples of delay

  **Call shape [`wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L30440):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_create(input__delay)
  ```

  **C implementation:** [wdelay.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-40)

  Source: [liquid.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1095) · [LMX adapter: audio.lm2:30434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30434) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:30434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1c8cf3e32738713).

  <a id="reading-method-capi_a1c8cf3e32738713"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31440)

  Destroy delay buffer object, freeing internal memory

  **Call shape [`wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31440):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_destroy(input__q)
  ```

  **C implementation:** [wdelay.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-106)

  Source: [liquid.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1110) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31434) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24b9f6abbff6764d).

  <a id="reading-method-capi_24b9f6abbff6764d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L31446)

  Print delay buffer object's state to stdout

  **Call shape [`wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L31446):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_print(input__q)
  ```

  **C implementation:** [wdelay.proto.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-117)

  Source: [liquid.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1113) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31434) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e83d650f9bba56c9).

  <a id="reading-method-capi_e83d650f9bba56c9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L26447)

  Push new sample into delay buffer object

  **Call shape [`wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L26447):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_push(input__q input__v)
  ```

  **C implementation:** [wdelay.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-145)

  Source: [liquid.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1126) · [LMX adapter: audio.lm2:26439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26439) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26439)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_685cc2201c76eb31).

  <a id="reading-method-capi_685cc2201c76eb31"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L26460)

  Read delayed sample at the head of the buffer and store it to the output pointer

  **Call shape [`wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L26460):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_read(input__q input__v)
  ```

  **C implementation:** [wdelay.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-134)

  Source: [liquid.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1119) · [LMX adapter: audio.lm2:26452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26452) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26452)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40a656aca3639013).

  <a id="reading-method-capi_40a656aca3639013"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26473)

  Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object

  **Call shape [`wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26473):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_recreate(input__q input__delay)
  ```

  **C implementation:** [wdelay.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-61)

  Source: [liquid.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1103) · [LMX adapter: audio.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26465) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26465)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f92b5f2df3e96359).

  <a id="reading-method-capi_f92b5f2df3e96359"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31452)

  Reset object's internal state

  **Call shape [`wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31452):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_reset(input__q)
  ```

  **C implementation:** [wdelay.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-124)

  Source: [liquid.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1116) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31434) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5f158aa41e2e271).

  <a id="reading-method-capi_d5f158aa41e2e271"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31463)

  Copy object including all internal objects and state

  **Call shape [`wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31463):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_copy(input__q)
  ```

  <a id="worked-capi_c22740442f4b9d11"></a>
  **LMX example · `wdelayf_copy`**

  Collect the inputs of `wdelayf_copy` in one method description.

  ```lm2
  ReadWdelayfCopy:
      _q :audio.dsp\liquid_dsp\wdelayf
      return: audio.dsp\liquid_dsp\wdelayf
      run:
          return: audio.dsp\liquid_dsp\wdelayf_copy(_q)
  ```

  Calling `run` yields a `wdelayf` value that another method of the same input type can receive.

  **C implementation:** [wdelay.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-87)

  Source: [liquid.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1100) · [LMX adapter: audio.lm2:31457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31457) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31457)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c22740442f4b9d11).

  <a id="reading-method-capi_c22740442f4b9d11"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L30450)

  Create delay buffer object with a particular number of samples of delay

  **Call shape [`wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L30450):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_create(input__delay)
  ```

  **C implementation:** [wdelay.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-40)

  Source: [liquid.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1095) · [LMX adapter: audio.lm2:30444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30444) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:30444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30444)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8ed0d0658420081).

  <a id="reading-method-capi_c8ed0d0658420081"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31473)

  Destroy delay buffer object, freeing internal memory

  **Call shape [`wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31473):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_destroy(input__q)
  ```

  **C implementation:** [wdelay.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-106)

  Source: [liquid.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1110) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31467) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31467)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6367d750c983815d).

  <a id="reading-method-capi_6367d750c983815d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L31479)

  Print delay buffer object's state to stdout

  **Call shape [`wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L31479):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_print(input__q)
  ```

  **C implementation:** [wdelay.proto.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-117)

  Source: [liquid.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1113) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31467) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31467)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5cdff32b94457a17).

  <a id="reading-method-capi_5cdff32b94457a17"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L26486)

  Push new sample into delay buffer object

  **Call shape [`wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L26486):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_push(input__q input__v)
  ```

  **C implementation:** [wdelay.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-145)

  Source: [liquid.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1126) · [LMX adapter: audio.lm2:26478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26478) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26478)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0054c82a72042ecc).

  <a id="reading-method-capi_0054c82a72042ecc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L26499)

  Read delayed sample at the head of the buffer and store it to the output pointer

  **Call shape [`wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L26499):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_read(input__q input__v)
  ```

  **C implementation:** [wdelay.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-134)

  Source: [liquid.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1119) · [LMX adapter: audio.lm2:26491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26491) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26491)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ba5fcd6ffc256c3).

  <a id="reading-method-capi_8ba5fcd6ffc256c3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26512)

  Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object

  **Call shape [`wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26512):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_recreate(input__q input__delay)
  ```

  **C implementation:** [wdelay.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-61)

  Source: [liquid.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1103) · [LMX adapter: audio.lm2:26504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26504) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26504)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a268efebe1e21128).

  <a id="reading-method-capi_a268efebe1e21128"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31485)

  Reset object's internal state

  **Call shape [`wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31485):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_reset(input__q)
  ```

  **C implementation:** [wdelay.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-124)

  Source: [liquid.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1116) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31467) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31467)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04346e2153b38eba).

  <a id="reading-method-capi_04346e2153b38eba"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
