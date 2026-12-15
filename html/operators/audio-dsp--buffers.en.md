# Buffers and delays

Buffers and delays — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A circular buffer separates stream writes from reads. A sliding window retains recent samples, while a delay line returns them at a specified offset. Object size determines the available history.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4720) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5597)

  Copy object including all internal objects and state

  **Call shape [`cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5597):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_copy(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-95)

  Source: [liquid.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-913) · [LMX adapter: audio.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5591) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5591)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2a6e282033f8c7a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5591)

- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30836)

  Create circular buffer object of a particular maximum storage length

  **Call shape [`cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30836):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_create(input__max_size)
  ```

  **C implementation:** [cbuffer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-59)

  Source: [liquid.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-901) · [LMX adapter: audio.lm2:30830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30830) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:30830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30830)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8255bf0861e2800a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:30830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30830)

- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30814)

  Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time

  **Call shape [`cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30814):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_create_max(input__max_size input__max_read)
  ```

  **C implementation:** [cbuffer.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-71)

  Source: [liquid.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-905) · [LMX adapter: audio.lm2:30806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30806) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:30806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30806)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b11b1844a8d2030).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_create_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:30806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30806)

- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5607)

  Destroy cbuffer object, freeing all internal memory

  **Call shape [`cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5607):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_destroy(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-114)

  Source: [liquid.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-916) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_628a8035a81beefe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5613)

  Return flag indicating if the buffer is empty or not

  **Call shape [`cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5613):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_is_empty(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-164)

  Source: [liquid.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-937) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d0204d5777fb3a45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_is_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5619)

  Return flag indicating if the buffer is full or not

  **Call shape [`cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5619):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_is_full(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-170)

  Source: [liquid.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-940) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e4e8920738c82012).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_is_full)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5641)

  Get the maximum number of elements you may read at once

  **Call shape [`cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5641):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_max_read(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-152)

  Source: [liquid.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-931) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f90305b1aab4716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_max_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5647)

  Get the maximum number of elements the buffer can hold

  **Call shape [`cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5647):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_max_size(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-145)

  Source: [liquid.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-928) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a67cb9047bf79447).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_max_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10508)

  Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v

  **Call shape [`cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10508):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_pop(input__q input__v)
  ```

  **C implementation:** [cbuffer.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-230)

  Source: [liquid.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-957) · [LMX adapter: audio.lm2:10500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10500) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10500)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d77e0cd99c35de6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10500)

- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L5625)

  Print cbuffer object properties to stdout

  **Call shape [`cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L5625):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_print(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-122)

  Source: [liquid.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-919) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02bbb342ee0afb76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L10495)

  Write a single sample into the buffer

  **Call shape [`cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L10495):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_push(input__q input__v)
  ```

  **C implementation:** [cbuffer.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-178)

  Source: [liquid.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-943) · [LMX adapter: audio.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10487) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10487)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db2a08d8b75b9abf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10487)

- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L10554)

  Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object

  **Call shape [`cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L10554):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_read(input__q input__num_requested input__v input__num_read)
  ```

  **C implementation:** [cbuffer.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-255)

  Source: [liquid.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-964) · [LMX adapter: audio.lm2:10541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10541) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10541)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_188dad38f27b212f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10541)

- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L10536)

  Release _n samples from the buffer

  **Call shape [`cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L10536):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_release(input__q input__n)
  ```

  **C implementation:** [cbuffer.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-279)

  Source: [liquid.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-976) · [LMX adapter: audio.lm2:10528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10528) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10528)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6eec88032bbb1e13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_release)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10528)

- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5631)

  Clear internal buffer

  **Call shape [`cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5631):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_reset(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-130)

  Source: [liquid.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-922) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dcd280480883817f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5601)

- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L5653)

  Get the number of elements currently in the buffer

  **Call shape [`cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L5653):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_size(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-139)

  Source: [liquid.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-925) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3d401664772f1f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5659)

  Get the number of available slots (max_size - size)

  **Call shape [`cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5659):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_space_available(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-158)

  Source: [liquid.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-934) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_379f59a12c49c07f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_space_available)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L10523)

  Write a block of samples to the buffer

  **Call shape [`cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L10523):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_write(input__q input__v input__n)
  ```

  **C implementation:** [cbuffer.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-201)

  Source: [liquid.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-949) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cedeb821ab3a0f84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:984 (liquid_dsp: cbuffercf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-984) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513)

- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5670)

  Copy object including all internal objects and state

  **Call shape [`cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5670):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_copy(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-95)

  Source: [liquid.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-913) · [LMX adapter: audio.lm2:5664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5664) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5664)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90800434b2b57cd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5664)

- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30846)

  Create circular buffer object of a particular maximum storage length

  **Call shape [`cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30846):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_create(input__max_size)
  ```

  **C implementation:** [cbuffer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-59)

  Source: [liquid.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-901) · [LMX adapter: audio.lm2:30840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30840) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:30840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30840)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da09f298810cda04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:30840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30840)

- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30826)

  Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time

  **Call shape [`cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30826):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_create_max(input__max_size input__max_read)
  ```

  **C implementation:** [cbuffer.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-71)

  Source: [liquid.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-905) · [LMX adapter: audio.lm2:30818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30818) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:30818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30818)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fecbbde441e6261e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_create_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:30818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30818)

- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5680)

  Destroy cbuffer object, freeing all internal memory

  **Call shape [`cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5680):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_destroy(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-114)

  Source: [liquid.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-916) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b3fbbe64a1b778b3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5686)

  Return flag indicating if the buffer is empty or not

  **Call shape [`cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5686):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_is_empty(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-164)

  Source: [liquid.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-937) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f6298fe374db60c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_is_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5692)

  Return flag indicating if the buffer is full or not

  **Call shape [`cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5692):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_is_full(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-170)

  Source: [liquid.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-940) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3610c56140dfc24e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_is_full)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5714)

  Get the maximum number of elements you may read at once

  **Call shape [`cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5714):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_max_read(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-152)

  Source: [liquid.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-931) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_120c67f94a4437c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_max_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708)

- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5720)

  Get the maximum number of elements the buffer can hold

  **Call shape [`cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5720):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_max_size(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-145)

  Source: [liquid.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-928) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad107cc97fcffc2a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_max_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708)

- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10580)

  Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v

  **Call shape [`cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10580):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_pop(input__q input__v)
  ```

  **C implementation:** [cbuffer.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-230)

  Source: [liquid.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-957) · [LMX adapter: audio.lm2:10572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10572) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10572)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5299eb97983cc30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10572)

- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L5698)

  Print cbuffer object properties to stdout

  **Call shape [`cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L5698):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_print(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-122)

  Source: [liquid.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-919) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8516436bc05db3fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L10567)

  Write a single sample into the buffer

  **Call shape [`cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L10567):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_push(input__q input__v)
  ```

  **C implementation:** [cbuffer.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-178)

  Source: [liquid.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-943) · [LMX adapter: audio.lm2:10559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10559) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10559)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3879c0752d35272).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10559)

- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L10626)

  Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object

  **Call shape [`cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L10626):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_read(input__q input__num_requested input__v input__num_read)
  ```

  **C implementation:** [cbuffer.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-255)

  Source: [liquid.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-964) · [LMX adapter: audio.lm2:10613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10613) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10613)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12e696a17d98cc49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10613)

- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L10608)

  Release _n samples from the buffer

  **Call shape [`cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L10608):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_release(input__q input__n)
  ```

  **C implementation:** [cbuffer.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-279)

  Source: [liquid.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-976) · [LMX adapter: audio.lm2:10600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10600) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a239bbd9c2e33e2a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_release)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10600)

- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5704)

  Clear internal buffer

  **Call shape [`cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5704):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_reset(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-130)

  Source: [liquid.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-922) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ddd878fd940f3cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5674)

- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L5726)

  Get the number of elements currently in the buffer

  **Call shape [`cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L5726):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_size(input__q)
  ```

  <a id="worked-capi_a17d209e9a48d225"></a>
  **LMX example · `cbufferf_size`**

  Compare the result of `cbufferf_size` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\cbufferf_size(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [cbuffer.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-139)

  Source: [liquid.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-925) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a17d209e9a48d225).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708)

- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5732)

  Get the number of available slots (max_size - size)

  **Call shape [`cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5732):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_space_available(input__q)
  ```

  **C implementation:** [cbuffer.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-158)

  Source: [liquid.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-934) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff4bda4d279bdfd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_space_available)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5708)

- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L10595)

  Write a block of samples to the buffer

  **Call shape [`cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L10595):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_write(input__q input__v input__n)
  ```

  **C implementation:** [cbuffer.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=en#line-201)

  Source: [liquid.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-949) · [LMX adapter: audio.lm2:10585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10585) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ced643a251dc0cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:983 (liquid_dsp: cbufferf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-983) · [LMX adapter: audio.lm2:10585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10585)

<a id="family-dsp-fdelay"></a>
### Fractional delay

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_nmax`, `_delay`, `_delta` | Maximum delay, selected delay and delay adjustment in samples. |
| `_m`, `_npfb` | Filter semi-length and number of phases used for fractional delay. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L11936)

  Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay

  **Call shape [`fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L11936):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_adjust_delay(input__q input__delta)
  ```

  **C implementation:** [fdelay.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-172)

  Source: [liquid.h:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3526) · [LMX adapter: audio.lm2:11927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11927) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11927)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ac5b598a81cbfed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_adjust_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11927)

- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6660)

  Copy a delay object including all internal objects and state

  **Call shape [`fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6660):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_copy(input__q_orig)
  ```

  **C implementation:** [fdelay.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-86)

  Source: [liquid.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3505) · [LMX adapter: audio.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6653) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6653)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fab8391c2151bc4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6653)

- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31071)

  Create a delay object with a maximum offset and filter specification

  **Call shape [`fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31071):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_create(input__nmax input__m input__npfb)
  ```

  **C implementation:** [fdelay.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-47)

  Source: [liquid.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3492) · [LMX adapter: audio.lm2:31063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31063) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:31063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31063)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f51c24385c68574b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:31063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31063)

- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31093)

  Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)

  **Call shape [`fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31093):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_create_default(input__nmax)
  ```

  **C implementation:** [fdelay.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-80)

  Source: [liquid.h:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3500) · [LMX adapter: audio.lm2:31087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31087) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:31087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31087)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8a6acf20e95ca0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:31087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31087)

- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6682)

  Destroy delay object and free all internal memory

  **Call shape [`fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6682):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_destroy(input__q)
  ```

  **C implementation:** [fdelay.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-103)

  Source: [liquid.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3508) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f102d26f05bf7e5e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675)

- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11962)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11962):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_execute(input__q input__y)
  ```

  **C implementation:** [fdelay.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-230)

  Source: [liquid.h:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3553) · [LMX adapter: audio.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11954) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11954)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_486487877a80f9ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11954)

- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11995)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11995):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [fdelay.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-243)

  Source: [liquid.h:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3560) · [LMX adapter: audio.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11982) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11982)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f951f40d1964f98f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11982)

- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6671)

  Get current delay from object (number of samples), ignoring nominal filter delay

  **Call shape [`fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6671):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_delay(input__q)
  ```

  **C implementation:** [fdelay.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-131)

  Source: [liquid.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3517) · [LMX adapter: audio.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6664) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6664)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f03f1bca5ec48ec5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6664)

- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6707)

  Get nominal filter delay (number of samples)

  **Call shape [`fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6707):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_m(input__q)
  ```

  <a id="worked-capi_d75c3b8ef9f52252"></a>
  **LMX example · `fdelay_crcf_get_m`**

  Compare the result of `fdelay_crcf_get_m` with a reference value `expected` of the same type.

  ```lm2
  observed :uint audio\dsp\liquid_dsp\fdelay_crcf_get_m(_q)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [fdelay.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-182)

  Source: [liquid.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3533) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d75c3b8ef9f52252).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700)

- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6714)

  Get maximum delay allowable by object (number of samples)

  **Call shape [`fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6714):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_nmax(input__q)
  ```

  **C implementation:** [fdelay.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-177)

  Source: [liquid.h:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3530) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_17b2035bf7e3eba8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_get_nmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700)

- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6721)

  Get number of filters in the polyphase filterbank

  **Call shape [`fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6721):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_npfb(input__q)
  ```

  **C implementation:** [fdelay.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-187)

  Source: [liquid.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3536) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1466dbacfaa85e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_get_npfb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6700)

- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6689)

  Print delay object internals

  **Call shape [`fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6689):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_print(input__q)
  ```

  **C implementation:** [fdelay.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-123)

  Source: [liquid.h:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3514) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8408300a7dd4c1e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675)

- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L11949)

  Push sample into filter object's internal buffer

  **Call shape [`fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L11949):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_push(input__q input__x)
  ```

  **C implementation:** [fdelay.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-195)

  Source: [liquid.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3539) · [LMX adapter: audio.lm2:11941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11941) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11941)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c63465deb3518544).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11941)

- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6696)

  Reset delay object internals

  **Call shape [`fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6696):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_reset(input__q)
  ```

  **C implementation:** [fdelay.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-112)

  Source: [liquid.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3511) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93bcc30acd3f7630).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6675)

- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L11923)

  Set the absolute delay in object (number of samples), ignoring nominal filter delay.

  **Call shape [`fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L11923):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_set_delay(input__q input__delay)
  ```

  **C implementation:** [fdelay.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-136)

  Source: [liquid.h:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3521) · [LMX adapter: audio.lm2:11914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11914) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11914)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d835e6015a1e17db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_set_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11914)

- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L11977)

  Write a block of samples into filter object's internal buffer

  **Call shape [`fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L11977):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_write(input__q input__x input__n)
  ```

  **C implementation:** [fdelay.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-213)

  Source: [liquid.h:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3545) · [LMX adapter: audio.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11967) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11967)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_def0fe862d65d56f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3576 (liquid_dsp: fdelay_crcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3576) · [LMX adapter: audio.lm2:11967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11967)

- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L12022)

  Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay

  **Call shape [`fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L12022):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_adjust_delay(input__q input__delta)
  ```

  **C implementation:** [fdelay.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-172)

  Source: [liquid.h:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3526) · [LMX adapter: audio.lm2:12013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12013) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12013)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_906e61a0e3127316).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_adjust_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12013)

- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6733)

  Copy a delay object including all internal objects and state

  **Call shape [`fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6733):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_copy(input__q_orig)
  ```

  **C implementation:** [fdelay.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-86)

  Source: [liquid.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3505) · [LMX adapter: audio.lm2:6726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6726) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e4f8f5f55d1e8df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6726)

- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L31083)

  Create a delay object with a maximum offset and filter specification

  **Call shape [`fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L31083):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_create(input__nmax input__m input__npfb)
  ```

  **C implementation:** [fdelay.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-47)

  Source: [liquid.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3492) · [LMX adapter: audio.lm2:31075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31075) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:31075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38cd6e91c0003ceb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:31075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31075)

- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31103)

  Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)

  **Call shape [`fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31103):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_create_default(input__nmax)
  ```

  **C implementation:** [fdelay.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-80)

  Source: [liquid.h:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3500) · [LMX adapter: audio.lm2:31097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31097) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:31097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31097)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0ead471d42df2a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:31097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31097)

- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6755)

  Destroy delay object and free all internal memory

  **Call shape [`fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6755):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_destroy(input__q)
  ```

  **C implementation:** [fdelay.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-103)

  Source: [liquid.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3508) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd4b689030d9c3a3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748)

- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12047)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12047):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [fdelay.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-230)

  Source: [liquid.h:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3553) · [LMX adapter: audio.lm2:12039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12039) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67baa26218bf9e7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12039)

- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12080)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12080):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [fdelay.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-243)

  Source: [liquid.h:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3560) · [LMX adapter: audio.lm2:12067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12067) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12067)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f02c330f3d9b44c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12067)

- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6744)

  Get current delay from object (number of samples), ignoring nominal filter delay

  **Call shape [`fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6744):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_delay(input__q)
  ```

  **C implementation:** [fdelay.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-131)

  Source: [liquid.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3517) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfbd77acb62a6490).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6780)

  Get nominal filter delay (number of samples)

  **Call shape [`fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6780):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_m(input__q)
  ```

  **C implementation:** [fdelay.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-182)

  Source: [liquid.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3533) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a1600dbb7f89d14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773)

- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6787)

  Get maximum delay allowable by object (number of samples)

  **Call shape [`fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6787):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_nmax(input__q)
  ```

  **C implementation:** [fdelay.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-177)

  Source: [liquid.h:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3530) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5d3a19400269ecc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_get_nmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773)

- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6794)

  Get number of filters in the polyphase filterbank

  **Call shape [`fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6794):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_npfb(input__q)
  ```

  **C implementation:** [fdelay.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-187)

  Source: [liquid.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3536) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb3586be56b16ba8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_get_npfb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6773)

- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6762)

  Print delay object internals

  **Call shape [`fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6762):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_print(input__q)
  ```

  **C implementation:** [fdelay.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-123)

  Source: [liquid.h:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3514) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75a9aecb875ebba8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748)

- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12034)

  Push sample into filter object's internal buffer

  **Call shape [`fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12034):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_push(input__q input__x)
  ```

  **C implementation:** [fdelay.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-195)

  Source: [liquid.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3539) · [LMX adapter: audio.lm2:12026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12026) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12026)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dc2ed487f7690db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12026)

- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6769)

  Reset delay object internals

  **Call shape [`fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6769):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_reset(input__q)
  ```

  **C implementation:** [fdelay.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-112)

  Source: [liquid.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3511) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63900a02301f40f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6748)

- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12009)

  Set the absolute delay in object (number of samples), ignoring nominal filter delay.

  **Call shape [`fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12009):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_set_delay(input__q input__delay)
  ```

  **C implementation:** [fdelay.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-136)

  Source: [liquid.h:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3521) · [LMX adapter: audio.lm2:12000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12000) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12000)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9aa3603e2c5e677).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_set_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12000)

- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L12062)

  Write a block of samples into filter object's internal buffer

  **Call shape [`fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L12062):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [fdelay.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=en#line-213)

  Source: [liquid.h:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3545) · [LMX adapter: audio.lm2:12052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12052) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12052)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_019149f6a123761f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3571 (liquid_dsp: fdelay_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3571) · [LMX adapter: audio.lm2:12052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12052)

<a id="family-dsp-wdelay"></a>
### Delay lines

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_delay` | Delay measured in samples. |
| `_v` | Sample to append or destination for the delayed sample. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31431)

  Copy object including all internal objects and state

  **Call shape [`wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31431):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_copy(input__q)
  ```

  **C implementation:** [wdelay.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-87)

  Source: [liquid.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1100) · [LMX adapter: audio.lm2:31425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31425) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31425)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7aa33eba06c1ebc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1134 (liquid_dsp: wdelaycf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31425)

- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L30441)

  Create delay buffer object with a particular number of samples of delay

  **Call shape [`wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L30441):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_create(input__delay)
  ```

  **C implementation:** [wdelay.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-40)

  Source: [liquid.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1095) · [LMX adapter: audio.lm2:30435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30435) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:30435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1c8cf3e32738713).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1134 (liquid_dsp: wdelaycf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:30435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30435)

- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31441)

  Destroy delay buffer object, freeing internal memory

  **Call shape [`wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31441):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_destroy(input__q)
  ```

  **C implementation:** [wdelay.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-106)

  Source: [liquid.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1110) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24b9f6abbff6764d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1134 (liquid_dsp: wdelaycf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435)

- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L31447)

  Print delay buffer object's state to stdout

  **Call shape [`wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L31447):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_print(input__q)
  ```

  **C implementation:** [wdelay.proto.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-117)

  Source: [liquid.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1113) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e83d650f9bba56c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1134 (liquid_dsp: wdelaycf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435)

- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L26448)

  Push new sample into delay buffer object

  **Call shape [`wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L26448):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_push(input__q input__v)
  ```

  **C implementation:** [wdelay.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-145)

  Source: [liquid.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1126) · [LMX adapter: audio.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26440) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26440)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_685cc2201c76eb31).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1134 (liquid_dsp: wdelaycf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26440)

- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L26461)

  Read delayed sample at the head of the buffer and store it to the output pointer

  **Call shape [`wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L26461):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_read(input__q input__v)
  ```

  **C implementation:** [wdelay.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-134)

  Source: [liquid.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1119) · [LMX adapter: audio.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26453) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26453)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40a656aca3639013).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1134 (liquid_dsp: wdelaycf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26453)

- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26474)

  Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object

  **Call shape [`wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26474):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_recreate(input__q input__delay)
  ```

  **C implementation:** [wdelay.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-61)

  Source: [liquid.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1103) · [LMX adapter: audio.lm2:26466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26466) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26466)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f92b5f2df3e96359).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1134 (liquid_dsp: wdelaycf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:26466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26466)

- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31453)

  Reset object's internal state

  **Call shape [`wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31453):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_reset(input__q)
  ```

  **C implementation:** [wdelay.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-124)

  Source: [liquid.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1116) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5f158aa41e2e271).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1134 (liquid_dsp: wdelaycf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1134) · [LMX adapter: audio.lm2:31435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31435)

- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31464)

  Copy object including all internal objects and state

  **Call shape [`wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31464):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_copy(input__q)
  ```

  <a id="worked-capi_c22740442f4b9d11"></a>
  **LMX example · `wdelayf_copy`**

  Collect the inputs of `wdelayf_copy` in one method description.

  ```lm2
  ReadWdelayfCopy:
      _q :audio\dsp\liquid_dsp\wdelayf
      return: audio\dsp\liquid_dsp\wdelayf
      run:
          return: audio\dsp\liquid_dsp\wdelayf_copy(_q)
  ```

  Calling `run` yields a `wdelayf` value that another method of the same input type can receive.

  **C implementation:** [wdelay.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-87)

  Source: [liquid.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1100) · [LMX adapter: audio.lm2:31458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31458) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31458)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c22740442f4b9d11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1133 (liquid_dsp: wdelayf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31458)

- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L30451)

  Create delay buffer object with a particular number of samples of delay

  **Call shape [`wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L30451):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_create(input__delay)
  ```

  **C implementation:** [wdelay.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-40)

  Source: [liquid.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1095) · [LMX adapter: audio.lm2:30445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30445) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:30445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30445)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8ed0d0658420081).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1133 (liquid_dsp: wdelayf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:30445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30445)

- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31474)

  Destroy delay buffer object, freeing internal memory

  **Call shape [`wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31474):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_destroy(input__q)
  ```

  **C implementation:** [wdelay.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-106)

  Source: [liquid.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1110) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6367d750c983815d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1133 (liquid_dsp: wdelayf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468)

- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L31480)

  Print delay buffer object's state to stdout

  **Call shape [`wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L31480):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_print(input__q)
  ```

  **C implementation:** [wdelay.proto.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-117)

  Source: [liquid.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1113) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5cdff32b94457a17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1133 (liquid_dsp: wdelayf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468)

- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L26487)

  Push new sample into delay buffer object

  **Call shape [`wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L26487):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_push(input__q input__v)
  ```

  **C implementation:** [wdelay.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-145)

  Source: [liquid.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1126) · [LMX adapter: audio.lm2:26479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26479) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26479)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0054c82a72042ecc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1133 (liquid_dsp: wdelayf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26479)

- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L26500)

  Read delayed sample at the head of the buffer and store it to the output pointer

  **Call shape [`wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L26500):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_read(input__q input__v)
  ```

  **C implementation:** [wdelay.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-134)

  Source: [liquid.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1119) · [LMX adapter: audio.lm2:26492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26492) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26492)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ba5fcd6ffc256c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1133 (liquid_dsp: wdelayf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26492)

- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26513)

  Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object

  **Call shape [`wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26513):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_recreate(input__q input__delay)
  ```

  **C implementation:** [wdelay.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-61)

  Source: [liquid.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1103) · [LMX adapter: audio.lm2:26505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26505) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26505)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a268efebe1e21128).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1133 (liquid_dsp: wdelayf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:26505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26505)

- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31486)

  Reset object's internal state

  **Call shape [`wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31486):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_reset(input__q)
  ```

  **C implementation:** [wdelay.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=en#line-124)

  Source: [liquid.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1116) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04346e2153b38eba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1133 (liquid_dsp: wdelayf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1133) · [LMX adapter: audio.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31468)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
