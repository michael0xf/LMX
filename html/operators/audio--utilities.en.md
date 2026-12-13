# Memory, synchronization and diagnostics

Memory, synchronization and diagnostics — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

These methods support audio-object memory, synchronization and diagnostics. Choose allocation and release methods together; locks and signals coordinate shared access to state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L905) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40270) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-utilities"></a>
## Memory, synchronization and diagnostics


<a id="family-audio-log"></a>
### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `pLog`, `callback`, `onLog`, `pUserData` | Log, message handler and its user data. |
| `level`, `logLevel`, `pFormat`, `pMessage`, `args`, `varargs` | Message level, text/format and formatting arguments. |
| `error`, `result`, `pMajor`, `pMinor`, `pRevision` | Code to describe, or destinations for version components. |

- [`audio\cs_error_as_string`](../../docs/core_catalog/bindings/audio.lm2#L943)

  **Call shape [`cs_error_as_string`](../../docs/core_catalog/bindings/audio.lm2#L943):**

  ```lm2
  audio\cute_sound\cs_error_as_string(input_error)
  ```

  **Implementation in header:** [cute_sound.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-833) · [LMX adapter: audio.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-938)

  Source: [cute_sound.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-196) · [LMX adapter: audio.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-938)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_1202d70e8bc15d9d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\ma_log_callback_init`](../../docs/core_catalog/bindings/audio.lm2#L43164)

  **Call shape [`ma_log_callback_init`](../../docs/core_catalog/bindings/audio.lm2#L43164):**

  ```lm2
  audio\miniaudio\ma_log_callback_init(input_onLog input_pUserData)
  ```

  **Implementation in header:** [miniaudio.h:13656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13656) · [LMX adapter: audio.lm2:43157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43157)

  Source: [miniaudio.h:4569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4569) · [LMX adapter: audio.lm2:43157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43157) · [miniaudio.h:13656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13656) · [LMX adapter: audio.lm2:43157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43157)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29e435314e525369).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_log_init`](../../docs/core_catalog/bindings/audio.lm2#L43926)

  **Call shape [`ma_log_init`](../../docs/core_catalog/bindings/audio.lm2#L43926):**

  ```lm2
  audio\miniaudio\ma_log_init(input_pAllocationCallbacks input_pLog)
  ```

  **Implementation in header:** [miniaudio.h:13668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13668) · [LMX adapter: audio.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43917)

  Source: [miniaudio.h:4582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4582) · [LMX adapter: audio.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43917) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43917)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cb0fd17b8a25015d).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_log_level_to_string`](../../docs/core_catalog/bindings/audio.lm2#L42197)

  Converts a log level to a string.

  **Call shape [`ma_log_level_to_string`](../../docs/core_catalog/bindings/audio.lm2#L42197):**

  ```lm2
  audio\miniaudio\ma_log_level_to_string(input_logLevel)
  ```

  **Implementation in header:** [miniaudio.h:13615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13615) · [LMX adapter: audio.lm2:42191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42191)

  Source: [miniaudio.h:6173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6173) · [LMX adapter: audio.lm2:42191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42191) · [miniaudio.h:6176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6176) · [LMX adapter: audio.lm2:42191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42191)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_534e4b1a671bfdf6).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_log_post`](../../docs/core_catalog/bindings/audio.lm2#L48563)

  **Call shape [`ma_log_post`](../../docs/core_catalog/bindings/audio.lm2#L48563):**

  ```lm2
  audio\miniaudio\ma_log_post(input_pLog input_level input_pMessage)
  ```

  **Implementation in header:** [miniaudio.h:13777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13777) · [LMX adapter: audio.lm2:48552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48552)

  Source: [miniaudio.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4586) · [LMX adapter: audio.lm2:48552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48552) · [miniaudio.h:13777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13777) · [LMX adapter: audio.lm2:48552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48552)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29ceaf41290f4a3b).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_log_postf`](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eacdc321e51c8240)

  **Call form `ma_log_postf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [miniaudio.h:13948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13948) · [LMX description: media_miniaudio.lmx:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_miniaudio.lmx&lang=en#line-2900)

  Source: [miniaudio.h:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4588) · [LMX description: media_miniaudio.lmx:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_miniaudio.lmx&lang=en#line-2900) · [miniaudio.h:13948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13948) · [LMX description: media_miniaudio.lmx:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_miniaudio.lmx&lang=en#line-2900)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eacdc321e51c8240).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_log_postv`](../../docs/core_catalog/bindings/audio.lm2#L48581)

  **Call shape [`ma_log_postv`](../../docs/core_catalog/bindings/audio.lm2#L48581):**

  ```lm2
  audio\miniaudio\ma_log_postv(input_pLog input_level input_pFormat input_args)
  ```

  **Implementation in header:** [miniaudio.h:13843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13843) · [LMX adapter: audio.lm2:48568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48568)

  Source: [miniaudio.h:4587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4587) · [LMX adapter: audio.lm2:48568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48568) · [miniaudio.h:13843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13843) · [LMX adapter: audio.lm2:48568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48568)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d045471fd0de1aff).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_log_register_callback`](../../docs/core_catalog/bindings/audio.lm2#L48539)

  **Call shape [`ma_log_register_callback`](../../docs/core_catalog/bindings/audio.lm2#L48539):**

  ```lm2
  audio\miniaudio\ma_log_register_callback(input_pLog input_callback)
  ```

  **Implementation in header:** [miniaudio.h:13726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13726) · [LMX adapter: audio.lm2:48530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48530)

  Source: [miniaudio.h:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4584) · [LMX adapter: audio.lm2:48530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48530) · [miniaudio.h:13726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13726) · [LMX adapter: audio.lm2:48530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48530)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a49467cf5262c894).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_log_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53991)

  **Call shape [`ma_log_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53991):**

  ```lm2
  audio\miniaudio\ma_log_uninit(input_pLog)
  ```

  **Implementation in header:** [miniaudio.h:13697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13697) · [LMX adapter: audio.lm2:53986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53986)

  Source: [miniaudio.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4583) · [LMX adapter: audio.lm2:53986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53986) · [miniaudio.h:13697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13697) · [LMX adapter: audio.lm2:53986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53986)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_059a1951f0e7474b).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_log_unregister_callback`](../../docs/core_catalog/bindings/audio.lm2#L48547)

  **Call shape [`ma_log_unregister_callback`](../../docs/core_catalog/bindings/audio.lm2#L48547):**

  ```lm2
  audio\miniaudio\ma_log_unregister_callback(input_pLog input_callback)
  ```

  **Implementation in header:** [miniaudio.h:13748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13748) · [LMX adapter: audio.lm2:48530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48530)

  Source: [miniaudio.h:4585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4585) · [LMX adapter: audio.lm2:48530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48530) · [miniaudio.h:13748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13748) · [LMX adapter: audio.lm2:48530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48530)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cc8804d1257f5dcf).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_result_description`](../../docs/core_catalog/bindings/audio.lm2#L41901)

  Retrieves a human readable description of the given result code.

  **Call shape [`ma_result_description`](../../docs/core_catalog/bindings/audio.lm2#L41901):**

  ```lm2
  audio\miniaudio\ma_result_description(input_result)
  ```

  **Implementation in header:** [miniaudio.h:59125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59125) · [LMX adapter: audio.lm2:41895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41895)

  Source: [miniaudio.h:6117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6117) · [LMX adapter: audio.lm2:41895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41895) · [miniaudio.h:6120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6120) · [LMX adapter: audio.lm2:41895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41895)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e63ce2442e317b7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_version`](../../docs/core_catalog/bindings/audio.lm2#L54463)

  Retrieves the version of miniaudio as separated integers. Each component can be NULL if it's not required.

  **Call shape [`ma_version`](../../docs/core_catalog/bindings/audio.lm2#L54463):**

  ```lm2
  audio\miniaudio\ma_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Implementation in header:** [miniaudio.h:12326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-12326) · [LMX adapter: audio.lm2:54454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54454)

  Source: [miniaudio.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4505) · [LMX adapter: audio.lm2:54454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54454) · [miniaudio.h:4508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4508) · [LMX adapter: audio.lm2:54454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54454)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_32c2a09d19d3fb40).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_version_string`](../../docs/core_catalog/bindings/audio.lm2#L52269)

  Retrieves the version of miniaudio as a string which can be useful for logging purposes.

  **Call shape [`ma_version_string`](../../docs/core_catalog/bindings/audio.lm2#L52269):**

  ```lm2
  audio\miniaudio\ma_version_string()
  ```

  <a id="worked-capi_a73a7c7974198302"></a>
  **LMX example · `ma_version_string`**

  Obtain the audio library label for an About dialog.

  ```lm2
  VersionLabel:
      return: const: @char
      run:
          return: audio\miniaudio\ma_version_string()
  ```

  With miniaudio 0.11.26 the result is the string 0.11.26. Display it directly.

  **Implementation in header:** [miniaudio.h:12341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-12341) · [LMX adapter: audio.lm2:52263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52263)

  Source: [miniaudio.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4510) · [LMX adapter: audio.lm2:52263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52263) · [miniaudio.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4513) · [LMX adapter: audio.lm2:52263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52263)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a73a7c7974198302).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-lifetime"></a>
### Initialization and shutdown

| Arguments | Meaning and use |
| --- | --- |
| `play_frequency_in_Hz` | Playback sample rate in Hz when initializing cute_sound. |
| `user_allocator_context` | User data passed to cute_sound allocation functions. |

- [`audio\cs_init`](../../docs/core_catalog/bindings/audio.lm2#L1334)

  play_frequency_in_Hz depends on your audio files, 44100 is typical.

  **Call shape [`cs_init`](../../docs/core_catalog/bindings/audio.lm2#L1334):**

  ```lm2
  audio\cute_sound\cs_init(input_play_frequency_in_Hz input_user_allocator_context)
  ```

  <a id="worked-capi_4f9d26ab9acf7975"></a>
  **LMX example · `cs_init`**

  Collect the inputs of `cs_init` in one method description.

  ```lm2
  ReadCsInit:
      uint: play_frequency_in_Hz
      @: user_allocator_context
      return: audio\cute_sound\cs_error_t
      run:
          return: audio\cute_sound\cs_init(play_frequency_in_Hz user_allocator_context)
  ```

  Calling `run` yields a `cs_error_t` value that another method of the same input type can receive.

  **Implementation in header:** [cute_sound.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-996) · [LMX adapter: audio.lm2:1326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1326)

  Source: [cute_sound.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-201) · [LMX adapter: audio.lm2:1326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1326) · [cute_sound.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-204) · [LMX adapter: audio.lm2:1326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1326)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4f9d26ab9acf7975).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_shutdown`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_fb6989d73ee1817e)

  **Call form `cs_shutdown`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1033) · [LMX description: bundles_extra_cute_sound.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-168)

  Source: [cute_sound.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-205) · [LMX description: bundles_extra_cute_sound.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_fb6989d73ee1817e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

<a id="family-audio-sync"></a>
### Synchronization

| Arguments | Meaning and use |
| --- | --- |
| `pFence`, `pEvent`, `pMutex`, `pSemaphore`, `pSpinlock` | Synchronization object: initialize it, use it for waiting/signalling, then release it. |
| `initialValue` | Initial semaphore count. |
| `on_finish`, `udata` | Sound-completion callback and its user data. |

- [`audio\cs_on_music_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L1164)

  Setup a callback for whenever the current song finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

  **Call shape [`cs_on_music_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L1164):**

  ```lm2
  audio\cute_sound\cs_on_music_finished_callback(input_on_finish input_udata)
  ```

  **Implementation in header:** [cute_sound.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2289) · [LMX adapter: audio.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1156)

  Source: [cute_sound.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-316) · [LMX adapter: audio.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1156) · [cute_sound.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-321) · [LMX adapter: audio.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1156)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a66f3012e1470771).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_on_sound_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L1178)

  Setup a callback for whenever a sound finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

  **Call shape [`cs_on_sound_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L1178):**

  ```lm2
  audio\cute_sound\cs_on_sound_finished_callback(input_on_finish input_udata)
  ```

  **Implementation in header:** [cute_sound.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2283) · [LMX adapter: audio.lm2:1169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1169)

  Source: [cute_sound.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-309) · [LMX adapter: audio.lm2:1169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1169) · [cute_sound.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-314) · [LMX adapter: audio.lm2:1169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1169)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4a6010a2557833bc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\ma_event_init`](../../docs/core_catalog/bindings/audio.lm2#L53901)

  Initializes an auto-reset event.

  **Upstream usage excerpt:**

  ```c
  /*
  We can't stop in the audio thread so we instead need to use an event. We wait on this thread in the main thread, and signal it in the audio thread. This
  needs to be done before starting the device. We need a context to initialize the event, which we can get from the device. Alternatively you can initialize
  a context separately, but we don't need to do that for this example.
  */
  ma_event_init(&g_stopEvent);

  /* Now we start playback and wait for the audio thread to tell us to stop. */
  if (ma_device_start(&device) != MA_SUCCESS) {
      ma_device_uninit(&device);
      for (iDecoder = 0; iDecoder < g_decoderCount; ++iDecoder) {
          ma_decoder_uninit(&g_pDecoders[iDecoder]);
      }
  ```

  Supply audio files and select a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_event_init`](../../docs/core_catalog/bindings/audio.lm2#L53901):**

  ```lm2
  audio\miniaudio\ma_event_init(input_pEvent)
  ```

  <a id="worked-capi_e02146d541f2a062"></a>
  **LMX example · `ma_event_init`**

  One thread needs to tell another an audio block is ready. Initialize an event in the supplied storage.

  ```lm2
  PrepareWakeup:
      @audio\miniaudio\ma_event: event
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_event_init(event)
  ```

  On status 0 the event is ready. Once all threads are finished, release it with ma_event_uninit.

  **Implementation in header:** [miniaudio.h:18223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18223) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894)

  Source: [miniaudio.h:6227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6227) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894) · [miniaudio.h:6230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6230) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e02146d541f2a062).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L53907)

  Signals the specified auto-reset event.

  **Upstream usage excerpt:**

  ```c
      /*
      If at the end all of our decoders are at the end we need to stop. We cannot stop the device in the callback. Instead we need to
      signal an event to indicate that it's stopped. The main thread will be waiting on the event, after which it will stop the device.
      */
      if (are_all_decoders_at_end()) {
          ma_event_signal(&g_stopEvent);
      }

      (void)pInput;
      (void)pDevice;
  }

  int main(int argc, char** argv)
  ```

  Supply audio files and select a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L53907):**

  ```lm2
  audio\miniaudio\ma_event_signal(input_pEvent)
  ```

  **Implementation in header:** [miniaudio.h:18304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18304) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894)

  Source: [miniaudio.h:6242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6242) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894) · [miniaudio.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6245) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_084e5f1ad934ac5d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53922)

  Uninitializes an auto-reset event.

  **Call shape [`ma_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53922):**

  ```lm2
  audio\miniaudio\ma_event_uninit(input_pEvent)
  ```

  **Implementation in header:** [miniaudio.h:18265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18265) · [LMX adapter: audio.lm2:53917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53917)

  Source: [miniaudio.h:6232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6232) · [LMX adapter: audio.lm2:53917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53917) · [miniaudio.h:6235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6235) · [LMX adapter: audio.lm2:53917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53917)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2bd872b9154e58bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L53913)

  Waits for the specified auto-reset event to become signalled.

  **Upstream usage excerpt:**

  ```c
      printf("Failed to start playback device.\n");
      return -4;
  }

  printf("Waiting for playback to complete...\n");
  ma_event_wait(&g_stopEvent);

  /* Getting here means the audio thread has signaled that the device should be stopped. */
  ma_device_uninit(&device);

  for (iDecoder = 0; iDecoder < g_decoderCount; ++iDecoder) {
      ma_decoder_uninit(&g_pDecoders[iDecoder]);
  }
  ```

  Supply audio files and select a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L53913):**

  ```lm2
  audio\miniaudio\ma_event_wait(input_pEvent)
  ```

  **Implementation in header:** [miniaudio.h:18290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18290) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894)

  Source: [miniaudio.h:6237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6237) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894) · [miniaudio.h:6240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6240) · [LMX adapter: audio.lm2:53894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53894)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5bd7ab5bcf113319).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_fence_acquire`](../../docs/core_catalog/bindings/audio.lm2#L53933)

  Increment counter.

  **Call shape [`ma_fence_acquire`](../../docs/core_catalog/bindings/audio.lm2#L53933):**

  ```lm2
  audio\miniaudio\ma_fence_acquire(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18423) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927)

  Source: [miniaudio.h:6279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6279) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927) · [miniaudio.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18423) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c71aeac282dc5568).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_fence_init`](../../docs/core_catalog/bindings/audio.lm2#L53939)

  **Call shape [`ma_fence_init`](../../docs/core_catalog/bindings/audio.lm2#L53939):**

  ```lm2
  audio\miniaudio\ma_fence_init(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18385) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927)

  Source: [miniaudio.h:6277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6277) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927) · [miniaudio.h:18385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18385) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_54dc1a37031197e9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_fence_release`](../../docs/core_catalog/bindings/audio.lm2#L53945)

  Decrement counter.

  **Call shape [`ma_fence_release`](../../docs/core_catalog/bindings/audio.lm2#L53945):**

  ```lm2
  audio\miniaudio\ma_fence_release(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18453) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927)

  Source: [miniaudio.h:6280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6280) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927) · [miniaudio.h:18453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18453) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dc267795dd9778df).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_fence_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53959)

  **Call shape [`ma_fence_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53959):**

  ```lm2
  audio\miniaudio\ma_fence_uninit(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18408) · [LMX adapter: audio.lm2:53955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53955)

  Source: [miniaudio.h:6278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6278) · [LMX adapter: audio.lm2:53955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53955) · [miniaudio.h:18408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18408) · [LMX adapter: audio.lm2:53955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53955)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f780aec3eb55803).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_fence_wait`](../../docs/core_catalog/bindings/audio.lm2#L53951)

  Wait for counter to reach 0.

  **Call shape [`ma_fence_wait`](../../docs/core_catalog/bindings/audio.lm2#L53951):**

  ```lm2
  audio\miniaudio\ma_fence_wait(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18490) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927)

  Source: [miniaudio.h:6281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6281) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927) · [miniaudio.h:18490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18490) · [LMX adapter: audio.lm2:53927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fbb452a0ff6c143f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_mutex_init`](../../docs/core_catalog/bindings/audio.lm2#L54035)

  Creates a mutex.

  **Call shape [`ma_mutex_init`](../../docs/core_catalog/bindings/audio.lm2#L54035):**

  ```lm2
  audio\miniaudio\ma_mutex_init(input_pMutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A mutex must be created from a valid context. A mutex is initially unlocked.

  </details>

  **Implementation in header:** [miniaudio.h:18167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18167) · [LMX adapter: audio.lm2:54029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54029)

  Source: [miniaudio.h:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6204) · [LMX adapter: audio.lm2:54029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54029) · [miniaudio.h:6209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6209) · [LMX adapter: audio.lm2:54029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54029)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1d96999e958a7627).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_mutex_lock`](../../docs/core_catalog/bindings/audio.lm2#L54044)

  Locks a mutex with an infinite timeout.

  **Call shape [`ma_mutex_lock`](../../docs/core_catalog/bindings/audio.lm2#L54044):**

  ```lm2
  audio\miniaudio\ma_mutex_lock(input_pMutex)
  ```

  **Implementation in header:** [miniaudio.h:18194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18194) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039)

  Source: [miniaudio.h:6216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6216) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039) · [miniaudio.h:6219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6219) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e67c79f59ad202e8).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_mutex_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54050)

  Deletes a mutex.

  **Call shape [`ma_mutex_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54050):**

  ```lm2
  audio\miniaudio\ma_mutex_uninit(input_pMutex)
  ```

  **Implementation in header:** [miniaudio.h:18181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18181) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039)

  Source: [miniaudio.h:6211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6211) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039) · [miniaudio.h:6214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6214) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fcd7f6b68947f481).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_mutex_unlock`](../../docs/core_catalog/bindings/audio.lm2#L54056)

  Unlocks a mutex.

  **Call shape [`ma_mutex_unlock`](../../docs/core_catalog/bindings/audio.lm2#L54056):**

  ```lm2
  audio\miniaudio\ma_mutex_unlock(input_pMutex)
  ```

  **Implementation in header:** [miniaudio.h:18208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18208) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039)

  Source: [miniaudio.h:6221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6221) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039) · [miniaudio.h:6224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6224) · [LMX adapter: audio.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54039)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ad45a5f62e3a7ea).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_semaphore_init`](../../docs/core_catalog/bindings/audio.lm2#L42496)

  **Call shape [`ma_semaphore_init`](../../docs/core_catalog/bindings/audio.lm2#L42496):**

  ```lm2
  audio\miniaudio\ma_semaphore_init(input_initialValue input_pSemaphore)
  ```

  **Implementation in header:** [miniaudio.h:18319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18319) · [LMX adapter: audio.lm2:42488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42488)

  Source: [miniaudio.h:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6248) · [LMX adapter: audio.lm2:42488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42488) · [miniaudio.h:18319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18319) · [LMX adapter: audio.lm2:42488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42488)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f6cdcf3483b014a7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_semaphore_release`](../../docs/core_catalog/bindings/audio.lm2#L54338)

  **Call shape [`ma_semaphore_release`](../../docs/core_catalog/bindings/audio.lm2#L54338):**

  ```lm2
  audio\miniaudio\ma_semaphore_release(input_pSemaphore)
  ```

  **Implementation in header:** [miniaudio.h:18361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18361) · [LMX adapter: audio.lm2:54333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54333)

  Source: [miniaudio.h:6251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6251) · [LMX adapter: audio.lm2:54333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54333) · [miniaudio.h:18361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18361) · [LMX adapter: audio.lm2:54333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54333)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_28c18f8c0f6230e6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_semaphore_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54351)

  **Call shape [`ma_semaphore_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54351):**

  ```lm2
  audio\miniaudio\ma_semaphore_uninit(input_pSemaphore)
  ```

  **Implementation in header:** [miniaudio.h:18333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18333) · [LMX adapter: audio.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54347)

  Source: [miniaudio.h:6249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6249) · [LMX adapter: audio.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54347) · [miniaudio.h:18333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18333) · [LMX adapter: audio.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54347)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_332334c482f0ace6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_semaphore_wait`](../../docs/core_catalog/bindings/audio.lm2#L54343)

  **Call shape [`ma_semaphore_wait`](../../docs/core_catalog/bindings/audio.lm2#L54343):**

  ```lm2
  audio\miniaudio\ma_semaphore_wait(input_pSemaphore)
  ```

  **Implementation in header:** [miniaudio.h:18347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18347) · [LMX adapter: audio.lm2:54333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54333)

  Source: [miniaudio.h:6250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6250) · [LMX adapter: audio.lm2:54333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54333) · [miniaudio.h:18347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18347) · [LMX adapter: audio.lm2:54333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54333)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5959b84a5c7d8cf6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spinlock_lock`](../../docs/core_catalog/bindings/audio.lm2#L54484)

  Locks a spinlock.

  **Call shape [`ma_spinlock_lock`](../../docs/core_catalog/bindings/audio.lm2#L54484):**

  ```lm2
  audio\miniaudio\ma_spinlock_lock(input_pSpinlock)
  ```

  **Implementation in header:** [miniaudio.h:17620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-17620) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478)

  Source: [miniaudio.h:6186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6186) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478) · [miniaudio.h:6189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6189) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9839fbef21f26f6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spinlock_lock_noyield`](../../docs/core_catalog/bindings/audio.lm2#L54490)

  Locks a spinlock, but does not yield() when looping.

  **Call shape [`ma_spinlock_lock_noyield`](../../docs/core_catalog/bindings/audio.lm2#L54490):**

  ```lm2
  audio\miniaudio\ma_spinlock_lock_noyield(input_pSpinlock)
  ```

  **Implementation in header:** [miniaudio.h:17625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-17625) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478)

  Source: [miniaudio.h:6191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6191) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478) · [miniaudio.h:6194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6194) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_787a7cc7332d57e5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spinlock_unlock`](../../docs/core_catalog/bindings/audio.lm2#L54496)

  Unlocks a spinlock.

  **Call shape [`ma_spinlock_unlock`](../../docs/core_catalog/bindings/audio.lm2#L54496):**

  ```lm2
  audio\miniaudio\ma_spinlock_unlock(input_pSpinlock)
  ```

  **Implementation in header:** [miniaudio.h:17630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-17630) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478)

  Source: [miniaudio.h:6196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6196) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478) · [miniaudio.h:6199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6199) · [LMX adapter: audio.lm2:54478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_956cf8c8630f013d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-memory"></a>
### Memory

| Arguments | Meaning and use |
| --- | --- |
| `sz`, `alignment`, `p` | Byte size, required alignment and existing block for reallocation/freeing. |
| `pAllocator`, `pConfig`, `capacity`, `pSlot`, `slot` | Fixed-slot allocator, its configuration/capacity and the slot being allocated or returned. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L43886)

  Free's an aligned malloc'd buffer.

  **Call shape [`ma_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L43886):**

  ```lm2
  audio\miniaudio\ma_aligned_free(input_p input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59279) · [LMX adapter: audio.lm2:43877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43877)

  Source: [miniaudio.h:6147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6147) · [LMX adapter: audio.lm2:43877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43877) · [miniaudio.h:6150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6150) · [LMX adapter: audio.lm2:43877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea5c7820c9d13182).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_aligned_malloc`](../../docs/core_catalog/bindings/audio.lm2#L52236)

  Performs an aligned malloc, with the assumption that the alignment is a power of 2.

  **Call shape [`ma_aligned_malloc`](../../docs/core_catalog/bindings/audio.lm2#L52236):**

  ```lm2
  audio\miniaudio\ma_aligned_malloc(input_sz input_alignment input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59256) · [LMX adapter: audio.lm2:52225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52225)

  Source: [miniaudio.h:6142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6142) · [LMX adapter: audio.lm2:52225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52225) · [miniaudio.h:6145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6145) · [LMX adapter: audio.lm2:52225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52225)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1ae82074359cf879).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_calloc`](../../docs/core_catalog/bindings/audio.lm2#L52212)

  calloc()

  **Call shape [`ma_calloc`](../../docs/core_catalog/bindings/audio.lm2#L52212):**

  ```lm2
  audio\miniaudio\ma_calloc(input_sz input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59216) · [LMX adapter: audio.lm2:52203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52203)

  Source: [miniaudio.h:6127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6127) · [LMX adapter: audio.lm2:52203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52203) · [miniaudio.h:6130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6130) · [LMX adapter: audio.lm2:52203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52203)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_60af6d641839866c).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_free`](../../docs/core_catalog/bindings/audio.lm2#L43895)

  free()

  **Call shape [`ma_free`](../../docs/core_catalog/bindings/audio.lm2#L43895):**

  ```lm2
  audio\miniaudio\ma_free(input_p input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59239) · [LMX adapter: audio.lm2:43877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43877)

  Source: [miniaudio.h:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6137) · [LMX adapter: audio.lm2:43877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43877) · [miniaudio.h:6140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6140) · [LMX adapter: audio.lm2:43877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e657138045e46d06).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_malloc`](../../docs/core_catalog/bindings/audio.lm2#L52220)

  malloc()

  **Upstream usage excerpt:**

  ```c
      ma_node_attach_output_bus(&g_splitterNode, 1, &g_delayNode, 0);
  }


  /* Data sources. Ignore any that cannot be loaded. */
  g_pSoundNodes = (sound_node*)ma_malloc(sizeof(*g_pSoundNodes) * argc-1, NULL);
  if (g_pSoundNodes == NULL) {
      printf("Failed to allocate memory for sounds.");
      return -1;
  }

  g_soundNodeCount = 0;
  for (iarg = 1; iarg < argc; iarg += 1) {
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_malloc`](../../docs/core_catalog/bindings/audio.lm2#L52220):**

  ```lm2
  audio\miniaudio\ma_malloc(input_sz input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59203) · [LMX adapter: audio.lm2:52203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52203)

  Source: [miniaudio.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6122) · [LMX adapter: audio.lm2:52203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52203) · [miniaudio.h:6125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6125) · [LMX adapter: audio.lm2:52203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52203)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_de71c0397be9a43b).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_realloc`](../../docs/core_catalog/bindings/audio.lm2#L43912)

  realloc()

  **Call shape [`ma_realloc`](../../docs/core_catalog/bindings/audio.lm2#L43912):**

  ```lm2
  audio\miniaudio\ma_realloc(input_p input_sz input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59226) · [LMX adapter: audio.lm2:43900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43900)

  Source: [miniaudio.h:6132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6132) · [LMX adapter: audio.lm2:43900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43900) · [miniaudio.h:6135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6135) · [LMX adapter: audio.lm2:43900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43900)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc1f2008d46c06d8).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_slot_allocator_alloc`](../../docs/core_catalog/bindings/audio.lm2#L50659)

  **Call shape [`ma_slot_allocator_alloc`](../../docs/core_catalog/bindings/audio.lm2#L50659):**

  ```lm2
  audio\miniaudio\ma_slot_allocator_alloc(input_pAllocator input_pSlot)
  ```

  **Implementation in header:** [miniaudio.h:18813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18813) · [LMX adapter: audio.lm2:50651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50651)

  Source: [miniaudio.h:6385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6385) · [LMX adapter: audio.lm2:50651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50651) · [miniaudio.h:18813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18813) · [LMX adapter: audio.lm2:50651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50651)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4b0d89e4763a7600).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_slot_allocator_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42126)

  **Call shape [`ma_slot_allocator_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42126):**

  ```lm2
  audio\miniaudio\ma_slot_allocator_config_init(input_capacity)
  ```

  **Implementation in header:** [miniaudio.h:18660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18660) · [LMX adapter: audio.lm2:42121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42121)

  Source: [miniaudio.h:6361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6361) · [LMX adapter: audio.lm2:42121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42121) · [miniaudio.h:18660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18660) · [LMX adapter: audio.lm2:42121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4fafbf210b397b1d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_slot_allocator_free`](../../docs/core_catalog/bindings/audio.lm2#L50633)

  **Call shape [`ma_slot_allocator_free`](../../docs/core_catalog/bindings/audio.lm2#L50633):**

  ```lm2
  audio\miniaudio\ma_slot_allocator_free(input_pAllocator input_slot)
  ```

  **Implementation in header:** [miniaudio.h:18879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18879) · [LMX adapter: audio.lm2:50625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50625)

  Source: [miniaudio.h:6386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6386) · [LMX adapter: audio.lm2:50625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50625) · [miniaudio.h:18879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18879) · [LMX adapter: audio.lm2:50625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50625)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a3c030931dcce47).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_slot_allocator_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45997)

  **Call shape [`ma_slot_allocator_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45997):**

  ```lm2
  audio\miniaudio\ma_slot_allocator_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_001e15fcf997029e"></a>
  **LMX example · `ma_slot_allocator_get_heap_size`**

  Configure 64 slots for simultaneous voices and check a 1024-byte budget for bookkeeping.

  ```lm2
  VoiceSlots:
      const: @audio\miniaudio\ma_slot_allocator_config: slots
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_slot_allocator_get_heap_size(slots, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 1024
  ```

  This sizes the slot allocator. Voice data needs its own storage.

  **Implementation in header:** [miniaudio.h:18721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18721) · [LMX adapter: audio.lm2:45988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45988)

  Source: [miniaudio.h:6381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6381) · [LMX adapter: audio.lm2:45988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45988) · [miniaudio.h:18721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18721) · [LMX adapter: audio.lm2:45988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45988)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_001e15fcf997029e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_slot_allocator_init`](../../docs/core_catalog/bindings/audio.lm2#L45983)

  **Call shape [`ma_slot_allocator_init`](../../docs/core_catalog/bindings/audio.lm2#L45983):**

  ```lm2
  audio\miniaudio\ma_slot_allocator_init(input_pConfig input_pAllocationCallbacks input_pAllocator)
  ```

  **Implementation in header:** [miniaudio.h:18772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18772) · [LMX adapter: audio.lm2:45971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45971)

  Source: [miniaudio.h:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6383) · [LMX adapter: audio.lm2:45971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45971) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45971)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a9705985d68de81).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_slot_allocator_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45966)

  **Call shape [`ma_slot_allocator_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45966):**

  ```lm2
  audio\miniaudio\ma_slot_allocator_init_preallocated(input_pConfig input_pHeap input_pAllocator)
  ```

  **Implementation in header:** [miniaudio.h:18742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18742) · [LMX adapter: audio.lm2:45954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45954)

  Source: [miniaudio.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6382) · [LMX adapter: audio.lm2:45954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45954) · [miniaudio.h:18742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18742) · [LMX adapter: audio.lm2:45954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45954)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a9da250129408c3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_slot_allocator_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50646)

  **Call shape [`ma_slot_allocator_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50646):**

  ```lm2
  audio\miniaudio\ma_slot_allocator_uninit(input_pAllocator input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:18802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18802) · [LMX adapter: audio.lm2:50638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50638)

  Source: [miniaudio.h:6384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6384) · [LMX adapter: audio.lm2:50638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50638) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:50638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50638)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6fb6735dc8be165d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-jobs"></a>
### Job queues and notifications

| Arguments | Meaning and use |
| --- | --- |
| `pQueue`, `pJob`, `code` | Queue, transferred job and its operation code. |
| `capacity`, `flags`, `pConfig` | Queue capacity, operating flags and settings. |
| `pNotification`, `pNotificationEvent`, `pNotificationPoll` | Completion notification represented by an event or a polled state. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_async_notification_event_init`](../../docs/core_catalog/bindings/audio.lm2#L53528)

  **Call shape [`ma_async_notification_event_init`](../../docs/core_catalog/bindings/audio.lm2#L53528):**

  ```lm2
  audio\miniaudio\ma_async_notification_event_init(input_pNotificationEvent)
  ```

  **Implementation in header:** [miniaudio.h:18575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18575) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522)

  Source: [miniaudio.h:6326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6326) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522) · [miniaudio.h:18575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18575) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d7a0979b719f39b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_async_notification_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L53534)

  **Call shape [`ma_async_notification_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L53534):**

  ```lm2
  audio\miniaudio\ma_async_notification_event_signal(input_pNotificationEvent)
  ```

  **Implementation in header:** [miniaudio.h:18636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18636) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522)

  Source: [miniaudio.h:6329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6329) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522) · [miniaudio.h:18636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18636) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee2e3e24788bf908).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_async_notification_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53540)

  **Call shape [`ma_async_notification_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53540):**

  ```lm2
  audio\miniaudio\ma_async_notification_event_uninit(input_pNotificationEvent)
  ```

  **Implementation in header:** [miniaudio.h:18601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18601) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522)

  Source: [miniaudio.h:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6327) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522) · [miniaudio.h:18601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18601) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_12136ca005fa4501).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_async_notification_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L53546)

  **Call shape [`ma_async_notification_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L53546):**

  ```lm2
  audio\miniaudio\ma_async_notification_event_wait(input_pNotificationEvent)
  ```

  **Implementation in header:** [miniaudio.h:18619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18619) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522)

  Source: [miniaudio.h:6328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6328) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522) · [miniaudio.h:18619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18619) · [LMX adapter: audio.lm2:53522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53522)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_46f2261a90b4394c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_async_notification_poll_init`](../../docs/core_catalog/bindings/audio.lm2#L53557)

  **Call shape [`ma_async_notification_poll_init`](../../docs/core_catalog/bindings/audio.lm2#L53557):**

  ```lm2
  audio\miniaudio\ma_async_notification_poll_init(input_pNotificationPoll)
  ```

  **Implementation in header:** [miniaudio.h:18548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18548) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  Source: [miniaudio.h:6309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6309) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551) · [miniaudio.h:18548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18548) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_87dd068dd4d4590c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_async_notification_poll_is_signalled`](../../docs/core_catalog/bindings/audio.lm2#L52388)

  **Call shape [`ma_async_notification_poll_is_signalled`](../../docs/core_catalog/bindings/audio.lm2#L52388):**

  ```lm2
  audio\miniaudio\ma_async_notification_poll_is_signalled(input_pNotificationPoll)
  ```

  **Implementation in header:** [miniaudio.h:18560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18560) · [LMX adapter: audio.lm2:52382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52382)

  Source: [miniaudio.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6310) · [LMX adapter: audio.lm2:52382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52382) · [miniaudio.h:18560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18560) · [LMX adapter: audio.lm2:52382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52382)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_92e0c578e752caa2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_async_notification_signal`](../../docs/core_catalog/bindings/audio.lm2#L53517)

  **Call shape [`ma_async_notification_signal`](../../docs/core_catalog/bindings/audio.lm2#L53517):**

  ```lm2
  audio\miniaudio\ma_async_notification_signal(input_pNotification)
  ```

  **Implementation in header:** [miniaudio.h:18526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18526) · [LMX adapter: audio.lm2:53511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53511)

  Source: [miniaudio.h:6295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6295) · [LMX adapter: audio.lm2:53511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53511) · [miniaudio.h:18526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18526) · [LMX adapter: audio.lm2:53511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53511)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a157874b61b28c9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_init`](../../docs/core_catalog/bindings/audio.lm2#L42081)

  **Call shape [`ma_job_init`](../../docs/core_catalog/bindings/audio.lm2#L42081):**

  ```lm2
  audio\miniaudio\ma_job_init(input_code)
  ```

  **Implementation in header:** [miniaudio.h:18960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18960) · [LMX adapter: audio.lm2:42076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42076)

  Source: [miniaudio.h:6540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6540) · [LMX adapter: audio.lm2:42076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42076) · [miniaudio.h:18960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18960) · [LMX adapter: audio.lm2:42076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42076)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_047bcfa9d31522bb).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_process`](../../docs/core_catalog/bindings/audio.lm2#L53970)

  **Call shape [`ma_job_process`](../../docs/core_catalog/bindings/audio.lm2#L53970):**

  ```lm2
  audio\miniaudio\ma_job_process(input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:19013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19013) · [LMX adapter: audio.lm2:53964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53964)

  Source: [miniaudio.h:6541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6541) · [LMX adapter: audio.lm2:53964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53964) · [miniaudio.h:19013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19013) · [LMX adapter: audio.lm2:53964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53964)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_36a1abe696accfaa).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_queue_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42187)

  **Call shape [`ma_job_queue_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42187):**

  ```lm2
  audio\miniaudio\ma_job_queue_config_init(input_flags input_capacity)
  ```

  **Implementation in header:** [miniaudio.h:19055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19055) · [LMX adapter: audio.lm2:42179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42179)

  Source: [miniaudio.h:6561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6561) · [LMX adapter: audio.lm2:42179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42179) · [miniaudio.h:19055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19055) · [LMX adapter: audio.lm2:42179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42179)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc342072f3435619).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_queue_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45156)

  **Call shape [`ma_job_queue_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45156):**

  ```lm2
  audio\miniaudio\ma_job_queue_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_4387484e06f4eae6"></a>
  **LMX example · `ma_job_queue_get_heap_size`**

  A sound loading queue is configured for 16 jobs. Check whether its workspace fits in 8192 bytes.

  ```lm2
  PendingJobs:
      const: @audio\miniaudio\ma_job_queue_config: queue
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_job_queue_get_heap_size(queue, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 8192
  ```

  The query covers job records. The loaded files themselves are stored separately.

  **Implementation in header:** [miniaudio.h:19113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19113) · [LMX adapter: audio.lm2:45148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45148)

  Source: [miniaudio.h:6584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6584) · [LMX adapter: audio.lm2:45148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45148) · [miniaudio.h:19113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19113) · [LMX adapter: audio.lm2:45148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45148)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4387484e06f4eae6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_queue_init`](../../docs/core_catalog/bindings/audio.lm2#L45143)

  **Call shape [`ma_job_queue_init`](../../docs/core_catalog/bindings/audio.lm2#L45143):**

  ```lm2
  audio\miniaudio\ma_job_queue_init(input_pConfig input_pAllocationCallbacks input_pQueue)
  ```

  **Implementation in header:** [miniaudio.h:19189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19189) · [LMX adapter: audio.lm2:45132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45132)

  Source: [miniaudio.h:6586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6586) · [LMX adapter: audio.lm2:45132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45132) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0b03adb5fd73d7d3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_queue_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45127)

  **Call shape [`ma_job_queue_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45127):**

  ```lm2
  audio\miniaudio\ma_job_queue_init_preallocated(input_pConfig input_pHeap input_pQueue)
  ```

  **Implementation in header:** [miniaudio.h:19134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19134) · [LMX adapter: audio.lm2:45116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45116)

  Source: [miniaudio.h:6585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6585) · [LMX adapter: audio.lm2:45116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45116) · [miniaudio.h:19134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19134) · [LMX adapter: audio.lm2:45116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45116)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f01babc91697c13).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_queue_next`](../../docs/core_catalog/bindings/audio.lm2#L48462)

  Returns MA_CANCELLED if the next job is a quit job.

  **Call shape [`ma_job_queue_next`](../../docs/core_catalog/bindings/audio.lm2#L48462):**

  ```lm2
  audio\miniaudio\ma_job_queue_next(input_pQueue input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:19322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19322) · [LMX adapter: audio.lm2:48452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48452)

  Source: [miniaudio.h:6589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6589) · [LMX adapter: audio.lm2:48452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48452) · [miniaudio.h:19322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19322) · [LMX adapter: audio.lm2:48452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48452)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a7b9b0d0ed299aab).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_queue_post`](../../docs/core_catalog/bindings/audio.lm2#L48447)

  **Call shape [`ma_job_queue_post`](../../docs/core_catalog/bindings/audio.lm2#L48447):**

  ```lm2
  audio\miniaudio\ma_job_queue_post(input_pQueue input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:19251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19251) · [LMX adapter: audio.lm2:48438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48438)

  Source: [miniaudio.h:6588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6588) · [LMX adapter: audio.lm2:48438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48438) · [miniaudio.h:19251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19251) · [LMX adapter: audio.lm2:48438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48438)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0d7e92d74529d683).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_job_queue_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48433)

  **Call shape [`ma_job_queue_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48433):**

  ```lm2
  audio\miniaudio\ma_job_queue_uninit(input_pQueue input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:19219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19219) · [LMX adapter: audio.lm2:48425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48425)

  Source: [miniaudio.h:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6587) · [LMX adapter: audio.lm2:48425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48425) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48425)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2322bbc2ecf1bb42).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
