# Frames and packet transmission

Frames and packet transmission — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A frame generator combines a header, payload and protection settings into a signal. A synchronizer receives samples, detects a frame and delivers decoded data together with validation results.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4873) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-framing"></a>
## Frames and packet transmission

Construct and recognize transmission frames and packets.


<a id="family-dsp-packet"></a>
### Packets and payload coding

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_p`, `_pkt`, `_packet`, `_msg`, `_msg_dec`, `_dec_msg_len` | Packetizer, encoded packet and source/decoded bytes; `_dec_msg_len` is payload length. |
| `_crc`, `_fec0`, `_fec1` | CRC type and two error-correction coding stages. |
| `_callback`, `_userdata` | Completed-frame callback and user data. |
| `_bps`, `_k`, `_m` | Bits per symbol, samples per symbol and filter delay in symbols. |

- [`audio\dsp\bpacketgen_create`](../../docs/core_catalog/bindings/audio.lm2#L27532)

  create bpacketgen object

  **Call shape [`bpacketgen_create`](../../docs/core_catalog/bindings/audio.lm2#L27532):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_create(input__m input__dec_msg_len input__crc input__fec0 input__fec1)
  ```

  **C implementation:** [bpacketgen.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-75)

  Source: [bpacketgen.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-69) · [liquid.h:6315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6315) · [LMX adapter: audio.lm2:27521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6747a2bb8f269ca3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6321 (liquid_dsp: bpacketgen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6321) · [LMX adapter: audio.lm2:27521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27521)

- [`audio\dsp\bpacketgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5480)

  destroy bpacketgen object, freeing all internally-allocated memory

  **Call shape [`bpacketgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5480):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_destroy(input__q)
  ```

  **C implementation:** [bpacketgen.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-184)

  Source: [bpacketgen.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-183) · [liquid.h:6341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6341) · [LMX adapter: audio.lm2:5475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5475)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ebb598b31617b51).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6342 (liquid_dsp: bpacketgen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6342) · [LMX adapter: audio.lm2:5475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5475)

- [`audio\dsp\bpacketgen_encode`](../../docs/core_catalog/bindings/audio.lm2#L11748)

  Encode a raw message into a packet suitable for transmission

  **Call shape [`bpacketgen_encode`](../../docs/core_catalog/bindings/audio.lm2#L11748):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_encode(input__q input__msg_dec input__packet)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  encode packet

  </details>

  **C implementation:** [bpacketgen.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-221)

  Source: [bpacketgen.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-220) · [liquid.h:6350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6350) · [LMX adapter: audio.lm2:11740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_133af82249948e60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6354 (liquid_dsp: bpacketgen_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6354) · [LMX adapter: audio.lm2:11740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11740)

- [`audio\dsp\bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/audio.lm2#L5471)

  return length of full packet

  **Call shape [`bpacketgen_get_packet_len`](../../docs/core_catalog/bindings/audio.lm2#L5471):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_get_packet_len(input__q)
  ```

  <a id="worked-capi_a2d1a1fc5c72f1bd"></a>
  **LMX example · `bpacketgen_get_packet_len`**

  Compare the result of `bpacketgen_get_packet_len` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\bpacketgen_get_packet_len(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [bpacketgen.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-215)

  Source: [bpacketgen.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-214) · [liquid.h:6347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6347) · [LMX adapter: audio.lm2:5465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5465)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2d1a1fc5c72f1bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6348 (liquid_dsp: bpacketgen_get_packet_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6348) · [LMX adapter: audio.lm2:5465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5465)

- [`audio\dsp\bpacketgen_print`](../../docs/core_catalog/bindings/audio.lm2#L5486)

  print bpacketgen internals to stdout

  **Call shape [`bpacketgen_print`](../../docs/core_catalog/bindings/audio.lm2#L5486):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print bpacketgen internals

  </details>

  **C implementation:** [bpacketgen.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-199)

  Source: [bpacketgen.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-198) · [liquid.h:6344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6344) · [LMX adapter: audio.lm2:5475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5475)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_585c0b61e86d6c38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6345 (liquid_dsp: bpacketgen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6345) · [LMX adapter: audio.lm2:5475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5475)

- [`audio\dsp\bpacketgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11766)

  re-create bpacketgen object from old object

  **Call shape [`bpacketgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11766):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketgen_recreate(input__q input__m input__dec_msg_len input__crc input__fec0 input__fec1)
  ```

  **C implementation:** [bpacketgen.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-136)

  Source: [bpacketgen.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketgen.c&lang=en#line-129) · [liquid.h:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6327) · [LMX adapter: audio.lm2:11753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6dbe54c6eb169a21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6334 (liquid_dsp: bpacketgen_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6334) · [LMX adapter: audio.lm2:11753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11753)

- [`audio\dsp\bpacketsync_create`](../../docs/core_catalog/bindings/audio.lm2#L25731)

  Create bpacketsync object, suitable for recovering data from a bpacketgen object

  **Call shape [`bpacketsync_create`](../../docs/core_catalog/bindings/audio.lm2#L25731):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_create(input__m input__callback input__userdata)
  ```

  **C implementation:** [bpacketsync.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-102)

  Source: [liquid.h:6368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6368) · [LMX adapter: audio.lm2:25721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25721) · [liquid.h:6372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6372) · [LMX adapter: audio.lm2:25721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25721)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_26d73b5f92bcfc39).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6372 (liquid_dsp: bpacketsync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6372) · [LMX adapter: audio.lm2:25721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25721)

- [`audio\dsp\bpacketsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5509)

  destroy bpacketsync object, freeing all internally-allocated memory

  **Call shape [`bpacketsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5509):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_destroy(input__q)
  ```

  **C implementation:** [bpacketsync.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-161)

  Source: [liquid.h:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6376) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503) · [liquid.h:6377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6377) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79c46ba2dfd694ff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6377 (liquid_dsp: bpacketsync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6377) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503)

- [`audio\dsp\bpacketsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L11781)

  run synchronizer on array of input bytes

  **Call shape [`bpacketsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L11781):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_execute(input__q input__bytes input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  run synchronizer on array of input bytes

  </details>

  **C implementation:** [bpacketsync.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-216)

  Source: [bpacketsync.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-212) · [liquid.h:6385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6385) · [LMX adapter: audio.lm2:11771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11771)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fe060d6fb4748e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6389 (liquid_dsp: bpacketsync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6389) · [LMX adapter: audio.lm2:11771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11771)

- [`audio\dsp\bpacketsync_execute_bit`](../../docs/core_catalog/bindings/audio.lm2#L11794)

  execute one bit at a time

  **Call shape [`bpacketsync_execute_bit`](../../docs/core_catalog/bindings/audio.lm2#L11794):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_execute_bit(input__q input__bit)
  ```

  **C implementation:** [bpacketsync.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-268)

  Source: [bpacketsync.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-267) · [liquid.h:6407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6407) · [LMX adapter: audio.lm2:11786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41cb57fe7ad44a43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6408 (liquid_dsp: bpacketsync_execute_bit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6408) · [LMX adapter: audio.lm2:11786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11786)

- [`audio\dsp\bpacketsync_execute_byte`](../../docs/core_catalog/bindings/audio.lm2#L11806)

  run synchronizer on input byte

  **Call shape [`bpacketsync_execute_byte`](../../docs/core_catalog/bindings/audio.lm2#L11806):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_execute_byte(input__q input__byte)
  ```

  **C implementation:** [bpacketsync.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-229)

  Source: [bpacketsync.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-226) · [liquid.h:6393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6393) · [LMX adapter: audio.lm2:11798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11798)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f4eeee04f222a68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6396 (liquid_dsp: bpacketsync_execute_byte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6396) · [LMX adapter: audio.lm2:11798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11798)

- [`audio\dsp\bpacketsync_execute_sym`](../../docs/core_catalog/bindings/audio.lm2#L11821)

  run synchronizer on input symbol

  **Call shape [`bpacketsync_execute_sym`](../../docs/core_catalog/bindings/audio.lm2#L11821):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_execute_sym(input__q input__sym input__bps)
  ```

  **C implementation:** [bpacketsync.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-247)

  Source: [bpacketsync.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-243) · [liquid.h:6399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6399) · [LMX adapter: audio.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11811)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c56713786f019091).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6403 (liquid_dsp: bpacketsync_execute_sym)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6403) · [LMX adapter: audio.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11811)

- [`audio\dsp\bpacketsync_print`](../../docs/core_catalog/bindings/audio.lm2#L5515)

  print bpacketsync internals to stdout

  **Call shape [`bpacketsync_print`](../../docs/core_catalog/bindings/audio.lm2#L5515):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_print(input__q)
  ```

  **C implementation:** [bpacketsync.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-180)

  Source: [liquid.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6379) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503) · [liquid.h:6380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6380) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d253a18adb19e08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6380 (liquid_dsp: bpacketsync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6380) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503)

- [`audio\dsp\bpacketsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L5521)

  reset bpacketsync internal state

  **Call shape [`bpacketsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L5521):**

  ```lm2
  audio\dsp\liquid_dsp\bpacketsync_reset(input__q)
  ```

  **C implementation:** [bpacketsync.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpacketsync.c&lang=en#line-196)

  Source: [liquid.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6382) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503) · [liquid.h:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6383) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16f2091788146f74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6383 (liquid_dsp: bpacketsync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6383) · [LMX adapter: audio.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5503)

- [`audio\dsp\packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L26293)

  Compute the number of decoded bytes before packetizing

  **Call shape [`packetizer_compute_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L26293):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_compute_dec_msg_len(input__k input__crc input__fec0 input__fec1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  computes the number of decoded bytes before packetizing

  </details>

  **C implementation:** [packetizer.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-85)

  Source: [packetizer.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-79) · [liquid.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1891) · [LMX adapter: audio.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26283)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e0509ea2792cc8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1896 (liquid_dsp: packetizer_compute_dec_msg_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1896) · [LMX adapter: audio.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26283)

- [`audio\dsp\packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L26307)

  Compute the number of encoded bytes after packetizing

  **Call shape [`packetizer_compute_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L26307):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_compute_enc_msg_len(input__n input__crc input__fec0 input__fec1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  computes the number of encoded bytes after packetizing

  </details>

  **C implementation:** [packetizer.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-67)

  Source: [packetizer.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-61) · [liquid.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1881) · [LMX adapter: audio.lm2:26297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26297)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c47abccfc805e552).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1886 (liquid_dsp: packetizer_compute_enc_msg_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1886) · [LMX adapter: audio.lm2:26297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26297)

- [`audio\dsp\packetizer_copy`](../../docs/core_catalog/bindings/audio.lm2#L29501)

  Copy object including all internal objects and state

  **Call shape [`packetizer_copy`](../../docs/core_catalog/bindings/audio.lm2#L29501):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_copy(input__p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy packetizer object

  </details>

  **C implementation:** [packetizer.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-202)

  Source: [packetizer.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-201) · [liquid.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1923) · [LMX adapter: audio.lm2:29495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29495)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6f2389048a44115).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1924 (liquid_dsp: packetizer_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1924) · [LMX adapter: audio.lm2:29495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29495)

- [`audio\dsp\packetizer_create`](../../docs/core_catalog/bindings/audio.lm2#L26279)

  Create packetizer object _n : number of uncoded input bytes

  **Call shape [`packetizer_create`](../../docs/core_catalog/bindings/audio.lm2#L26279):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_create(input__dec_msg_len input__crc input__fec0 input__fec1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create packetizer object

  _n      :   number of uncoded input bytes

  </details>

  **C implementation:** [packetizer.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-118)

  Source: [packetizer.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-112) · [liquid.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1901) · [LMX adapter: audio.lm2:26269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26269)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d118b98c0e191797).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1906 (liquid_dsp: packetizer_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1906) · [LMX adapter: audio.lm2:26269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26269)

- [`audio\dsp\packetizer_decode`](../../docs/core_catalog/bindings/audio.lm2#L19263)

  Execute the packetizer to decode an input message, return validity check of resulting data

  **Call shape [`packetizer_decode`](../../docs/core_catalog/bindings/audio.lm2#L19263):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_decode(input__p input__pkt input__msg)
  ```

  **C implementation:** [packetizer.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-346)

  Source: [packetizer.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-340) · [liquid.h:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1957) · [LMX adapter: audio.lm2:19253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19253)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9422f941002f9d70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1963 (liquid_dsp: packetizer_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1963) · [LMX adapter: audio.lm2:19253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19253)

- [`audio\dsp\packetizer_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L19271)

  Execute the packetizer to decode an input message, return validity check of resulting data

  **Call shape [`packetizer_decode_soft`](../../docs/core_catalog/bindings/audio.lm2#L19271):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_decode_soft(input__p input__pkt input__msg)
  ```

  **C implementation:** [packetizer.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-395)

  Source: [packetizer.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-389) · [liquid.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1967) · [LMX adapter: audio.lm2:19253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19253)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1f159b64407bdc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1973 (liquid_dsp: packetizer_decode_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1973) · [LMX adapter: audio.lm2:19253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19253)

- [`audio\dsp\packetizer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29537)

  Destroy packetizer object

  **Call shape [`packetizer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29537):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_destroy(input__p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy packetizer object

  </details>

  **C implementation:** [packetizer.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-218)

  Source: [packetizer.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-217) · [liquid.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1926) · [LMX adapter: audio.lm2:29531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29531)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc9255af44f3c9d7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1927 (liquid_dsp: packetizer_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1927) · [LMX adapter: audio.lm2:29531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29531)

- [`audio\dsp\packetizer_encode`](../../docs/core_catalog/bindings/audio.lm2#L19249)

  Execute the packetizer on an input message

  **Call shape [`packetizer_encode`](../../docs/core_catalog/bindings/audio.lm2#L19249):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_encode(input__p input__msg input__pkt)
  ```

  **C implementation:** [packetizer.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-293)

  Source: [packetizer.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-288) · [liquid.h:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1948) · [LMX adapter: audio.lm2:19239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19239)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a56081a7beeff72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1953 (liquid_dsp: packetizer_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1953) · [LMX adapter: audio.lm2:19239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19239)

- [`audio\dsp\packetizer_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L29511)

  Get the specified data integrity check

  **Call shape [`packetizer_get_crc`](../../docs/core_catalog/bindings/audio.lm2#L29511):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_crc(input__p)
  ```

  **C implementation:** [packetizer.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-273)

  Source: [liquid.h:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1938) · [LMX adapter: audio.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29505) · [liquid.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1939) · [LMX adapter: audio.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29505)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3c343c4337a5d452).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1939 (liquid_dsp: packetizer_get_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1939) · [LMX adapter: audio.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29505)

- [`audio\dsp\packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L29553)

  Get the length of the decoded message

  **Call shape [`packetizer_get_dec_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L29553):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_dec_msg_len(input__p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get decoded message length

  </details>

  **C implementation:** [packetizer.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-262)

  Source: [packetizer.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-261) · [liquid.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1932) · [LMX adapter: audio.lm2:29547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c1631c41a251fa8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1933 (liquid_dsp: packetizer_get_dec_msg_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1933) · [LMX adapter: audio.lm2:29547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29547)

- [`audio\dsp\packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L29559)

  Get the length of the encoded message

  **Call shape [`packetizer_get_enc_msg_len`](../../docs/core_catalog/bindings/audio.lm2#L29559):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_enc_msg_len(input__p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get encoded message length

  </details>

  **C implementation:** [packetizer.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-268)

  Source: [packetizer.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-267) · [liquid.h:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1935) · [LMX adapter: audio.lm2:29547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d04faf613e0a7352).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1936 (liquid_dsp: packetizer_get_enc_msg_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1936) · [LMX adapter: audio.lm2:29547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29547)

- [`audio\dsp\packetizer_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L29521)

  Get the specified inner forward error-correction scheme

  **Call shape [`packetizer_get_fec0`](../../docs/core_catalog/bindings/audio.lm2#L29521):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_fec0(input__p)
  ```

  **C implementation:** [packetizer.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-278)

  Source: [liquid.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1941) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515) · [liquid.h:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1942) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0368a190a724cbcd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1942 (liquid_dsp: packetizer_get_fec0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1942) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

- [`audio\dsp\packetizer_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L29527)

  Get the specified outer forward error-correction scheme

  **Call shape [`packetizer_get_fec1`](../../docs/core_catalog/bindings/audio.lm2#L29527):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_get_fec1(input__p)
  ```

  **C implementation:** [packetizer.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-283)

  Source: [liquid.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1944) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515) · [liquid.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1945) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b261a0a3eb0349aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1945 (liquid_dsp: packetizer_get_fec1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1945) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

- [`audio\dsp\packetizer_print`](../../docs/core_catalog/bindings/audio.lm2#L29543)

  Print packetizer object internals

  **Call shape [`packetizer_print`](../../docs/core_catalog/bindings/audio.lm2#L29543):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_print(input__p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print packetizer object internals

  </details>

  **C implementation:** [packetizer.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-243)

  Source: [packetizer.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-242) · [liquid.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1929) · [LMX adapter: audio.lm2:29531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29531)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82d5ea15fcb2071b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1930 (liquid_dsp: packetizer_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1930) · [LMX adapter: audio.lm2:29531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29531)

- [`audio\dsp\packetizer_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19288)

  Re-create packetizer object _n : number of uncoded input bytes

  **Call shape [`packetizer_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19288):**

  ```lm2
  audio\dsp\liquid_dsp\packetizer_recreate(input__p input__dec_msg_len input__crc input__fec0 input__fec1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  re-create packetizer object

  _n      :   number of uncoded input bytes

  </details>

  **C implementation:** [packetizer.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-174)

  Source: [packetizer.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fpacketizer.c&lang=en#line-167) · [liquid.h:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1911) · [LMX adapter: audio.lm2:19276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_656d0e9a5909199e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1917 (liquid_dsp: packetizer_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1917) · [LMX adapter: audio.lm2:19276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19276)

<a id="family-dsp-frame"></a>
### Frame generation and reception

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_header`, `_payload`, `_payload_len` | Header, payload bytes and payload length when assembling a frame. |
| `_props`, `_soft`, `_threshold` | Frame-format settings, soft-decision mode and detection threshold. |
| `_x`, `_buf`, `_buffer`, `_n`, `_len`, `_buf_len`, `_buffer_len` | Input/output samples and block length; a generator writes the frame into a signal, a synchronizer reads the signal. |
| `_callback`, `_userdata`, `_context` | Detected-frame callback and its user data. |
| `_stats`, `_filename` | Decoding statistics and filename for diagnostic output. |

- [`audio\dsp\dsssframe64gen_copy`](../../docs/core_catalog/bindings/audio.lm2#L6638)

  copy object

  **Call shape [`dsssframe64gen_copy`](../../docs/core_catalog/bindings/audio.lm2#L6638):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_copy(input_q_orig)
  ```

  **C implementation:** [dsssframe64gen.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-93)

  Source: [dsssframe64gen.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-92) · [liquid.h:6650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6650) · [LMX adapter: audio.lm2:6632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6632)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_188b94ea28bc2683).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6651 (liquid_dsp: dsssframe64gen_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6651) · [LMX adapter: audio.lm2:6632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6632)

- [`audio\dsp\dsssframe64gen_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5b5409f92039cc4)

  create dsssframe64gen object

  **Call form `dsssframe64gen_create`:** C99 f() does not establish the argument contract

  **C implementation:** [dsssframe64gen.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-53)

  Source: [liquid.h:6647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6647) · [LMX description: acoustic_liquid_dsp.lmx:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-766) · [liquid.h:6648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6648) · [LMX description: acoustic_liquid_dsp.lmx:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-766)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5b5409f92039cc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6648 (liquid_dsp: dsssframe64gen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6648) · [LMX description: acoustic_liquid_dsp.lmx:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-766)

- [`audio\dsp\dsssframe64gen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6612)

  destroy dsssframe64gen object

  **Call shape [`dsssframe64gen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6612):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_destroy(input__q)
  ```

  **C implementation:** [dsssframe64gen.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-112)

  Source: [dsssframe64gen.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-111) · [liquid.h:6653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6653) · [LMX adapter: audio.lm2:6606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6606)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_588e0fd3f4624550).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6654 (liquid_dsp: dsssframe64gen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6654) · [LMX adapter: audio.lm2:6606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6606)

- [`audio\dsp\dsssframe64gen_execute`](../../docs/core_catalog/bindings/audio.lm2#L12646)

  generate a frame _frame : output frame samples, [size: dsssframegen64gen_get_frame_len() x 1]

  **Call shape [`dsssframe64gen_execute`](../../docs/core_catalog/bindings/audio.lm2#L12646):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_execute(input__q input__header input__payload input__buf)
  ```

  **C implementation:** [dsssframe64gen.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-144)

  Source: [liquid.h:6662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6662) · [LMX adapter: audio.lm2:12635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12635) · [liquid.h:6667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6667) · [LMX adapter: audio.lm2:12635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1bdd55cbec5a972).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6667 (liquid_dsp: dsssframe64gen_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6667) · [LMX adapter: audio.lm2:12635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12635)

- [`audio\dsp\dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L6628)

  get length of assembled frame (samples)

  **Call shape [`dsssframe64gen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L6628):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_get_frame_len(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get full frame length [samples]

  </details>

  **C implementation:** [dsssframe64gen.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-133)

  Source: [dsssframe64gen.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-132) · [liquid.h:6659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6659) · [LMX adapter: audio.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6622)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92e624f1aefa8c45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6660 (liquid_dsp: dsssframe64gen_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6660) · [LMX adapter: audio.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6622)

- [`audio\dsp\dsssframe64gen_print`](../../docs/core_catalog/bindings/audio.lm2#L6618)

  print dsssframe64gen object internals

  **Call shape [`dsssframe64gen_print`](../../docs/core_catalog/bindings/audio.lm2#L6618):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64gen_print(input__q)
  ```

  **C implementation:** [dsssframe64gen.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-126)

  Source: [dsssframe64gen.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64gen.c&lang=en#line-125) · [liquid.h:6656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6656) · [LMX adapter: audio.lm2:6606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6606)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d4873bed6c1b4c78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6657 (liquid_dsp: dsssframe64gen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6657) · [LMX adapter: audio.lm2:6606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6606)

- [`audio\dsp\dsssframe64sync_copy`](../../docs/core_catalog/bindings/audio.lm2#L6720)

  copy object

  **Call shape [`dsssframe64sync_copy`](../../docs/core_catalog/bindings/audio.lm2#L6720):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_copy(input_q_orig)
  ```

  **C implementation:** [dsssframe64sync.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-138)

  Source: [dsssframe64sync.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-137) · [liquid.h:6680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6680) · [LMX adapter: audio.lm2:6714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6714)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad47627d7ac7ba42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6681 (liquid_dsp: dsssframe64sync_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6681) · [LMX adapter: audio.lm2:6714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6714)

- [`audio\dsp\dsssframe64sync_create`](../../docs/core_catalog/bindings/audio.lm2#L15775)

  create dsssframe64sync object _context : user-defined data object passed to callback

  **Call shape [`dsssframe64sync_create`](../../docs/core_catalog/bindings/audio.lm2#L15775):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_create(input__callback input__userdata)
  ```

  **C implementation:** [dsssframe64sync.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-87)

  Source: [dsssframe64sync.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-84) · [liquid.h:6678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6678) · [LMX adapter: audio.lm2:15767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_229711158aa3fda5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6678 (liquid_dsp: dsssframe64sync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6678) · [LMX adapter: audio.lm2:15767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15767)

- [`audio\dsp\dsssframe64sync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6687)

  destroy frame synchronizer object, freeing all internal memory

  **Call shape [`dsssframe64sync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6687):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_destroy(input__q)
  ```

  **C implementation:** [dsssframe64sync.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-163)

  Source: [dsssframe64sync.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-162) · [liquid.h:6683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6683) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c24b53494180d880).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6683 (liquid_dsp: dsssframe64sync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6683) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

- [`audio\dsp\dsssframe64sync_execute`](../../docs/core_catalog/bindings/audio.lm2#L12712)

  execute frame synchronizer

  **Call shape [`dsssframe64sync_execute`](../../docs/core_catalog/bindings/audio.lm2#L12712):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_execute(input__q input__buf input__buf_len)
  ```

  **C implementation:** [dsssframe64sync.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-230)

  Source: [liquid.h:6691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6691) · [LMX adapter: audio.lm2:12702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12702) · [liquid.h:6695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6695) · [LMX adapter: audio.lm2:12702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12702)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89c8dc5a2451dac8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6695 (liquid_dsp: dsssframe64sync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6695) · [LMX adapter: audio.lm2:12702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12702)

- [`audio\dsp\dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6677)

  retrieve frame data statistics

  **Call shape [`dsssframe64sync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6677):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_get_framedatastats(input__q)
  ```

  **C implementation:** [dsssframe64sync.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-271)

  Source: [dsssframe64sync.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-270) · [liquid.h:6714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6714) · [LMX adapter: audio.lm2:6671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6671)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56e291544f62dbc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6715 (liquid_dsp: dsssframe64sync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6715) · [LMX adapter: audio.lm2:6671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6671)

- [`audio\dsp\dsssframe64sync_get_range`](../../docs/core_catalog/bindings/audio.lm2#L6661)

  get carrier offset search range [radians/sample]

  **Call shape [`dsssframe64sync_get_range`](../../docs/core_catalog/bindings/audio.lm2#L6661):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_get_range(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get detection threshold

  </details>

  **C implementation:** [dsssframe64sync.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-259)

  Source: [dsssframe64sync.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-258) · [liquid.h:6704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6704) · [LMX adapter: audio.lm2:6655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6655)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f94413f9312e81a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6705 (liquid_dsp: dsssframe64sync_get_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6705) · [LMX adapter: audio.lm2:6655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6655)

- [`audio\dsp\dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6667)

  get detection threshold

  **Call shape [`dsssframe64sync_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L6667):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_get_threshold(input__q)
  ```

  **C implementation:** [dsssframe64sync.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-246)

  Source: [dsssframe64sync.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-245) · [liquid.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6697) · [LMX adapter: audio.lm2:6655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6655)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d960f65ea298991).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6698 (liquid_dsp: dsssframe64sync_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6698) · [LMX adapter: audio.lm2:6655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6655)

- [`audio\dsp\dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L6692)

  **Call shape [`dsssframe64sync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L6692):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_is_frame_open(input__q)
  ```

  **C implementation:** [dsssframe64sync.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-205)

  Source: [liquid.h:6686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6686) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_008294fc5ef5b7fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6686 (liquid_dsp: dsssframe64sync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6686) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

- [`audio\dsp\dsssframe64sync_print`](../../docs/core_catalog/bindings/audio.lm2#L6698)

  print frame synchronizer object internals

  **Call shape [`dsssframe64sync_print`](../../docs/core_catalog/bindings/audio.lm2#L6698):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_print(input__q)
  ```

  **C implementation:** [dsssframe64sync.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-177)

  Source: [dsssframe64sync.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-176) · [liquid.h:6684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6684) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9652b018b7237e18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6684 (liquid_dsp: dsssframe64sync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6684) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

- [`audio\dsp\dsssframe64sync_reset`](../../docs/core_catalog/bindings/audio.lm2#L6704)

  reset frame synchronizer object

  **Call shape [`dsssframe64sync_reset`](../../docs/core_catalog/bindings/audio.lm2#L6704):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_reset(input__q)
  ```

  **C implementation:** [dsssframe64sync.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-187)

  Source: [dsssframe64sync.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-186) · [liquid.h:6685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6685) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d63f47f2a0f2c3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6685 (liquid_dsp: dsssframe64sync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6685) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

- [`audio\dsp\dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6710)

  reset frame data statistics

  **Call shape [`dsssframe64sync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6710):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_reset_framedatastats(input__q)
  ```

  **C implementation:** [dsssframe64sync.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-265)

  Source: [dsssframe64sync.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-264) · [liquid.h:6711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6711) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_933ad44dc4c1b55c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6712 (liquid_dsp: dsssframe64sync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6712) · [LMX adapter: audio.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6681)

- [`audio\dsp\dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L12684)

  set the callback function

  **Call shape [`dsssframe64sync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L12684):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_set_callback(input__q input__callback)
  ```

  **C implementation:** [dsssframe64sync.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-211)

  Source: [dsssframe64sync.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-210) · [liquid.h:6687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6687) · [LMX adapter: audio.lm2:12676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12676)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ea4b7e9471d2f296).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6687 (liquid_dsp: dsssframe64sync_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6687) · [LMX adapter: audio.lm2:12676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12676)

- [`audio\dsp\dsssframe64sync_set_context`](../../docs/core_catalog/bindings/audio.lm2#L12697)

  set the user-defined data field (context)

  **Call shape [`dsssframe64sync_set_context`](../../docs/core_catalog/bindings/audio.lm2#L12697):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_set_context(input__q input__context)
  ```

  **C implementation:** [dsssframe64sync.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-219)

  Source: [dsssframe64sync.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-218) · [liquid.h:6689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6689) · [LMX adapter: audio.lm2:12689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12689)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aae6d3a918ac43b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6689 (liquid_dsp: dsssframe64sync_set_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6689) · [LMX adapter: audio.lm2:12689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12689)

- [`audio\dsp\dsssframe64sync_set_range`](../../docs/core_catalog/bindings/audio.lm2#L12659)

  set carrier offset search range

  **Call shape [`dsssframe64sync_set_range`](../../docs/core_catalog/bindings/audio.lm2#L12659):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_set_range(input__q input__dphi_max)
  ```

  **C implementation:** [dsssframe64sync.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-252)

  Source: [dsssframe64sync.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-251) · [liquid.h:6707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6707) · [LMX adapter: audio.lm2:12651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12651)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59ec3395c283e275).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6708 (liquid_dsp: dsssframe64sync_set_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6708) · [LMX adapter: audio.lm2:12651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12651)

- [`audio\dsp\dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L12671)

  set detection threshold

  **Call shape [`dsssframe64sync_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L12671):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframe64sync_set_threshold(input__q input__threshold)
  ```

  **C implementation:** [dsssframe64sync.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-239)

  Source: [dsssframe64sync.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframe64sync.c&lang=en#line-238) · [liquid.h:6700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6700) · [LMX adapter: audio.lm2:12663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12663)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51c03a81ea7db8f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6701 (liquid_dsp: dsssframe64sync_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6701) · [LMX adapter: audio.lm2:12663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12663)

- [`audio\dsp\dsssframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L12728)

  assemble a frame from an array of data

  **Call shape [`dsssframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L12728):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  **C implementation:** [dsssframegen.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-267)

  Source: [liquid.h:6603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6603) · [LMX adapter: audio.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12717) · [liquid.h:6608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6608) · [LMX adapter: audio.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12717)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4364d7069ea2676d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6608 (liquid_dsp: dsssframegen_assemble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6608) · [LMX adapter: audio.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12717)

- [`audio\dsp\dsssframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L30317)

  **Call shape [`dsssframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L30317):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_create(input__props)
  ```

  **C implementation:** [dsssframegen.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-106)

  Source: [liquid.h:6592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6592) · [LMX adapter: audio.lm2:30312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30312)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84024075c362a5f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6592 (liquid_dsp: dsssframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6592) · [LMX adapter: audio.lm2:30312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30312)

- [`audio\dsp\dsssframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6742)

  **Call shape [`dsssframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6742):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_destroy(input__q)
  ```

  **C implementation:** [dsssframegen.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-157)

  Source: [liquid.h:6593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6593) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0107d13502de1dc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6593 (liquid_dsp: dsssframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6593) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

- [`audio\dsp\dsssframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L6761)

  **Call shape [`dsssframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L6761):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_getframelen(input__q)
  ```

  **C implementation:** [dsssframegen.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-252)

  Source: [liquid.h:6601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6601) · [LMX adapter: audio.lm2:6756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6756)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62f8cf6c942cc406).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6601 (liquid_dsp: dsssframegen_getframelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6601) · [LMX adapter: audio.lm2:6756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6756)

- [`audio\dsp\dsssframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L12740)

  **Call shape [`dsssframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L12740):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_getprops(input__q input__props)
  ```

  **C implementation:** [dsssframegen.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-194)

  Source: [liquid.h:6596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6596) · [LMX adapter: audio.lm2:12733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12733)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75e8219948c65358).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6596 (liquid_dsp: dsssframegen_getprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6596) · [LMX adapter: audio.lm2:12733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12733)

- [`audio\dsp\dsssframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L6747)

  **Call shape [`dsssframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L6747):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_is_assembled(input__q)
  ```

  **C implementation:** [dsssframegen.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-189)

  Source: [liquid.h:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6595) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e986ae60dcf3f7d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6595 (liquid_dsp: dsssframegen_is_assembled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6595) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

- [`audio\dsp\dsssframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L6752)

  **Call shape [`dsssframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L6752):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_reset(input__q)
  ```

  **C implementation:** [dsssframegen.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-177)

  Source: [liquid.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6594) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e073789c307ffa62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6594 (liquid_dsp: dsssframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6594) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

- [`audio\dsp\dsssframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L12778)

  **Call shape [`dsssframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L12778):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_set_header_len(input__q input__len)
  ```

  **C implementation:** [dsssframegen.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-222)

  Source: [liquid.h:6598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6598) · [LMX adapter: audio.lm2:12771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12771)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5372d1d3e163851a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6598 (liquid_dsp: dsssframegen_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6598) · [LMX adapter: audio.lm2:12771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12771)

- [`audio\dsp\dsssframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L12746)

  **Call shape [`dsssframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L12746):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_set_header_props(input__q input__props)
  ```

  **C implementation:** [dsssframegen.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-234)

  Source: [liquid.h:6599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6599) · [LMX adapter: audio.lm2:12733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12733)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85a3ab0ddc5fe180).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6599 (liquid_dsp: dsssframegen_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6599) · [LMX adapter: audio.lm2:12733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12733)

- [`audio\dsp\dsssframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L12752)

  **Call shape [`dsssframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L12752):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_setprops(input__q input__props)
  ```

  **C implementation:** [dsssframegen.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-200)

  Source: [liquid.h:6597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6597) · [LMX adapter: audio.lm2:12733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12733)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61cd2a5d08815534).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6597 (liquid_dsp: dsssframegen_setprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6597) · [LMX adapter: audio.lm2:12733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12733)

- [`audio\dsp\dsssframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L12766)

  **Call shape [`dsssframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L12766):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframegen_write_samples(input__q input__buffer input__buffer_len)
  ```

  **C implementation:** [dsssframegen.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframegen.c&lang=en#line-305)

  Source: [liquid.h:6613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6613) · [LMX adapter: audio.lm2:12757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12757)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3523d705a9486a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6613 (liquid_dsp: dsssframegen_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6613) · [LMX adapter: audio.lm2:12757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12757)

- [`audio\dsp\dsssframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L15786)

  **Call shape [`dsssframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L15786):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_create(input__callback input__userdata)
  ```

  **C implementation:** [dsssframesync.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-106)

  Source: [liquid.h:6624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6624) · [LMX adapter: audio.lm2:15779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15779)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1324c2aec3e279ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6624 (liquid_dsp: dsssframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6624) · [LMX adapter: audio.lm2:15779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15779)

- [`audio\dsp\dsssframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L6804)

  **Call shape [`dsssframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L6804):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_debug_disable(input__q)
  ```

  **C implementation:** [dsssframesync.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-585)

  Source: [liquid.h:6636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6636) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e6f286b19db08c5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6636 (liquid_dsp: dsssframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6636) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

- [`audio\dsp\dsssframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L6809)

  **Call shape [`dsssframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L6809):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_debug_enable(input__q)
  ```

  **C implementation:** [dsssframesync.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-580)

  Source: [liquid.h:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6635) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b96d7347d6559b30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6635 (liquid_dsp: dsssframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6635) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

- [`audio\dsp\dsssframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L12790)

  **Call shape [`dsssframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L12790):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_debug_print(input__q input__filename)
  ```

  **C implementation:** [dsssframesync.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-590)

  Source: [liquid.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6637) · [LMX adapter: audio.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12783)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ad5b24ce64985bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6637 (liquid_dsp: dsssframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6637) · [LMX adapter: audio.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12783)

- [`audio\dsp\dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L12802)

  **Call shape [`dsssframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L12802):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_decode_header_soft(input__q input__soft)
  ```

  **C implementation:** [dsssframesync.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-237)

  Source: [liquid.h:6630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6630) · [LMX adapter: audio.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e7376f1e3b8e101).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6630 (liquid_dsp: dsssframesync_decode_header_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6630) · [LMX adapter: audio.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12795)

- [`audio\dsp\dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L12808)

  **Call shape [`dsssframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L12808):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_decode_payload_soft(input__q input__soft)
  ```

  **C implementation:** [dsssframesync.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-243)

  Source: [liquid.h:6631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6631) · [LMX adapter: audio.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12795)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd7c876d2b9b4995).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6631 (liquid_dsp: dsssframesync_decode_payload_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6631) · [LMX adapter: audio.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12795)

- [`audio\dsp\dsssframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6814)

  **Call shape [`dsssframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6814):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_destroy(input__q)
  ```

  **C implementation:** [dsssframesync.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-165)

  Source: [liquid.h:6625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6625) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5dc61bdfcda42068).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6625 (liquid_dsp: dsssframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6625) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

- [`audio\dsp\dsssframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L12834)

  **Call shape [`dsssframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L12834):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_execute(input__q input__x input__n)
  ```

  **C implementation:** [dsssframesync.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-266)

  Source: [liquid.h:6633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6633) · [LMX adapter: audio.lm2:12825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12825)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b6fe91b511fbd00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6633 (liquid_dsp: dsssframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6633) · [LMX adapter: audio.lm2:12825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12825)

- [`audio\dsp\dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6795)

  **Call shape [`dsssframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6795):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_get_framedatastats(input__q)
  ```

  **C implementation:** [dsssframesync.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-575)

  Source: [liquid.h:6638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6638) · [LMX adapter: audio.lm2:6790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98c57efe88dbd64d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6638 (liquid_dsp: dsssframesync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6638) · [LMX adapter: audio.lm2:6790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6790)

- [`audio\dsp\dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L6819)

  **Call shape [`dsssframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L6819):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_is_frame_open(input__q)
  ```

  **C implementation:** [dsssframesync.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-213)

  Source: [liquid.h:6628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6628) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb4f0385fd10e305).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6628 (liquid_dsp: dsssframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6628) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

- [`audio\dsp\dsssframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L6824)

  **Call shape [`dsssframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L6824):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_print(input__q)
  ```

  **C implementation:** [dsssframesync.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-190)

  Source: [liquid.h:6626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6626) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_08495a0517b3693e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6626 (liquid_dsp: dsssframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6626) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

- [`audio\dsp\dsssframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L6829)

  **Call shape [`dsssframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L6829):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_reset(input__q)
  ```

  **C implementation:** [dsssframesync.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-196)

  Source: [liquid.h:6627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6627) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e281a966b4c41609).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6627 (liquid_dsp: dsssframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6627) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

- [`audio\dsp\dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6834)

  **Call shape [`dsssframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L6834):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_reset_framedatastats(input__q)
  ```

  **C implementation:** [dsssframesync.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-570)

  Source: [liquid.h:6634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6634) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_176ca22e23271ad6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6634 (liquid_dsp: dsssframesync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6634) · [LMX adapter: audio.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6799)

- [`audio\dsp\dsssframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L12846)

  **Call shape [`dsssframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L12846):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_set_header_len(input__q input__len)
  ```

  **C implementation:** [dsssframesync.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-218)

  Source: [liquid.h:6629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6629) · [LMX adapter: audio.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7277e0ff0508e36c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6629 (liquid_dsp: dsssframesync_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6629) · [LMX adapter: audio.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12839)

- [`audio\dsp\dsssframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L12820)

  **Call shape [`dsssframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L12820):**

  ```lm2
  audio\dsp\liquid_dsp\dsssframesync_set_header_props(input__q input__props)
  ```

  **C implementation:** [dsssframesync.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdsssframesync.c&lang=en#line-249)

  Source: [liquid.h:6632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6632) · [LMX adapter: audio.lm2:12813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12813)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd48e0c4f3d8c82c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6632 (liquid_dsp: dsssframesync_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6632) · [LMX adapter: audio.lm2:12813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12813)

- [`audio\dsp\flexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L15364)

  assemble a frame from an array of data

  **Call shape [`flexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L15364):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  execute frame generator (create the frame)
  _payload_dec_len:   length of payload

  </details>

  **C implementation:** [flexframegen.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-343)

  Source: [flexframegen.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-338) · [liquid.h:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6229) · [LMX adapter: audio.lm2:15353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15353)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a451e34c310d8b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6234 (liquid_dsp: flexframegen_assemble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6234) · [LMX adapter: audio.lm2:15353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15353)

- [`audio\dsp\flexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L30337)

  create flexframegen object

  **Call shape [`flexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L30337):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_create(input__props)
  ```

  **C implementation:** [flexframegen.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-108)

  Source: [liquid.h:6197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6197) · [LMX adapter: audio.lm2:30331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30331) · [liquid.h:6199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6199) · [LMX adapter: audio.lm2:30331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30331)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_379a0326a4d8716e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6199 (liquid_dsp: flexframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6199) · [LMX adapter: audio.lm2:30331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30331)

- [`audio\dsp\flexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8636)

  destroy flexframegen object

  **Call shape [`flexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8636):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_destroy(input__q)
  ```

  **C implementation:** [flexframegen.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-153)

  Source: [liquid.h:6201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6201) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630) · [liquid.h:6202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6202) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84ca6c67101e0799).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6202 (liquid_dsp: flexframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6202) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630)

- [`audio\dsp\flexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8664)

  get length of assembled frame (samples)

  **Call shape [`flexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L8664):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_getframelen(input__q)
  ```

  <a id="worked-capi_a717cccd72a14c68"></a>
  **LMX example · `flexframegen_getframelen`**

  Compare the result of `flexframegen_getframelen` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\flexframegen_getframelen(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  get frame length (number of samples)

  </details>

  **C implementation:** [flexframegen.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-323)

  Source: [flexframegen.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-322) · [liquid.h:6226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6226) · [LMX adapter: audio.lm2:8658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8658)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a717cccd72a14c68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6227 (liquid_dsp: flexframegen_getframelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6227) · [LMX adapter: audio.lm2:8658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8658)

- [`audio\dsp\flexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L15377)

  get frame properties

  **Call shape [`flexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L15377):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_getprops(input__q input__props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get flexframegen properties

  </details>

  **C implementation:** [flexframegen.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-223)

  Source: [flexframegen.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-220) · [liquid.h:6213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6213) · [LMX adapter: audio.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d9dbb32d44b87c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6214 (liquid_dsp: flexframegen_getprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6214) · [LMX adapter: audio.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15369)

- [`audio\dsp\flexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L8642)

  Return flag indicating if frame is assembled or not

  **Call shape [`flexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L8642):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_is_assembled(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  is frame assembled?

  </details>

  **C implementation:** [flexframegen.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-215)

  Source: [flexframegen.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-214) · [liquid.h:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6210) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4801e6e52877fd36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6211 (liquid_dsp: flexframegen_is_assembled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6211) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630)

- [`audio\dsp\flexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8648)

  print flexframegen object internals

  **Call shape [`flexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L8648):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_print(input__q)
  ```

  **C implementation:** [flexframegen.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-174)

  Source: [flexframegen.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-173) · [liquid.h:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6204) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e0c626d05c05dea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6205 (liquid_dsp: flexframegen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6205) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630)

- [`audio\dsp\flexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8654)

  reset flexframegen object internals

  **Call shape [`flexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L8654):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_reset(input__q)
  ```

  **C implementation:** [flexframegen.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-203)

  Source: [flexframegen.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-202) · [liquid.h:6207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6207) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7534d434d3460b76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6208 (liquid_dsp: flexframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6208) · [LMX adapter: audio.lm2:8630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8630)

- [`audio\dsp\flexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L15420)

  set length of user-defined portion of header

  **Call shape [`flexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L15420):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_set_header_len(input__q input__len)
  ```

  **C implementation:** [flexframegen.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-262)

  Source: [liquid.h:6219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6219) · [LMX adapter: audio.lm2:15412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15412) · [liquid.h:6220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6220) · [LMX adapter: audio.lm2:15412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_080da2d983e95e8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6220 (liquid_dsp: flexframegen_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6220) · [LMX adapter: audio.lm2:15412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15412)

- [`audio\dsp\flexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L15384)

  set properties for header section

  **Call shape [`flexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L15384):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_set_header_props(input__q input__props)
  ```

  **C implementation:** [flexframegen.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-297)

  Source: [liquid.h:6222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6222) · [LMX adapter: audio.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15369) · [liquid.h:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6223) · [LMX adapter: audio.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30a107c0779dc173).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6223 (liquid_dsp: flexframegen_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6223) · [LMX adapter: audio.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15369)

- [`audio\dsp\flexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L15391)

  set frame properties

  **Call shape [`flexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L15391):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_setprops(input__q input__props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set flexframegen properties

  </details>

  **C implementation:** [flexframegen.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-234)

  Source: [flexframegen.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-231) · [liquid.h:6216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6216) · [LMX adapter: audio.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb5143e439b441e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6217 (liquid_dsp: flexframegen_setprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6217) · [LMX adapter: audio.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15369)

- [`audio\dsp\flexframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L15407)

  write samples of assembled frame, two samples at a time, returning '1' when frame is complete, '0' otherwise. Zeros will be written to the buffer if the frame is not assembled

  **Call shape [`flexframegen_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L15407):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegen_write_samples(input__q input__buffer input__buffer_len)
  ```

  **C implementation:** [flexframegen.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-408)

  Source: [liquid.h:6239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6239) · [LMX adapter: audio.lm2:15396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15396) · [liquid.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6245) · [LMX adapter: audio.lm2:15396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15396)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e99831494893d226).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6245 (liquid_dsp: flexframegen_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6245) · [LMX adapter: audio.lm2:15396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15396)

- [`audio\dsp\flexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L30327)

  **Call shape [`flexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L30327):**

  ```lm2
  audio\dsp\liquid_dsp\flexframegenprops_init_default(input__fgprops)
  ```

  **C implementation:** [flexframegen.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframegen.c&lang=en#line-58)

  Source: [liquid.h:6191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6191) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30322)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0375f08b17f95e9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6191 (liquid_dsp: flexframegenprops_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6191) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30322)

- [`audio\dsp\flexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L15798)

  create flexframesync object

  **Call shape [`flexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L15798):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_create(input__callback input__userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create flexframesync object

  </details>

  **C implementation:** [flexframesync.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-156)

  Source: [flexframesync.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-153) · [liquid.h:6253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6253) · [LMX adapter: audio.lm2:15790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f6fb66f1fb6dbdf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6256 (liquid_dsp: flexframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6256) · [LMX adapter: audio.lm2:15790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15790)

- [`audio\dsp\flexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8709)

  Disable debugging capabilities

  **Call shape [`flexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L8709):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_debug_disable(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  disable debugging

  </details>

  **C implementation:** [flexframesync.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-855)

  Source: [flexframesync.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-854) · [liquid.h:6304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6304) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_400361135f5aba29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6305 (liquid_dsp: flexframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6305) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

- [`audio\dsp\flexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8715)

  Enable debugging capabilities

  **Call shape [`flexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L8715):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  enable debugging

  </details>

  **C implementation:** [flexframesync.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-835)

  Source: [flexframesync.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-834) · [liquid.h:6301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6301) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c9466bb105dcd48e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6302 (liquid_dsp: flexframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6302) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

- [`audio\dsp\flexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L15433)

  Export debugging to particular file

  **Call shape [`flexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L15433):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_debug_print(input__q input__filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print debugging information

  </details>

  **C implementation:** [flexframesync.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-867)

  Source: [flexframesync.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-866) · [liquid.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6307) · [LMX adapter: audio.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15425)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6f789967fdbeb61).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6308 (liquid_dsp: flexframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6308) · [LMX adapter: audio.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15425)

- [`audio\dsp\flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L15446)

  enable or disable soft decoding of header

  **Call shape [`flexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L15446):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_decode_header_soft(input__q input__soft)
  ```

  **C implementation:** [flexframesync.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-343)

  Source: [liquid.h:6275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6275) · [LMX adapter: audio.lm2:15438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15438) · [liquid.h:6276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6276) · [LMX adapter: audio.lm2:15438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15438)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9d1fc4a2616707d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6276 (liquid_dsp: flexframesync_decode_header_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6276) · [LMX adapter: audio.lm2:15438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15438)

- [`audio\dsp\flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L15453)

  enable or disable soft decoding of payload

  **Call shape [`flexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L15453):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_decode_payload_soft(input__q input__soft)
  ```

  **C implementation:** [flexframesync.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-350)

  Source: [liquid.h:6279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6279) · [LMX adapter: audio.lm2:15438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15438) · [liquid.h:6280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6280) · [LMX adapter: audio.lm2:15438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15438)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98ba23ecf13a230a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6280 (liquid_dsp: flexframesync_decode_payload_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6280) · [LMX adapter: audio.lm2:15438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15438)

- [`audio\dsp\flexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8721)

  destroy frame synchronizer

  **Call shape [`flexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8721):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy frame synchronizer object, freeing all internal memory

  </details>

  **C implementation:** [flexframesync.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-244)

  Source: [flexframesync.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-243) · [liquid.h:6259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6259) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61f172e12d55ecc0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6260 (liquid_dsp: flexframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6260) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

- [`audio\dsp\flexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L15481)

  push samples through frame synchronizer

  **Call shape [`flexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L15481):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_execute(input__q input__x input__n)
  ```

  **C implementation:** [flexframesync.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-382)

  Source: [liquid.h:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6287) · [LMX adapter: audio.lm2:15471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15471) · [liquid.h:6291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6291) · [LMX adapter: audio.lm2:15471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15471)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66d73bd99ac2cc82).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6291 (liquid_dsp: flexframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6291) · [LMX adapter: audio.lm2:15471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15471)

- [`audio\dsp\flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8699)

  Get frame data statistics

  **Call shape [`flexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8699):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_get_framedatastats(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  retrieve frame data statistics

  </details>

  **C implementation:** [flexframesync.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-829)

  Source: [flexframesync.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-828) · [liquid.h:6298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6298) · [LMX adapter: audio.lm2:8693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8693)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a982c37d05b87e1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6299 (liquid_dsp: flexframesync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6299) · [LMX adapter: audio.lm2:8693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8693)

- [`audio\dsp\flexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L8727)

  has frame been detected?

  **Call shape [`flexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L8727):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_is_frame_open(input__q)
  ```

  **C implementation:** [flexframesync.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-309)

  Source: [liquid.h:6268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6268) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703) · [liquid.h:6269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6269) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67c3e0750b1bea66).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6269 (liquid_dsp: flexframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6269) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

- [`audio\dsp\flexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8733)

  print frame synchronizer internal properties

  **Call shape [`flexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L8733):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print frame synchronizer object internals

  </details>

  **C implementation:** [flexframesync.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-280)

  Source: [flexframesync.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-279) · [liquid.h:6262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6262) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_543caae709a1e1c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6263 (liquid_dsp: flexframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6263) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

- [`audio\dsp\flexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8739)

  reset frame synchronizer internal state

  **Call shape [`flexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L8739):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_reset(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset frame synchronizer object

  </details>

  **C implementation:** [flexframesync.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-287)

  Source: [flexframesync.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-286) · [liquid.h:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6265) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b9ff142b517538c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6266 (liquid_dsp: flexframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6266) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

- [`audio\dsp\flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8745)

  Reset frame data statistics

  **Call shape [`flexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L8745):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset frame data statistics

  </details>

  **C implementation:** [flexframesync.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-823)

  Source: [flexframesync.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-822) · [liquid.h:6295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6295) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a28f414e37364060).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6296 (liquid_dsp: flexframesync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6296) · [LMX adapter: audio.lm2:8703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8703)

- [`audio\dsp\flexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L15494)

  change length of user-defined region in header

  **Call shape [`flexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L15494):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_set_header_len(input__q input__len)
  ```

  **C implementation:** [flexframesync.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-314)

  Source: [liquid.h:6271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6271) · [LMX adapter: audio.lm2:15486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15486) · [liquid.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6272) · [LMX adapter: audio.lm2:15486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15486)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2cf1f8e86bc1433).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6272 (liquid_dsp: flexframesync_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6272) · [LMX adapter: audio.lm2:15486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15486)

- [`audio\dsp\flexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L15466)

  set properties for header section

  **Call shape [`flexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L15466):**

  ```lm2
  audio\dsp\liquid_dsp\flexframesync_set_header_props(input__q input__props)
  ```

  **C implementation:** [flexframesync.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fflexframesync.c&lang=en#line-357)

  Source: [liquid.h:6283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6283) · [LMX adapter: audio.lm2:15458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15458) · [liquid.h:6284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6284) · [LMX adapter: audio.lm2:15458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15458)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3888bf20976d3d34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6284 (liquid_dsp: flexframesync_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6284) · [LMX adapter: audio.lm2:15458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15458)

- [`audio\dsp\framedatastats_print`](../../docs/core_catalog/bindings/audio.lm2#L30382)

  print framedatastats object

  **Call shape [`framedatastats_print`](../../docs/core_catalog/bindings/audio.lm2#L30382):**

  ```lm2
  audio\dsp\liquid_dsp\framedatastats_print(input__stats)
  ```

  **C implementation:** [framedatastats.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframedatastats.c&lang=en#line-51)

  Source: [framedatastats.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframedatastats.c&lang=en#line-50) · [liquid.h:5794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5794) · [LMX adapter: audio.lm2:30376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c42090331b51e284).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5795 (liquid_dsp: framedatastats_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5795) · [LMX adapter: audio.lm2:30376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30376)

- [`audio\dsp\framedatastats_reset`](../../docs/core_catalog/bindings/audio.lm2#L30388)

  reset framedatastats object

  **Call shape [`framedatastats_reset`](../../docs/core_catalog/bindings/audio.lm2#L30388):**

  ```lm2
  audio\dsp\liquid_dsp\framedatastats_reset(input__stats)
  ```

  **C implementation:** [framedatastats.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframedatastats.c&lang=en#line-38)

  Source: [framedatastats.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframedatastats.c&lang=en#line-37) · [liquid.h:5791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5791) · [LMX adapter: audio.lm2:30376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b003c17152da2437).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5792 (liquid_dsp: framedatastats_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5792) · [LMX adapter: audio.lm2:30376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30376)

- [`audio\dsp\framegen64_copy`](../../docs/core_catalog/bindings/audio.lm2#L9322)

  Copy frame generator object

  **Call shape [`framegen64_copy`](../../docs/core_catalog/bindings/audio.lm2#L9322):**

  ```lm2
  audio\dsp\liquid_dsp\framegen64_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [framegen64.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=en#line-90)

  Source: [framegen64.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=en#line-89) · [liquid.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6067) · [LMX adapter: audio.lm2:9316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9316)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40bce3c489854aed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6068 (liquid_dsp: framegen64_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6068) · [LMX adapter: audio.lm2:9316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9316)

- [`audio\dsp\framegen64_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93eda03a1eacaa7a)

  Create frame generator

  **Call form `framegen64_create`:** C99 f() does not establish the argument contract

  **C implementation:** [framegen64.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=en#line-50)

  Source: [liquid.h:6064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6064) · [LMX description: acoustic_liquid_dsp.lmx:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1289) · [liquid.h:6065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6065) · [LMX description: acoustic_liquid_dsp.lmx:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1289)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93eda03a1eacaa7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6065 (liquid_dsp: framegen64_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6065) · [LMX description: acoustic_liquid_dsp.lmx:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1289)

- [`audio\dsp\framegen64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9332)

  Destroy frame generator, freeing all internal memory

  **Call shape [`framegen64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9332):**

  ```lm2
  audio\dsp\liquid_dsp\framegen64_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy framegen64 object

  </details>

  **C implementation:** [framegen64.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=en#line-101)

  Source: [framegen64.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=en#line-100) · [liquid.h:6070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6070) · [LMX adapter: audio.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9326)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e6d66c3bcf9e9d1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6071 (liquid_dsp: framegen64_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6071) · [LMX adapter: audio.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9326)

- [`audio\dsp\framegen64_execute`](../../docs/core_catalog/bindings/audio.lm2#L15669)

  Generate frame given input header and payload fields

  **Call shape [`framegen64_execute`](../../docs/core_catalog/bindings/audio.lm2#L15669):**

  ```lm2
  audio\dsp\liquid_dsp\framegen64_execute(input__q input__header input__payload input__frame)
  ```

  **C implementation:** [framegen64.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=en#line-149)

  Source: [liquid.h:6076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6076) · [LMX adapter: audio.lm2:15658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15658) · [liquid.h:6081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6081) · [LMX adapter: audio.lm2:15658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15658)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41956fe6dcf4bbe5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6081 (liquid_dsp: framegen64_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6081) · [LMX adapter: audio.lm2:15658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15658)

- [`audio\dsp\framegen64_print`](../../docs/core_catalog/bindings/audio.lm2#L9338)

  print frame generator internal properties

  **Call shape [`framegen64_print`](../../docs/core_catalog/bindings/audio.lm2#L9338):**

  ```lm2
  audio\dsp\liquid_dsp\framegen64_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print framegen64 object internals

  </details>

  **C implementation:** [framegen64.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=en#line-114)

  Source: [framegen64.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframegen64.c&lang=en#line-113) · [liquid.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6073) · [LMX adapter: audio.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9326)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5db4cf5223548900).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6074 (liquid_dsp: framegen64_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6074) · [LMX adapter: audio.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9326)

- [`audio\dsp\framesync64_copy`](../../docs/core_catalog/bindings/audio.lm2#L9361)

  Copy frame synchronizer object

  **Call shape [`framesync64_copy`](../../docs/core_catalog/bindings/audio.lm2#L9361):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [framesync64.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-138)

  Source: [framesync64.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-137) · [liquid.h:6096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6096) · [LMX adapter: audio.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98c33a46c7ead41c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6097 (liquid_dsp: framesync64_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6097) · [LMX adapter: audio.lm2:9355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9355)

- [`audio\dsp\framesync64_create`](../../docs/core_catalog/bindings/audio.lm2#L15810)

  create framesync64 object

  **Call shape [`framesync64_create`](../../docs/core_catalog/bindings/audio.lm2#L15810):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_create(input__callback input__userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create framesync64 object

  </details>

  **C implementation:** [framesync64.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-79)

  Source: [framesync64.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-76) · [liquid.h:6090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6090) · [LMX adapter: audio.lm2:15802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41ba6446aadd75f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6093 (liquid_dsp: framesync64_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6093) · [LMX adapter: audio.lm2:15802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15802)

- [`audio\dsp\framesync64_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L9407)

  DEPRECATED: disable debugging

  **Call shape [`framesync64_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L9407):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_debug_disable(input__q)
  ```

  **C implementation:** [framesync64.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-300)

  Source: [framesync64.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-299) · [liquid.h:6126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6126) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02d5c807150c0e1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6126 (liquid_dsp: framesync64_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6126) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

- [`audio\dsp\framesync64_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L9413)

  DEPRECATED: enable debugging

  **Call shape [`framesync64_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L9413):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_debug_enable(input__q)
  ```

  **C implementation:** [framesync64.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-294)

  Source: [framesync64.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-293) · [liquid.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6122) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb9934d8294868da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6122 (liquid_dsp: framesync64_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6122) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

- [`audio\dsp\framesync64_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L15682)

  DEPRECATED: print debugging information

  **Call shape [`framesync64_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L15682):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_debug_print(input__q input__filename)
  ```

  **C implementation:** [framesync64.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-306)

  Source: [framesync64.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-305) · [liquid.h:6130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6130) · [LMX adapter: audio.lm2:15674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d37ec2ea8985bc2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6130 (liquid_dsp: framesync64_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6130) · [LMX adapter: audio.lm2:15674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15674)

- [`audio\dsp\framesync64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9419)

  Destroy frame synchronizer, freeing all internal memory

  **Call shape [`framesync64_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9419):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy frame synchronizer object, freeing all internal memory

  </details>

  **C implementation:** [framesync64.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-173)

  Source: [framesync64.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-172) · [liquid.h:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6099) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_64a803167482c02e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6100 (liquid_dsp: framesync64_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6100) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

- [`audio\dsp\framesync64_execute`](../../docs/core_catalog/bindings/audio.lm2#L15762)

  Push samples through frame synchronizer

  **Call shape [`framesync64_execute`](../../docs/core_catalog/bindings/audio.lm2#L15762):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_execute(input__q input__x input__n)
  ```

  **C implementation:** [framesync64.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-229)

  Source: [liquid.h:6114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6114) · [LMX adapter: audio.lm2:15752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15752) · [liquid.h:6118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6118) · [LMX adapter: audio.lm2:15752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15752)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8fead89d1d8e4651).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6118 (liquid_dsp: framesync64_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6118) · [LMX adapter: audio.lm2:15752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15752)

- [`audio\dsp\framesync64_get_filename`](../../docs/core_catalog/bindings/audio.lm2#L9371)

  get name of last file written

  **Call shape [`framesync64_get_filename`](../../docs/core_catalog/bindings/audio.lm2#L9371):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_filename(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get name of last debugging file written

  </details>

  **C implementation:** [framesync64.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-368)

  Source: [framesync64.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-367) · [liquid.h:6146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6146) · [LMX adapter: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9365)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bdadcc6e8a311a2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6147 (liquid_dsp: framesync64_get_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6147) · [LMX adapter: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9365)

- [`audio\dsp\framesync64_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L9397)

  Get frame data statistics

  **Call shape [`framesync64_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L9397):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_framedatastats(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  retrieve frame data statistics

  </details>

  **C implementation:** [framesync64.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-380)

  Source: [framesync64.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-379) · [liquid.h:6168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6168) · [LMX adapter: audio.lm2:9391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9391)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f49b4913919d1e06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6169 (liquid_dsp: framesync64_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6169) · [LMX adapter: audio.lm2:9391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9391)

- [`audio\dsp\framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/audio.lm2#L9447)

  get number of files exported

  **Call shape [`framesync64_get_num_files_exported`](../../docs/core_catalog/bindings/audio.lm2#L9447):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_num_files_exported(input__q)
  ```

  **C implementation:** [framesync64.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-362)

  Source: [framesync64.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-361) · [liquid.h:6143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6143) · [LMX adapter: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9441)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9af6c1b259c019eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6144 (liquid_dsp: framesync64_get_num_files_exported)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6144) · [LMX adapter: audio.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9441)

- [`audio\dsp\framesync64_get_prefix`](../../docs/core_catalog/bindings/audio.lm2#L9377)

  get prefix for exporting debugging files

  **Call shape [`framesync64_get_prefix`](../../docs/core_catalog/bindings/audio.lm2#L9377):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_prefix(input__q)
  ```

  **C implementation:** [framesync64.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-356)

  Source: [framesync64.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-355) · [liquid.h:6140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6140) · [LMX adapter: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9365)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ead5ff7d89b095e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6141 (liquid_dsp: framesync64_get_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6141) · [LMX adapter: audio.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9365)

- [`audio\dsp\framesync64_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9387)

  Get frame detection threshold

  **Call shape [`framesync64_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9387):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_get_threshold(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get detection threshold

  </details>

  **C implementation:** [framesync64.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-313)

  Source: [framesync64.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-312) · [liquid.h:6149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6149) · [LMX adapter: audio.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9381)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e93b6d313194f1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6150 (liquid_dsp: framesync64_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6150) · [LMX adapter: audio.lm2:9381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9381)

- [`audio\dsp\framesync64_print`](../../docs/core_catalog/bindings/audio.lm2#L9425)

  Print frame synchronizer internal properties

  **Call shape [`framesync64_print`](../../docs/core_catalog/bindings/audio.lm2#L9425):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print frame synchronizer object internals

  </details>

  **C implementation:** [framesync64.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-191)

  Source: [framesync64.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-190) · [liquid.h:6102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6102) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3b66b222b669e8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6103 (liquid_dsp: framesync64_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6103) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

- [`audio\dsp\framesync64_reset`](../../docs/core_catalog/bindings/audio.lm2#L9431)

  Reset frame synchronizer internal state

  **Call shape [`framesync64_reset`](../../docs/core_catalog/bindings/audio.lm2#L9431):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_reset(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset frame synchronizer object

  </details>

  **C implementation:** [framesync64.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-202)

  Source: [framesync64.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-201) · [liquid.h:6105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6105) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6484475a513d776f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6106 (liquid_dsp: framesync64_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6106) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

- [`audio\dsp\framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L9437)

  Reset frame data statistics

  **Call shape [`framesync64_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L9437):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset frame data statistics

  </details>

  **C implementation:** [framesync64.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-374)

  Source: [framesync64.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-373) · [liquid.h:6165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6165) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_146665b7e8c03058).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6166 (liquid_dsp: framesync64_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6166) · [LMX adapter: audio.lm2:9401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9401)

- [`audio\dsp\framesync64_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L15734)

  Set the callback function

  **Call shape [`framesync64_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L15734):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_callback(input__q input__callback)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set the callback function

  </details>

  **C implementation:** [framesync64.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-210)

  Source: [framesync64.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-209) · [liquid.h:6108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6108) · [LMX adapter: audio.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_687fe70ce62297ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6109 (liquid_dsp: framesync64_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6109) · [LMX adapter: audio.lm2:15726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15726)

- [`audio\dsp\framesync64_set_prefix`](../../docs/core_catalog/bindings/audio.lm2#L15694)

  set prefix for exporting debugging files, default: "framesync64"

  **Call shape [`framesync64_set_prefix`](../../docs/core_catalog/bindings/audio.lm2#L15694):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_prefix(input__q input__prefix)
  ```

  **C implementation:** [framesync64.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-335)

  Source: [framesync64.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-332) · [liquid.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6134) · [LMX adapter: audio.lm2:15686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15686)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48bdf9cf8005a6cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6137 (liquid_dsp: framesync64_set_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6137) · [LMX adapter: audio.lm2:15686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15686)

- [`audio\dsp\framesync64_set_range`](../../docs/core_catalog/bindings/audio.lm2#L15709)

  Set carrier frequency offset detection range. This allows detection and acquisition of the frame over a wider or narrower range of frequency offsets. Increasing this value allows for a larger offset, but with a higher computational cost, and the potential for a larger false alarm rate.

  **Call shape [`framesync64_set_range`](../../docs/core_catalog/bindings/audio.lm2#L15709):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_range(input__q input__range)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set detection range

  </details>

  **C implementation:** [framesync64.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-326)

  Source: [framesync64.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-325) · [liquid.h:6157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6157) · [LMX adapter: audio.lm2:15699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a50f6be814e8e09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6163 (liquid_dsp: framesync64_set_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6163) · [LMX adapter: audio.lm2:15699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15699)

- [`audio\dsp\framesync64_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L15721)

  Set frame detection threshold

  **Call shape [`framesync64_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L15721):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_threshold(input__q input__threshold)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set detection threshold

  </details>

  **C implementation:** [framesync64.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-319)

  Source: [framesync64.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-318) · [liquid.h:6152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6152) · [LMX adapter: audio.lm2:15713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16ac8c16da9e4f11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6155 (liquid_dsp: framesync64_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6155) · [LMX adapter: audio.lm2:15713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15713)

- [`audio\dsp\framesync64_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L15747)

  Set the user-defined data field

  **Call shape [`framesync64_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L15747):**

  ```lm2
  audio\dsp\liquid_dsp\framesync64_set_userdata(input__q input__userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set the user-defined data field (context)

  </details>

  **C implementation:** [framesync64.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-218)

  Source: [framesync64.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesync64.c&lang=en#line-217) · [liquid.h:6111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6111) · [LMX adapter: audio.lm2:15739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15739)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9932219d7460da2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6112 (liquid_dsp: framesync64_set_userdata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6112) · [LMX adapter: audio.lm2:15739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15739)

- [`audio\dsp\framesyncstats_init_default`](../../docs/core_catalog/bindings/audio.lm2#L30400)

  initialize framesyncstats object on default

  **Call shape [`framesyncstats_init_default`](../../docs/core_catalog/bindings/audio.lm2#L30400):**

  ```lm2
  audio\dsp\liquid_dsp\framesyncstats_init_default(input__stats)
  ```

  **C implementation:** [framesyncstats.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesyncstats.c&lang=en#line-56)

  Source: [framesyncstats.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesyncstats.c&lang=en#line-55) · [liquid.h:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5776) · [LMX adapter: audio.lm2:30393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c252a9281e6843a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5777 (liquid_dsp: framesyncstats_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5777) · [LMX adapter: audio.lm2:30393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30393)

- [`audio\dsp\framesyncstats_print`](../../docs/core_catalog/bindings/audio.lm2#L30407)

  print framesyncstats object

  **Call shape [`framesyncstats_print`](../../docs/core_catalog/bindings/audio.lm2#L30407):**

  ```lm2
  audio\dsp\liquid_dsp\framesyncstats_print(input__stats)
  ```

  **C implementation:** [framesyncstats.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesyncstats.c&lang=en#line-62)

  Source: [framesyncstats.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fframesyncstats.c&lang=en#line-61) · [liquid.h:5779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5779) · [LMX adapter: audio.lm2:30393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9654f65796e4dd8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5780 (liquid_dsp: framesyncstats_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5780) · [LMX adapter: audio.lm2:30393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30393)

<a id="family-dsp-ofdm"></a>
### OFDM frames

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_M`, `_p` | OFDM subcarrier count and an array of `_M` subcarrier assignments: null, pilot or data. |
| `_cp_len`, `_taper_len` | Cyclic-prefix and taper lengths in samples. |
| `_header`, `_payload`, `_payload_len`, `_props`, `_fgprops` | Header, payload bytes and length, coding/frame-format settings. |
| `_x`, `_y`, `_buf`, `_n`, `_len` | Complex-sample buffers; one symbol includes `_M + _cp_len` samples. |
| `_callback`, `_userdata`, `_cfo` | Reception callback with user data; `_cfo` sets carrier offset correction. |

- [`audio\dsp\ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L18898)

  Assemble a frame from an array of data (NULL pointers will use random data)

  **Call shape [`ofdmflexframegen_assemble`](../../docs/core_catalog/bindings/audio.lm2#L18898):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_assemble(input__q input__header input__payload input__payload_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  assemble a frame from an array of data (NULL pointers will use random data)

  </details>

  **C implementation:** [ofdmflexframegen.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-392)

  Source: [ofdmflexframegen.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-387) · [liquid.h:6775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6775) · [LMX adapter: audio.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18887)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cbd0a1c7605055f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6780 (liquid_dsp: ofdmflexframegen_assemble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6780) · [LMX adapter: audio.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18887)

- [`audio\dsp\ofdmflexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L27901)

  Create OFDM flexible framing generator object

  **Call shape [`ofdmflexframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L27901):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_create(input__M input__cp_len input__taper_len input__p input__fgprops)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create OFDM flexible framing generator object

  </details>

  **C implementation:** [ofdmflexframegen.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-148)

  Source: [ofdmflexframegen.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-142) · [liquid.h:6732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6732) · [LMX adapter: audio.lm2:27889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27889)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0549607fe2fe51b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6738 (liquid_dsp: ofdmflexframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6738) · [LMX adapter: audio.lm2:27889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27889)

- [`audio\dsp\ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29192)

  Destroy ofdmflexframegen object

  **Call shape [`ofdmflexframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29192):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_destroy(input__q)
  ```

  **C implementation:** [ofdmflexframegen.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-223)

  Source: [liquid.h:6744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6744) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186) · [liquid.h:6745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6745) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f98f1cfc2f71a99b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6745 (liquid_dsp: ofdmflexframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6745) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186)

- [`audio\dsp\ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L29220)

  Get length of frame (symbols)

  **Call shape [`ofdmflexframegen_getframelen`](../../docs/core_catalog/bindings/audio.lm2#L29220):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_getframelen(input__q)
  ```

  <a id="worked-capi_83facd59b72c0fe4"></a>
  **LMX example · `ofdmflexframegen_getframelen`**

  Compare the result of `ofdmflexframegen_getframelen` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\ofdmflexframegen_getframelen(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  get length of frame (symbols)

  </details>

  **C implementation:** [ofdmflexframegen.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-375)

  Source: [ofdmflexframegen.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-373) · [liquid.h:6772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6772) · [LMX adapter: audio.lm2:29214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29214)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83facd59b72c0fe4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6773 (liquid_dsp: ofdmflexframegen_getframelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6773) · [LMX adapter: audio.lm2:29214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29214)

- [`audio\dsp\ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L18926)

  Get frame generator properties

  **Call shape [`ofdmflexframegen_getprops`](../../docs/core_catalog/bindings/audio.lm2#L18926):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_getprops(input__q input__props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get ofdmflexframegen properties

  </details>

  **C implementation:** [ofdmflexframegen.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-285)

  Source: [ofdmflexframegen.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-282) · [liquid.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6756) · [LMX adapter: audio.lm2:18918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9cee583588dc2c19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6757 (liquid_dsp: ofdmflexframegen_getprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6757) · [LMX adapter: audio.lm2:18918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18918)

- [`audio\dsp\ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L29198)

  Return flag indicating if frame is currently assembled

  **Call shape [`ofdmflexframegen_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L29198):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_is_assembled(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  is frame assembled?

  </details>

  **C implementation:** [ofdmflexframegen.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-264)

  Source: [ofdmflexframegen.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-263) · [liquid.h:6753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6753) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_472821ec4b5bb10d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6754 (liquid_dsp: ofdmflexframegen_is_assembled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6754) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186)

- [`audio\dsp\ofdmflexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L29204)

  Print parameters, properties, etc.

  **Call shape [`ofdmflexframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L29204):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_print(input__q)
  ```

  **C implementation:** [ofdmflexframegen.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-269)

  Source: [liquid.h:6747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6747) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186) · [liquid.h:6748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6748) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_baa6667aa07384fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6748 (liquid_dsp: ofdmflexframegen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6748) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186)

- [`audio\dsp\ofdmflexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L29210)

  Reset ofdmflexframegen object internals

  **Call shape [`ofdmflexframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L29210):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_reset(input__q)
  ```

  **C implementation:** [ofdmflexframegen.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-247)

  Source: [liquid.h:6750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6750) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186) · [liquid.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6751) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_898e8bd50746d38e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6751 (liquid_dsp: ofdmflexframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6751) · [LMX adapter: audio.lm2:29186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29186)

- [`audio\dsp\ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L18953)

  Set user-defined header length

  **Call shape [`ofdmflexframegen_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L18953):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_set_header_len(input__q input__len)
  ```

  **C implementation:** [ofdmflexframegen.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-317)

  Source: [liquid.h:6764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6764) · [LMX adapter: audio.lm2:18945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18945) · [liquid.h:6765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6765) · [LMX adapter: audio.lm2:18945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18945)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0de6de26209dc00b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6765 (liquid_dsp: ofdmflexframegen_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6765) · [LMX adapter: audio.lm2:18945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18945)

- [`audio\dsp\ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L18933)

  Set user-defined header properties

  **Call shape [`ofdmflexframegen_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L18933):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_set_header_props(input__q input__props)
  ```

  **C implementation:** [ofdmflexframegen.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-350)

  Source: [liquid.h:6768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6768) · [LMX adapter: audio.lm2:18918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18918) · [liquid.h:6769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6769) · [LMX adapter: audio.lm2:18918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_95d5ecae8932a104).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6769 (liquid_dsp: ofdmflexframegen_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6769) · [LMX adapter: audio.lm2:18918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18918)

- [`audio\dsp\ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L18940)

  Set frame generator properties

  **Call shape [`ofdmflexframegen_setprops`](../../docs/core_catalog/bindings/audio.lm2#L18940):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_setprops(input__q input__props)
  ```

  **C implementation:** [ofdmflexframegen.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-293)

  Source: [liquid.h:6760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6760) · [LMX adapter: audio.lm2:18918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18918) · [liquid.h:6761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6761) · [LMX adapter: audio.lm2:18918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_276aa714121ade5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6761 (liquid_dsp: ofdmflexframegen_setprops)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6761) · [LMX adapter: audio.lm2:18918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18918)

- [`audio\dsp\ofdmflexframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L18913)

  Write samples of assembled frame

  **Call shape [`ofdmflexframegen_write`](../../docs/core_catalog/bindings/audio.lm2#L18913):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegen_write(input__q input__buf input__buf_len)
  ```

  **C implementation:** [ofdmflexframegen.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-451)

  Source: [liquid.h:6785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6785) · [LMX adapter: audio.lm2:18903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18903) · [liquid.h:6789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6789) · [LMX adapter: audio.lm2:18903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14576559d57b8b7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6789 (liquid_dsp: ofdmflexframegen_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6789) · [LMX adapter: audio.lm2:18903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18903)

- [`audio\dsp\ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L30438)

  **Call shape [`ofdmflexframegenprops_init_default`](../../docs/core_catalog/bindings/audio.lm2#L30438):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframegenprops_init_default(input__props)
  ```

  **C implementation:** [ofdmflexframegen.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframegen.c&lang=en#line-69)

  Source: [liquid.h:6730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6730) · [LMX adapter: audio.lm2:30433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_08aff5bd6dbb2cee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6730 (liquid_dsp: ofdmflexframegenprops_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6730) · [LMX adapter: audio.lm2:30433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30433)

- [`audio\dsp\ofdmflexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L27865)

  create OFDM flexible framing synchronizer object

  **Call shape [`ofdmflexframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L27865):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_create(input__M input__cp_len input__taper_len input__p input__callback input__userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create ofdmflexframesync object

  </details>

  **C implementation:** [ofdmflexframesync.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-139)

  Source: [ofdmflexframesync.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-132) · [liquid.h:6797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6797) · [LMX adapter: audio.lm2:27851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2676a9a92898a4d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6804 (liquid_dsp: ofdmflexframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6804) · [LMX adapter: audio.lm2:27851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27851)

- [`audio\dsp\ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L29281)

  Disable debugging of frame synchronizer object

  **Call shape [`ofdmflexframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L29281):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_debug_disable(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  disable debugging for internal ofdm frame synchronizer

  </details>

  **C implementation:** [ofdmflexframesync.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-422)

  Source: [ofdmflexframesync.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-421) · [liquid.h:6868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6868) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1962c2a7203fec1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6869 (liquid_dsp: ofdmflexframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6869) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

- [`audio\dsp\ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L29287)

  Enable debugging of frame synchronizer object

  **Call shape [`ofdmflexframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L29287):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  debugging methods

  enable debugging for internal ofdm frame synchronizer

  </details>

  **C implementation:** [ofdmflexframesync.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-416)

  Source: [ofdmflexframesync.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-411) · [liquid.h:6865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6865) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7d7d3106cd9bc78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6866 (liquid_dsp: ofdmflexframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6866) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

- [`audio\dsp\ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L18966)

  Export debugging data to file

  **Call shape [`ofdmflexframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L18966):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_debug_print(input__q input__filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print debugging file for internal ofdm frame synchronizer

  </details>

  **C implementation:** [ofdmflexframesync.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-428)

  Source: [ofdmflexframesync.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-427) · [liquid.h:6871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6871) · [LMX adapter: audio.lm2:18958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18958)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b44a107611b946df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6872 (liquid_dsp: ofdmflexframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6872) · [LMX adapter: audio.lm2:18958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18958)

- [`audio\dsp\ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L19005)

  Decode header field (soft-decision decoding)

  **Call shape [`ofdmflexframesync_decode_header_soft`](../../docs/core_catalog/bindings/audio.lm2#L19005):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_decode_header_soft(input__q input__soft)
  ```

  **C implementation:** [ofdmflexframesync.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-285)

  Source: [liquid.h:6821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6821) · [LMX adapter: audio.lm2:18997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18997) · [liquid.h:6822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6822) · [LMX adapter: audio.lm2:18997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18997)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4cf3a8a16c00489).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6822 (liquid_dsp: ofdmflexframesync_decode_header_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6822) · [LMX adapter: audio.lm2:18997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18997)

- [`audio\dsp\ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L19012)

  Decode payload field (soft-decision decoding)

  **Call shape [`ofdmflexframesync_decode_payload_soft`](../../docs/core_catalog/bindings/audio.lm2#L19012):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_decode_payload_soft(input__q input__soft)
  ```

  **C implementation:** [ofdmflexframesync.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-292)

  Source: [liquid.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6825) · [LMX adapter: audio.lm2:18997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18997) · [liquid.h:6826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6826) · [LMX adapter: audio.lm2:18997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18997)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bbf7d63a3eaf5b43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6826 (liquid_dsp: ofdmflexframesync_decode_payload_soft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6826) · [LMX adapter: audio.lm2:18997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18997)

- [`audio\dsp\ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29293)

  Destroy ofdmflexframesync object

  **Call shape [`ofdmflexframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29293):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_destroy(input__q)
  ```

  **C implementation:** [ofdmflexframesync.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-215)

  Source: [liquid.h:6811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6811) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275) · [liquid.h:6812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6812) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1877affa93198586).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6812 (liquid_dsp: ofdmflexframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6812) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

- [`audio\dsp\ofdmflexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19040)

  Process a block of samples through the frame synchronizer

  **Call shape [`ofdmflexframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19040):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_execute(input__q input__x input__n)
  ```

  **C implementation:** [ofdmflexframesync.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-365)

  Source: [liquid.h:6845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6845) · [LMX adapter: audio.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19030) · [liquid.h:6846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6846) · [LMX adapter: audio.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19030)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e896d52e2fe119ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6846 (liquid_dsp: ofdmflexframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6846) · [LMX adapter: audio.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19030)

- [`audio\dsp\ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L29255)

  query the received carrier offset estimate

  **Call shape [`ofdmflexframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L29255):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_get_cfo(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  received carrier frequency offset

  </details>

  **C implementation:** [ofdmflexframesync.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-384)

  Source: [ofdmflexframesync.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-383) · [liquid.h:6853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6853) · [LMX adapter: audio.lm2:29249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29249)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_763a808f6463ae6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6854 (liquid_dsp: ofdmflexframesync_get_cfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6854) · [LMX adapter: audio.lm2:29249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29249)

- [`audio\dsp\ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L29271)

  Get frame data statistics

  **Call shape [`ofdmflexframesync_get_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L29271):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_get_framedatastats(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  retrieve frame data statistics

  </details>

  **C implementation:** [ofdmflexframesync.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-396)

  Source: [ofdmflexframesync.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-395) · [liquid.h:6859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6859) · [LMX adapter: audio.lm2:29265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29265)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af01140a5c6c1e57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6860 (liquid_dsp: ofdmflexframesync_get_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6860) · [LMX adapter: audio.lm2:29265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29265)

- [`audio\dsp\ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L29261)

  query the received signal strength indication

  **Call shape [`ofdmflexframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L29261):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_get_rssi(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  query methods

  received signal strength indication

  </details>

  **C implementation:** [ofdmflexframesync.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-378)

  Source: [ofdmflexframesync.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-373) · [liquid.h:6850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6850) · [LMX adapter: audio.lm2:29249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29249)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f61acbcf886c5f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6851 (liquid_dsp: ofdmflexframesync_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6851) · [LMX adapter: audio.lm2:29249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29249)

- [`audio\dsp\ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L29299)

  Return flag indicating if frame is "open" (actively being received)

  **Call shape [`ofdmflexframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L29299):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_is_frame_open(input__q)
  ```

  **C implementation:** [ofdmflexframesync.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-359)

  Source: [liquid.h:6842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6842) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275) · [liquid.h:6843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6843) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab40e0334f84c069).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6843 (liquid_dsp: ofdmflexframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6843) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

- [`audio\dsp\ofdmflexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L29305)

  Print parameters, properties, etc.

  **Call shape [`ofdmflexframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L29305):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_print(input__q)
  ```

  **C implementation:** [ofdmflexframesync.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-238)

  Source: [liquid.h:6814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6814) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275) · [liquid.h:6815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6815) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_365ec4448fed7dba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6815 (liquid_dsp: ofdmflexframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6815) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

- [`audio\dsp\ofdmflexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L29311)

  Reset frame synchronizer object internal state

  **Call shape [`ofdmflexframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L29311):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_reset(input__q)
  ```

  **C implementation:** [ofdmflexframesync.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-322)

  Source: [liquid.h:6833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6833) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275) · [liquid.h:6834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6834) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0e88958e9e90cb0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6834 (liquid_dsp: ofdmflexframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6834) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

- [`audio\dsp\ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L29317)

  Reset frame data statistics

  **Call shape [`ofdmflexframesync_reset_framedatastats`](../../docs/core_catalog/bindings/audio.lm2#L29317):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_reset_framedatastats(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset frame data statistics

  </details>

  **C implementation:** [ofdmflexframesync.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-390)

  Source: [ofdmflexframesync.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-389) · [liquid.h:6856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6856) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_040af0497d448550).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6857 (liquid_dsp: ofdmflexframesync_reset_framedatastats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6857) · [LMX adapter: audio.lm2:29275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29275)

- [`audio\dsp\ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L18992)

  Set the user-defined callback function

  **Call shape [`ofdmflexframesync_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L18992):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_callback(input__q input__callback)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set the callback

  </details>

  **C implementation:** [ofdmflexframesync.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-344)

  Source: [ofdmflexframesync.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-343) · [liquid.h:6836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6836) · [LMX adapter: audio.lm2:18984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87b416484d77b572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6837 (liquid_dsp: ofdmflexframesync_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6837) · [LMX adapter: audio.lm2:18984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18984)

- [`audio\dsp\ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L18979)

  set the received carrier offset estimate

  **Call shape [`ofdmflexframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L18979):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_cfo(input__q input__cfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set methods

  received carrier frequency offset

  </details>

  **C implementation:** [ofdmflexframesync.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-406)

  Source: [ofdmflexframesync.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-401) · [liquid.h:6862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6862) · [LMX adapter: audio.lm2:18971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18971)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b8e6212099ae5c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6863 (liquid_dsp: ofdmflexframesync_set_cfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6863) · [LMX adapter: audio.lm2:18971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18971)

- [`audio\dsp\ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L19066)

  Set user-defined header length

  **Call shape [`ofdmflexframesync_set_header_len`](../../docs/core_catalog/bindings/audio.lm2#L19066):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_header_len(input__q input__len)
  ```

  **C implementation:** [ofdmflexframesync.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-251)

  Source: [liquid.h:6817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6817) · [LMX adapter: audio.lm2:19058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19058) · [liquid.h:6818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6818) · [LMX adapter: audio.lm2:19058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19058)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4117b694423d2d04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6818 (liquid_dsp: ofdmflexframesync_set_header_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6818) · [LMX adapter: audio.lm2:19058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19058)

- [`audio\dsp\ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L19053)

  Set user-defined header properties

  **Call shape [`ofdmflexframesync_set_header_props`](../../docs/core_catalog/bindings/audio.lm2#L19053):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_header_props(input__q input__props)
  ```

  **C implementation:** [ofdmflexframesync.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-299)

  Source: [liquid.h:6829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6829) · [LMX adapter: audio.lm2:19045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19045) · [liquid.h:6830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6830) · [LMX adapter: audio.lm2:19045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19045)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9d9ddfb21f64a12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6830 (liquid_dsp: ofdmflexframesync_set_header_props)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6830) · [LMX adapter: audio.lm2:19045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19045)

- [`audio\dsp\ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L19025)

  Set the user-defined data field

  **Call shape [`ofdmflexframesync_set_userdata`](../../docs/core_catalog/bindings/audio.lm2#L19025):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmflexframesync_set_userdata(input__q input__userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set the user-defined data field (context)

  </details>

  **C implementation:** [ofdmflexframesync.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-352)

  Source: [ofdmflexframesync.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fofdmflexframesync.c&lang=en#line-351) · [liquid.h:6839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6839) · [LMX adapter: audio.lm2:19017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19017)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c701485ed65cedf7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6840 (liquid_dsp: ofdmflexframesync_set_userdata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6840) · [LMX adapter: audio.lm2:19017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19017)

- [`audio\dsp\ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/audio.lm2#L27009)

  initialize default subcarrier allocation

  **Call shape [`ofdmframe_init_default_sctype`](../../docs/core_catalog/bindings/audio.lm2#L27009):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframe_init_default_sctype(input__M input__p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  initialize default subcarrier allocation

  key: '.' (null), 'P' (pilot), '+' (data)
  .+++P+++++++P.........P+++++++P+++

  </details>

  **C implementation:** [ofdmframe.common.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=en#line-174)

  Source: [ofdmframe.common.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=en#line-167) · [liquid.h:9706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9706) · [LMX adapter: audio.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27001)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f56493363a1b8166).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9709 (liquid_dsp: ofdmframe_init_default_sctype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9709) · [LMX adapter: audio.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27001)

- [`audio\dsp\ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/audio.lm2#L26137)

  initialize default subcarrier allocation

  **Call shape [`ofdmframe_init_sctype_range`](../../docs/core_catalog/bindings/audio.lm2#L26137):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframe_init_sctype_range(input__M input__f0 input__f1 input__p)
  ```

  **C implementation:** [ofdmframe.common.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=en#line-220)

  Source: [ofdmframe.common.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=en#line-215) · [liquid.h:9712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9712) · [LMX adapter: audio.lm2:26126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26126)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38af53cfa945e19d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9717 (liquid_dsp: ofdmframe_init_sctype_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9717) · [LMX adapter: audio.lm2:26126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26126)

- [`audio\dsp\ofdmframe_print_sctype`](../../docs/core_catalog/bindings/audio.lm2#L23271)

  print subcarrier allocation to screen

  **Call shape [`ofdmframe_print_sctype`](../../docs/core_catalog/bindings/audio.lm2#L23271):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframe_print_sctype(input__p input__M)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print subcarrier allocation to screen

  key: '.' (null), 'P' (pilot), '+' (data)
  .+++P+++++++P.........P+++++++P+++

  </details>

  **C implementation:** [ofdmframe.common.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=en#line-317)

  Source: [ofdmframe.common.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=en#line-312) · [liquid.h:9735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9735) · [LMX adapter: audio.lm2:23263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23263)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_588cbc626e011862).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9738 (liquid_dsp: ofdmframe_print_sctype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9738) · [LMX adapter: audio.lm2:23263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23263)

- [`audio\dsp\ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/audio.lm2#L23386)

  validate subcarrier type (count number of null, pilot, and data subcarriers in the allocation)

  **Call shape [`ofdmframe_validate_sctype`](../../docs/core_catalog/bindings/audio.lm2#L23386):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframe_validate_sctype(input__p input__M input__M_null input__M_pilot input__M_data)
  ```

  **C implementation:** [ofdmframe.common.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=en#line-272)

  Source: [ofdmframe.common.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframe.common.c&lang=en#line-265) · [liquid.h:9722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9722) · [LMX adapter: audio.lm2:23374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23374)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9cad9f3cba524207).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9729 (liquid_dsp: ofdmframe_validate_sctype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9729) · [LMX adapter: audio.lm2:23374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23374)

- [`audio\dsp\ofdmframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L27846)

  Create OFDM framing generator object

  **Call shape [`ofdmframegen_create`](../../docs/core_catalog/bindings/audio.lm2#L27846):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_create(input__M input__cp_len input__taper_len input__p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create OFDM framing generator object

  </details>

  **C implementation:** [ofdmframegen.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-84)

  Source: [ofdmframegen.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-79) · [liquid.h:9745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9745) · [LMX adapter: audio.lm2:27836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27836)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01e51a63626641e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9750 (liquid_dsp: ofdmframegen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9750) · [LMX adapter: audio.lm2:27836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27836)

- [`audio\dsp\ofdmframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29340)

  Destroy OFDM framing generator object

  **Call shape [`ofdmframegen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29340):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  free transform object memory

  </details>

  **C implementation:** [ofdmframegen.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-159)

  Source: [ofdmframegen.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-158) · [liquid.h:9755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9755) · [LMX adapter: audio.lm2:29334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29334)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_373a04fb2ca9d494).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9756 (liquid_dsp: ofdmframegen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9756) · [LMX adapter: audio.lm2:29334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29334)

- [`audio\dsp\ofdmframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L29346)

  Print OFDM framing generator object to stdout

  **Call shape [`ofdmframegen_print`](../../docs/core_catalog/bindings/audio.lm2#L29346):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_print(input__q)
  ```

  **C implementation:** [ofdmframegen.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-187)

  Source: [liquid.h:9758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9758) · [LMX adapter: audio.lm2:29334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29334) · [liquid.h:9759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9759) · [LMX adapter: audio.lm2:29334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29334)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d272eaff9eb0194b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9759 (liquid_dsp: ofdmframegen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9759) · [LMX adapter: audio.lm2:29334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29334)

- [`audio\dsp\ofdmframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L29352)

  Reset object internals

  **Call shape [`ofdmframegen_reset`](../../docs/core_catalog/bindings/audio.lm2#L29352):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_reset(input__q)
  ```

  **C implementation:** [ofdmframegen.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-200)

  Source: [liquid.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9761) · [LMX adapter: audio.lm2:29334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29334) · [liquid.h:9762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9762) · [LMX adapter: audio.lm2:29334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29334)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c069288425fb94e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9762 (liquid_dsp: ofdmframegen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9762) · [LMX adapter: audio.lm2:29334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29334)

- [`audio\dsp\ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/audio.lm2#L19091)

  Write first S0 symbol

  **Call shape [`ofdmframegen_write_S0a`](../../docs/core_catalog/bindings/audio.lm2#L19091):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_write_S0a(input__q input__y)
  ```

  **C implementation:** [ofdmframegen.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-224)

  Source: [liquid.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9764) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083) · [liquid.h:9765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9765) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57e0097f011a0e51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9765 (liquid_dsp: ofdmframegen_write_S0a)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9765) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083)

- [`audio\dsp\ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/audio.lm2#L19098)

  Write second S0 symbol to output buffer

  **Call shape [`ofdmframegen_write_S0b`](../../docs/core_catalog/bindings/audio.lm2#L19098):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_write_S0b(input__q input__y)
  ```

  **C implementation:** [ofdmframegen.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-240)

  Source: [liquid.h:9768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9768) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083) · [liquid.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9769) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c94c01418fca1d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9769 (liquid_dsp: ofdmframegen_write_S0b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9769) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083)

- [`audio\dsp\ofdmframegen_write_S1`](../../docs/core_catalog/bindings/audio.lm2#L19105)

  Write S1 symbol to output buffer

  **Call shape [`ofdmframegen_write_S1`](../../docs/core_catalog/bindings/audio.lm2#L19105):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_write_S1(input__q input__y)
  ```

  **C implementation:** [ofdmframegen.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-255)

  Source: [liquid.h:9772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9772) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083) · [liquid.h:9773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9773) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd4961625edd80a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9773 (liquid_dsp: ofdmframegen_write_S1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9773) · [LMX adapter: audio.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19083)

- [`audio\dsp\ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/audio.lm2#L19119)

  Write data symbol to output buffer

  **Call shape [`ofdmframegen_writesymbol`](../../docs/core_catalog/bindings/audio.lm2#L19119):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_writesymbol(input__q input__x input__y)
  ```

  **C implementation:** [ofdmframegen.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-268)

  Source: [liquid.h:9776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9776) · [LMX adapter: audio.lm2:19110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19110) · [liquid.h:9777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9777) · [LMX adapter: audio.lm2:19110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19110)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e63d56d93672a3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9777 (liquid_dsp: ofdmframegen_writesymbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9777) · [LMX adapter: audio.lm2:19110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19110)

- [`audio\dsp\ofdmframegen_writetail`](../../docs/core_catalog/bindings/audio.lm2#L19079)

  Write tail to output buffer

  **Call shape [`ofdmframegen_writetail`](../../docs/core_catalog/bindings/audio.lm2#L19079):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframegen_writetail(input__q input__x)
  ```

  **C implementation:** [ofdmframegen.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframegen.c&lang=en#line-303)

  Source: [liquid.h:9781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9781) · [LMX adapter: audio.lm2:19071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19071) · [liquid.h:9782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9782) · [LMX adapter: audio.lm2:19071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ae56f52ab2cb2d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9782 (liquid_dsp: ofdmframegen_writetail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9782) · [LMX adapter: audio.lm2:19071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19071)

- [`audio\dsp\ofdmframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L27884)

  Create OFDM framing synchronizer object

  **Call shape [`ofdmframesync_create`](../../docs/core_catalog/bindings/audio.lm2#L27884):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_create(input__M input__cp_len input__taper_len input__p input__callback input__userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create OFDM framing synchronizer object

  </details>

  **C implementation:** [ofdmframesync.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-179)

  Source: [ofdmframesync.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-172) · [liquid.h:9795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9795) · [LMX adapter: audio.lm2:27870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27870)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8b3e336ad8cf1e99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9802 (liquid_dsp: ofdmframesync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9802) · [LMX adapter: audio.lm2:27870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27870)

- [`audio\dsp\ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L29391)

  Disable debugging capabilities

  **Call shape [`ofdmframesync_debug_disable`](../../docs/core_catalog/bindings/audio.lm2#L29391):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_debug_disable(input__q)
  ```

  **C implementation:** [ofdmframesync.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-1164)

  Source: [liquid.h:9838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9838) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385) · [liquid.h:9839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9839) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4af9d421be2b5d36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9839 (liquid_dsp: ofdmframesync_debug_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9839) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

- [`audio\dsp\ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L29397)

  Enable debugging capabilities

  **Call shape [`ofdmframesync_debug_enable`](../../docs/core_catalog/bindings/audio.lm2#L29397):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_debug_enable(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  enable debugging

  </details>

  **C implementation:** [ofdmframesync.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-1138)

  Source: [ofdmframesync.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-1137) · [liquid.h:9835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9835) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_36b0d7059cf3d1b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9836 (liquid_dsp: ofdmframesync_debug_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9836) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

- [`audio\dsp\ofdmframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L19132)

  Export debugging to particular file

  **Call shape [`ofdmframesync_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L19132):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_debug_print(input__q input__filename)
  ```

  **C implementation:** [ofdmframesync.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-1175)

  Source: [liquid.h:9841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9841) · [LMX adapter: audio.lm2:19124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19124) · [liquid.h:9842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9842) · [LMX adapter: audio.lm2:19124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19124)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2937239d29dc38ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9842 (liquid_dsp: ofdmframesync_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9842) · [LMX adapter: audio.lm2:19124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19124)

- [`audio\dsp\ofdmframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29403)

  Destroy OFDM framing synchronizer object, freeing all internal memory

  **Call shape [`ofdmframesync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29403):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_destroy(input__q)
  ```

  **C implementation:** [ofdmframesync.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-303)

  Source: [liquid.h:9809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9809) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385) · [liquid.h:9810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9810) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53d9880cceb2272e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9810 (liquid_dsp: ofdmframesync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9810) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

- [`audio\dsp\ofdmframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19160)

  Process sample in buffer (detect preamble, synchronize, etc.)

  **Call shape [`ofdmframesync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19160):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_execute(input__q input__x input__n)
  ```

  **C implementation:** [ofdmframesync.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-396)

  Source: [liquid.h:9821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9821) · [LMX adapter: audio.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19150) · [liquid.h:9822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9822) · [LMX adapter: audio.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a0891a6ed3c0597).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9822 (liquid_dsp: ofdmframesync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9822) · [LMX adapter: audio.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19150)

- [`audio\dsp\ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L29375)

  Get current carrier offset estimate

  **Call shape [`ofdmframesync_get_cfo`](../../docs/core_catalog/bindings/audio.lm2#L29375):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_get_cfo(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get receiver carrier frequency offset estimate

  </details>

  **C implementation:** [ofdmframesync.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-451)

  Source: [ofdmframesync.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-450) · [liquid.h:9829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9829) · [LMX adapter: audio.lm2:29369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03afc6b284dc8e9c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9830 (liquid_dsp: ofdmframesync_get_cfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9830) · [LMX adapter: audio.lm2:29369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29369)

- [`audio\dsp\ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L29381)

  Get received signal strength indication (RSSI)

  **Call shape [`ofdmframesync_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L29381):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_get_rssi(input__q)
  ```

  **C implementation:** [ofdmframesync.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-445)

  Source: [liquid.h:9826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9826) · [LMX adapter: audio.lm2:29369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29369) · [liquid.h:9827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9827) · [LMX adapter: audio.lm2:29369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c95c7620f3b56aed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9827 (liquid_dsp: ofdmframesync_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9827) · [LMX adapter: audio.lm2:29369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29369)

- [`audio\dsp\ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L29409)

  Return flag indicating if frame is "open" (actively being received)

  **Call shape [`ofdmframesync_is_frame_open`](../../docs/core_catalog/bindings/audio.lm2#L29409):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_is_frame_open(input__q)
  ```

  **C implementation:** [ofdmframesync.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-391)

  Source: [liquid.h:9818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9818) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385) · [liquid.h:9819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9819) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60275689a5c7bfa7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9819 (liquid_dsp: ofdmframesync_is_frame_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9819) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

- [`audio\dsp\ofdmframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L29415)

  Print OFDM framing synchronizer object to stdout

  **Call shape [`ofdmframesync_print`](../../docs/core_catalog/bindings/audio.lm2#L29415):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_print(input__q)
  ```

  **C implementation:** [ofdmframesync.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-348)

  Source: [liquid.h:9812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9812) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385) · [liquid.h:9813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9813) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a086fb200b0af17d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9813 (liquid_dsp: ofdmframesync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9813) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

- [`audio\dsp\ofdmframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L29421)

  Reset OFDM framing synchronizer object

  **Call shape [`ofdmframesync_reset`](../../docs/core_catalog/bindings/audio.lm2#L29421):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_reset(input__q)
  ```

  **C implementation:** [ofdmframesync.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-361)

  Source: [liquid.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9815) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385) · [liquid.h:9816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9816) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5892420b7251082).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9816 (liquid_dsp: ofdmframesync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9816) · [LMX adapter: audio.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29385)

- [`audio\dsp\ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L19145)

  Set carrier offset estimate

  **Call shape [`ofdmframesync_set_cfo`](../../docs/core_catalog/bindings/audio.lm2#L19145):**

  ```lm2
  audio\dsp\liquid_dsp\ofdmframesync_set_cfo(input__q input__cfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set receiver carrier frequency offset estimate

  </details>

  **C implementation:** [ofdmframesync.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-457)

  Source: [ofdmframesync.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Fofdmframesync.c&lang=en#line-456) · [liquid.h:9832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9832) · [LMX adapter: audio.lm2:19137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19137)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92be05a91d978165).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9833 (liquid_dsp: ofdmframesync_set_cfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9833) · [LMX adapter: audio.lm2:19137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19137)

<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and spacing between inserted pilot symbols. |

- [`audio\dsp\qpilot_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L33326)

  get length of frame with a particular payload length and pilot spacing

  **Call shape [`qpilot_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L33326):**

  ```lm2
  audio\dsp\liquid_dsp\qpilot_frame_len(input__payload_len input__pilot_spacing)
  ```

  **C implementation:** [qpilotgen.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-44)

  Source: [qpilotgen.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-43) · [liquid.h:5963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5963) · [LMX adapter: audio.lm2:33318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33318)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e361339a1e5358f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5964 (liquid_dsp: qpilot_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5964) · [LMX adapter: audio.lm2:33318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33318)

- [`audio\dsp\qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L30072)

  Get length of frame including pilots [symbols]

  **Call shape [`qpilotgen_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L30072):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_get_frame_len(input__q)
  ```

  <a id="worked-capi_24cf8e8e0b02826b"></a>
  **LMX example · `qpilotgen_get_frame_len`**

  Compare the result of `qpilotgen_get_frame_len` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\qpilotgen_get_frame_len(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  get length of frame in symbols

  </details>

  **C implementation:** [qpilotgen.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-151)

  Source: [qpilotgen.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-150) · [liquid.h:5993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5993) · [LMX adapter: audio.lm2:30066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30066)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24cf8e8e0b02826b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5994 (liquid_dsp: qpilotgen_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5994) · [LMX adapter: audio.lm2:30066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30066)

- [`audio\dsp\qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L30155)

  Get length of frame including pilots [symbols]

  **Call shape [`qpilotsync_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L30155):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_frame_len(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get length of frame in symbols

  </details>

  **C implementation:** [qpilotsync.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-168)

  Source: [qpilotsync.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-167) · [liquid.h:6029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6029) · [LMX adapter: audio.lm2:30149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30149)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30321ddc26c933ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6030 (liquid_dsp: qpilotsync_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6030) · [LMX adapter: audio.lm2:30149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30149)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
