# Memory, synchronization and diagnostics

Memory, synchronization and diagnostics — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

These methods support audio-object memory, synchronization and diagnostics. Choose allocation and release methods together; locks and signals coordinate shared access to state.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L883) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-utilities"></a>
## Memory, synchronization and diagnostics


<a id="family-audio-log"></a>
### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `pLog`, `callback`, `onLog`, `pUserData` | Log, message handler and its user data. |
| `level`, `logLevel`, `pFormat`, `pMessage`, `args`, `varargs` | Message level, text/format and formatting arguments. |
| `error`, `result`, `pMajor`, `pMinor`, `pRevision` | Code to describe, or destinations for version components. |

- [`audio.cs_error_as_string`](../../docs/core_catalog/bindings/audio.lm2#L902)

  **Call shape [`cs_error_as_string`](../../docs/core_catalog/bindings/audio.lm2#L902):**

  ```lm2
  audio.cute_sound\cs_error_as_string(input_error)
  ```

  **Implementation in header:** [cute_sound.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-833) · [LMX adapter: audio.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-897)

  Source: [cute_sound.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-196) · [LMX adapter: audio.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-897)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_1202d70e8bc15d9d).

  <a id="reading-method-capi_1202d70e8bc15d9d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_callback_init`](../../docs/core_catalog/bindings/audio.lm2#L40622)

  **Call shape [`ma_log_callback_init`](../../docs/core_catalog/bindings/audio.lm2#L40622):**

  ```lm2
  audio.miniaudio\ma_log_callback_init(input_onLog input_pUserData)
  ```

  **Implementation in header:** [miniaudio.h:13656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13656) · [LMX adapter: audio.lm2:40615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40615)

  Source: [miniaudio.h:4569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4569) · [LMX adapter: audio.lm2:40615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40615) · [miniaudio.h:13656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13656) · [LMX adapter: audio.lm2:40615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40615)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29e435314e525369).

  <a id="reading-method-capi_29e435314e525369"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_init`](../../docs/core_catalog/bindings/audio.lm2#L41359)

  **Call shape [`ma_log_init`](../../docs/core_catalog/bindings/audio.lm2#L41359):**

  ```lm2
  audio.miniaudio\ma_log_init(input_pAllocationCallbacks input_pLog)
  ```

  **Implementation in header:** [miniaudio.h:13668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13668) · [LMX adapter: audio.lm2:41350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41350)

  Source: [miniaudio.h:4582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4582) · [LMX adapter: audio.lm2:41350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41350) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:41350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41350)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cb0fd17b8a25015d).

  <a id="reading-method-capi_cb0fd17b8a25015d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_level_to_string`](../../docs/core_catalog/bindings/audio.lm2#L39785)

  Converts a log level to a string.

  **Call shape [`ma_log_level_to_string`](../../docs/core_catalog/bindings/audio.lm2#L39785):**

  ```lm2
  audio.miniaudio\ma_log_level_to_string(input_logLevel)
  ```

  **Implementation in header:** [miniaudio.h:13615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13615) · [LMX adapter: audio.lm2:39779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39779)

  Source: [miniaudio.h:6173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6173) · [LMX adapter: audio.lm2:39779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39779) · [miniaudio.h:6176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6176) · [LMX adapter: audio.lm2:39779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39779)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_534e4b1a671bfdf6).

  <a id="reading-method-capi_534e4b1a671bfdf6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_post`](../../docs/core_catalog/bindings/audio.lm2#L45960)

  **Call shape [`ma_log_post`](../../docs/core_catalog/bindings/audio.lm2#L45960):**

  ```lm2
  audio.miniaudio\ma_log_post(input_pLog input_level input_pMessage)
  ```

  **Implementation in header:** [miniaudio.h:13777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13777) · [LMX adapter: audio.lm2:45949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45949)

  Source: [miniaudio.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4586) · [LMX adapter: audio.lm2:45949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45949) · [miniaudio.h:13777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13777) · [LMX adapter: audio.lm2:45949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45949)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29ceaf41290f4a3b).

  <a id="reading-method-capi_29ceaf41290f4a3b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_postf`](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eacdc321e51c8240)

  **Call form `ma_log_postf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [miniaudio.h:13948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13948) · [LMX description: media_miniaudio.lmx:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_miniaudio.lmx&lang=en#line-2900)

  Source: [miniaudio.h:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4588) · [LMX description: media_miniaudio.lmx:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_miniaudio.lmx&lang=en#line-2900) · [miniaudio.h:13948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13948) · [LMX description: media_miniaudio.lmx:2900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_miniaudio.lmx&lang=en#line-2900)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eacdc321e51c8240).

  <a id="reading-method-capi_eacdc321e51c8240"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_postv`](../../docs/core_catalog/bindings/audio.lm2#L45978)

  **Call shape [`ma_log_postv`](../../docs/core_catalog/bindings/audio.lm2#L45978):**

  ```lm2
  audio.miniaudio\ma_log_postv(input_pLog input_level input_pFormat input_args)
  ```

  **Implementation in header:** [miniaudio.h:13843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13843) · [LMX adapter: audio.lm2:45965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45965)

  Source: [miniaudio.h:4587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4587) · [LMX adapter: audio.lm2:45965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45965) · [miniaudio.h:13843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13843) · [LMX adapter: audio.lm2:45965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45965)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d045471fd0de1aff).

  <a id="reading-method-capi_d045471fd0de1aff"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_register_callback`](../../docs/core_catalog/bindings/audio.lm2#L45936)

  **Call shape [`ma_log_register_callback`](../../docs/core_catalog/bindings/audio.lm2#L45936):**

  ```lm2
  audio.miniaudio\ma_log_register_callback(input_pLog input_callback)
  ```

  **Implementation in header:** [miniaudio.h:13726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13726) · [LMX adapter: audio.lm2:45927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45927)

  Source: [miniaudio.h:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4584) · [LMX adapter: audio.lm2:45927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45927) · [miniaudio.h:13726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13726) · [LMX adapter: audio.lm2:45927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a49467cf5262c894).

  <a id="reading-method-capi_a49467cf5262c894"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51350)

  **Call shape [`ma_log_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51350):**

  ```lm2
  audio.miniaudio\ma_log_uninit(input_pLog)
  ```

  **Implementation in header:** [miniaudio.h:13697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13697) · [LMX adapter: audio.lm2:51345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51345)

  Source: [miniaudio.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4583) · [LMX adapter: audio.lm2:51345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51345) · [miniaudio.h:13697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13697) · [LMX adapter: audio.lm2:51345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51345)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_059a1951f0e7474b).

  <a id="reading-method-capi_059a1951f0e7474b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_log_unregister_callback`](../../docs/core_catalog/bindings/audio.lm2#L45944)

  **Call shape [`ma_log_unregister_callback`](../../docs/core_catalog/bindings/audio.lm2#L45944):**

  ```lm2
  audio.miniaudio\ma_log_unregister_callback(input_pLog input_callback)
  ```

  **Implementation in header:** [miniaudio.h:13748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13748) · [LMX adapter: audio.lm2:45927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45927)

  Source: [miniaudio.h:4585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4585) · [LMX adapter: audio.lm2:45927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45927) · [miniaudio.h:13748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-13748) · [LMX adapter: audio.lm2:45927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cc8804d1257f5dcf).

  <a id="reading-method-capi_cc8804d1257f5dcf"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_result_description`](../../docs/core_catalog/bindings/audio.lm2#L39674)

  Retrieves a human readable description of the given result code.

  **Call shape [`ma_result_description`](../../docs/core_catalog/bindings/audio.lm2#L39674):**

  ```lm2
  audio.miniaudio\ma_result_description(input_result)
  ```

  **Implementation in header:** [miniaudio.h:59125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59125) · [LMX adapter: audio.lm2:39668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39668)

  Source: [miniaudio.h:6117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6117) · [LMX adapter: audio.lm2:39668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39668) · [miniaudio.h:6120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6120) · [LMX adapter: audio.lm2:39668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39668)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e63ce2442e317b7c).

  <a id="reading-method-capi_e63ce2442e317b7c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_version`](../../docs/core_catalog/bindings/audio.lm2#L51820)

  Retrieves the version of miniaudio as separated integers. Each component can be NULL if it's not required.

  **Call shape [`ma_version`](../../docs/core_catalog/bindings/audio.lm2#L51820):**

  ```lm2
  audio.miniaudio\ma_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Implementation in header:** [miniaudio.h:12326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-12326) · [LMX adapter: audio.lm2:51813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51813)

  Source: [miniaudio.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4505) · [LMX adapter: audio.lm2:51813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51813) · [miniaudio.h:4508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4508) · [LMX adapter: audio.lm2:51813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51813)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_32c2a09d19d3fb40).

  <a id="reading-method-capi_32c2a09d19d3fb40"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_version_string`](../../docs/core_catalog/bindings/audio.lm2#L49631)

  Retrieves the version of miniaudio as a string which can be useful for logging purposes.

  **Call shape [`ma_version_string`](../../docs/core_catalog/bindings/audio.lm2#L49631):**

  ```lm2
  audio.miniaudio\ma_version_string()
  ```

  <a id="worked-capi_a73a7c7974198302"></a>
  **LMX example · `ma_version_string`**

  Obtain the audio library label for an About dialog.

  ```lm2
  VersionLabel:
      return: const: @char
      run:
          return: audio.miniaudio\ma_version_string()
  ```

  With miniaudio 0.11.26 the result is the string 0.11.26. Display it directly.

  **Implementation in header:** [miniaudio.h:12341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-12341) · [LMX adapter: audio.lm2:49625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49625)

  Source: [miniaudio.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4510) · [LMX adapter: audio.lm2:49625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49625) · [miniaudio.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4513) · [LMX adapter: audio.lm2:49625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49625)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a73a7c7974198302).

  <a id="reading-method-capi_a73a7c7974198302"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-lifetime"></a>
### Initialization and shutdown

| Arguments | Meaning and use |
| --- | --- |
| `play_frequency_in_Hz` | Playback sample rate in Hz when initializing cute_sound. |
| `user_allocator_context` | User data passed to cute_sound allocation functions. |

- [`audio.cs_init`](../../docs/core_catalog/bindings/audio.lm2#L1252)

  play_frequency_in_Hz depends on your audio files, 44100 is typical.

  **Call shape [`cs_init`](../../docs/core_catalog/bindings/audio.lm2#L1252):**

  ```lm2
  audio.cute_sound\cs_init(input_play_frequency_in_Hz input_user_allocator_context)
  ```

  <a id="worked-capi_4f9d26ab9acf7975"></a>
  **LMX example · `cs_init`**

  Collect the inputs of `cs_init` in one method description.

  ```lm2
  ReadCsInit:
      play_frequency_in_Hz :uint
      user_allocator_context :@
      return: audio.cute_sound\cs_error_t
      run:
          return: audio.cute_sound\cs_init(play_frequency_in_Hz user_allocator_context)
  ```

  Calling `run` yields a `cs_error_t` value that another method of the same input type can receive.

  **Implementation in header:** [cute_sound.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-996) · [LMX adapter: audio.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1244)

  Source: [cute_sound.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-201) · [LMX adapter: audio.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1244) · [cute_sound.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-204) · [LMX adapter: audio.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1244)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4f9d26ab9acf7975).

  <a id="reading-method-capi_4f9d26ab9acf7975"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_shutdown`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_fb6989d73ee1817e)

  **Call form `cs_shutdown`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1033) · [LMX description: bundles_extra_cute_sound.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-168)

  Source: [cute_sound.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-205) · [LMX description: bundles_extra_cute_sound.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_fb6989d73ee1817e).

  <a id="reading-method-capi_fb6989d73ee1817e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-sync"></a>
### Synchronization

| Arguments | Meaning and use |
| --- | --- |
| `pFence`, `pEvent`, `pMutex`, `pSemaphore`, `pSpinlock` | Synchronization object: initialize it, use it for waiting/signalling, then release it. |
| `initialValue` | Initial semaphore count. |
| `on_finish`, `udata` | Sound-completion callback and its user data. |

- [`audio.cs_on_music_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L1083)

  Setup a callback for whenever the current song finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

  **Call shape [`cs_on_music_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L1083):**

  ```lm2
  audio.cute_sound\cs_on_music_finished_callback(input_on_finish input_udata)
  ```

  **Implementation in header:** [cute_sound.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2289) · [LMX adapter: audio.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1075)

  Source: [cute_sound.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-316) · [LMX adapter: audio.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1075) · [cute_sound.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-321) · [LMX adapter: audio.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1075)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a66f3012e1470771).

  <a id="reading-method-capi_a66f3012e1470771"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_on_sound_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L1097)

  Setup a callback for whenever a sound finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

  **Call shape [`cs_on_sound_finished_callback`](../../docs/core_catalog/bindings/audio.lm2#L1097):**

  ```lm2
  audio.cute_sound\cs_on_sound_finished_callback(input_on_finish input_udata)
  ```

  **Implementation in header:** [cute_sound.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2283) · [LMX adapter: audio.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1088)

  Source: [cute_sound.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-309) · [LMX adapter: audio.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1088) · [cute_sound.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-314) · [LMX adapter: audio.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1088)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4a6010a2557833bc).

  <a id="reading-method-capi_4a6010a2557833bc"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_event_init`](../../docs/core_catalog/bindings/audio.lm2#L51260)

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

  **Call shape [`ma_event_init`](../../docs/core_catalog/bindings/audio.lm2#L51260):**

  ```lm2
  audio.miniaudio\ma_event_init(input_pEvent)
  ```

  <a id="worked-capi_e02146d541f2a062"></a>
  **LMX example · `ma_event_init`**

  One thread needs to tell another an audio block is ready. Initialize an event in the supplied storage.

  ```lm2
  PrepareWakeup:
      event :@audio.miniaudio\ma_event
      return: audio.miniaudio\ma_result
      run:
          return: audio.miniaudio\ma_event_init(event)
  ```

  On status 0 the event is ready. Once all threads are finished, release it with ma_event_uninit.

  **Implementation in header:** [miniaudio.h:18223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18223) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253)

  Source: [miniaudio.h:6227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6227) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253) · [miniaudio.h:6230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6230) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e02146d541f2a062).

  <a id="reading-method-capi_e02146d541f2a062"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L51266)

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

  **Call shape [`ma_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L51266):**

  ```lm2
  audio.miniaudio\ma_event_signal(input_pEvent)
  ```

  **Implementation in header:** [miniaudio.h:18304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18304) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253)

  Source: [miniaudio.h:6242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6242) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253) · [miniaudio.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6245) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_084e5f1ad934ac5d).

  <a id="reading-method-capi_084e5f1ad934ac5d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51281)

  Uninitializes an auto-reset event.

  **Call shape [`ma_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51281):**

  ```lm2
  audio.miniaudio\ma_event_uninit(input_pEvent)
  ```

  **Implementation in header:** [miniaudio.h:18265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18265) · [LMX adapter: audio.lm2:51276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51276)

  Source: [miniaudio.h:6232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6232) · [LMX adapter: audio.lm2:51276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51276) · [miniaudio.h:6235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6235) · [LMX adapter: audio.lm2:51276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51276)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2bd872b9154e58bf).

  <a id="reading-method-capi_2bd872b9154e58bf"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L51272)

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

  **Call shape [`ma_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L51272):**

  ```lm2
  audio.miniaudio\ma_event_wait(input_pEvent)
  ```

  **Implementation in header:** [miniaudio.h:18290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18290) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253)

  Source: [miniaudio.h:6237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6237) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253) · [miniaudio.h:6240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6240) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5bd7ab5bcf113319).

  <a id="reading-method-capi_5bd7ab5bcf113319"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_fence_acquire`](../../docs/core_catalog/bindings/audio.lm2#L51292)

  Increment counter.

  **Call shape [`ma_fence_acquire`](../../docs/core_catalog/bindings/audio.lm2#L51292):**

  ```lm2
  audio.miniaudio\ma_fence_acquire(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18423) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286)

  Source: [miniaudio.h:6279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6279) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286) · [miniaudio.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18423) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c71aeac282dc5568).

  <a id="reading-method-capi_c71aeac282dc5568"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_fence_init`](../../docs/core_catalog/bindings/audio.lm2#L51298)

  **Call shape [`ma_fence_init`](../../docs/core_catalog/bindings/audio.lm2#L51298):**

  ```lm2
  audio.miniaudio\ma_fence_init(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18385) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286)

  Source: [miniaudio.h:6277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6277) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286) · [miniaudio.h:18385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18385) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_54dc1a37031197e9).

  <a id="reading-method-capi_54dc1a37031197e9"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_fence_release`](../../docs/core_catalog/bindings/audio.lm2#L51304)

  Decrement counter.

  **Call shape [`ma_fence_release`](../../docs/core_catalog/bindings/audio.lm2#L51304):**

  ```lm2
  audio.miniaudio\ma_fence_release(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18453) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286)

  Source: [miniaudio.h:6280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6280) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286) · [miniaudio.h:18453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18453) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dc267795dd9778df).

  <a id="reading-method-capi_dc267795dd9778df"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_fence_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51318)

  **Call shape [`ma_fence_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51318):**

  ```lm2
  audio.miniaudio\ma_fence_uninit(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18408) · [LMX adapter: audio.lm2:51314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51314)

  Source: [miniaudio.h:6278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6278) · [LMX adapter: audio.lm2:51314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51314) · [miniaudio.h:18408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18408) · [LMX adapter: audio.lm2:51314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51314)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f780aec3eb55803).

  <a id="reading-method-capi_7f780aec3eb55803"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_fence_wait`](../../docs/core_catalog/bindings/audio.lm2#L51310)

  Wait for counter to reach 0.

  **Call shape [`ma_fence_wait`](../../docs/core_catalog/bindings/audio.lm2#L51310):**

  ```lm2
  audio.miniaudio\ma_fence_wait(input_pFence)
  ```

  **Implementation in header:** [miniaudio.h:18490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18490) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286)

  Source: [miniaudio.h:6281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6281) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286) · [miniaudio.h:18490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18490) · [LMX adapter: audio.lm2:51286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51286)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fbb452a0ff6c143f).

  <a id="reading-method-capi_fbb452a0ff6c143f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_mutex_init`](../../docs/core_catalog/bindings/audio.lm2#L51394)

  Creates a mutex.

  **Call shape [`ma_mutex_init`](../../docs/core_catalog/bindings/audio.lm2#L51394):**

  ```lm2
  audio.miniaudio\ma_mutex_init(input_pMutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A mutex must be created from a valid context. A mutex is initially unlocked.

  </details>

  **Implementation in header:** [miniaudio.h:18167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18167) · [LMX adapter: audio.lm2:51388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51388)

  Source: [miniaudio.h:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6204) · [LMX adapter: audio.lm2:51388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51388) · [miniaudio.h:6209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6209) · [LMX adapter: audio.lm2:51388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51388)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1d96999e958a7627).

  <a id="reading-method-capi_1d96999e958a7627"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_mutex_lock`](../../docs/core_catalog/bindings/audio.lm2#L51403)

  Locks a mutex with an infinite timeout.

  **Call shape [`ma_mutex_lock`](../../docs/core_catalog/bindings/audio.lm2#L51403):**

  ```lm2
  audio.miniaudio\ma_mutex_lock(input_pMutex)
  ```

  **Implementation in header:** [miniaudio.h:18194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18194) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398)

  Source: [miniaudio.h:6216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6216) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398) · [miniaudio.h:6219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6219) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e67c79f59ad202e8).

  <a id="reading-method-capi_e67c79f59ad202e8"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_mutex_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51409)

  Deletes a mutex.

  **Call shape [`ma_mutex_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51409):**

  ```lm2
  audio.miniaudio\ma_mutex_uninit(input_pMutex)
  ```

  **Implementation in header:** [miniaudio.h:18181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18181) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398)

  Source: [miniaudio.h:6211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6211) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398) · [miniaudio.h:6214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6214) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fcd7f6b68947f481).

  <a id="reading-method-capi_fcd7f6b68947f481"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_mutex_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51415)

  Unlocks a mutex.

  **Call shape [`ma_mutex_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51415):**

  ```lm2
  audio.miniaudio\ma_mutex_unlock(input_pMutex)
  ```

  **Implementation in header:** [miniaudio.h:18208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18208) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398)

  Source: [miniaudio.h:6221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6221) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398) · [miniaudio.h:6224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6224) · [LMX adapter: audio.lm2:51398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51398)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ad45a5f62e3a7ea).

  <a id="reading-method-capi_9ad45a5f62e3a7ea"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_semaphore_init`](../../docs/core_catalog/bindings/audio.lm2#L40004)

  **Call shape [`ma_semaphore_init`](../../docs/core_catalog/bindings/audio.lm2#L40004):**

  ```lm2
  audio.miniaudio\ma_semaphore_init(input_initialValue input_pSemaphore)
  ```

  **Implementation in header:** [miniaudio.h:18319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18319) · [LMX adapter: audio.lm2:39996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39996)

  Source: [miniaudio.h:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6248) · [LMX adapter: audio.lm2:39996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39996) · [miniaudio.h:18319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18319) · [LMX adapter: audio.lm2:39996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39996)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f6cdcf3483b014a7).

  <a id="reading-method-capi_f6cdcf3483b014a7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_semaphore_release`](../../docs/core_catalog/bindings/audio.lm2#L51697)

  **Call shape [`ma_semaphore_release`](../../docs/core_catalog/bindings/audio.lm2#L51697):**

  ```lm2
  audio.miniaudio\ma_semaphore_release(input_pSemaphore)
  ```

  **Implementation in header:** [miniaudio.h:18361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18361) · [LMX adapter: audio.lm2:51692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51692)

  Source: [miniaudio.h:6251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6251) · [LMX adapter: audio.lm2:51692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51692) · [miniaudio.h:18361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18361) · [LMX adapter: audio.lm2:51692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51692)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_28c18f8c0f6230e6).

  <a id="reading-method-capi_28c18f8c0f6230e6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_semaphore_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51710)

  **Call shape [`ma_semaphore_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51710):**

  ```lm2
  audio.miniaudio\ma_semaphore_uninit(input_pSemaphore)
  ```

  **Implementation in header:** [miniaudio.h:18333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18333) · [LMX adapter: audio.lm2:51706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51706)

  Source: [miniaudio.h:6249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6249) · [LMX adapter: audio.lm2:51706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51706) · [miniaudio.h:18333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18333) · [LMX adapter: audio.lm2:51706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51706)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_332334c482f0ace6).

  <a id="reading-method-capi_332334c482f0ace6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_semaphore_wait`](../../docs/core_catalog/bindings/audio.lm2#L51702)

  **Call shape [`ma_semaphore_wait`](../../docs/core_catalog/bindings/audio.lm2#L51702):**

  ```lm2
  audio.miniaudio\ma_semaphore_wait(input_pSemaphore)
  ```

  **Implementation in header:** [miniaudio.h:18347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18347) · [LMX adapter: audio.lm2:51692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51692)

  Source: [miniaudio.h:6250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6250) · [LMX adapter: audio.lm2:51692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51692) · [miniaudio.h:18347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18347) · [LMX adapter: audio.lm2:51692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51692)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5959b84a5c7d8cf6).

  <a id="reading-method-capi_5959b84a5c7d8cf6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_spinlock_lock`](../../docs/core_catalog/bindings/audio.lm2#L51841)

  Locks a spinlock.

  **Call shape [`ma_spinlock_lock`](../../docs/core_catalog/bindings/audio.lm2#L51841):**

  ```lm2
  audio.miniaudio\ma_spinlock_lock(input_pSpinlock)
  ```

  **Implementation in header:** [miniaudio.h:17620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-17620) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835)

  Source: [miniaudio.h:6186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6186) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835) · [miniaudio.h:6189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6189) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9839fbef21f26f6).

  <a id="reading-method-capi_b9839fbef21f26f6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spinlock_lock_noyield`](../../docs/core_catalog/bindings/audio.lm2#L51847)

  Locks a spinlock, but does not yield() when looping.

  **Call shape [`ma_spinlock_lock_noyield`](../../docs/core_catalog/bindings/audio.lm2#L51847):**

  ```lm2
  audio.miniaudio\ma_spinlock_lock_noyield(input_pSpinlock)
  ```

  **Implementation in header:** [miniaudio.h:17625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-17625) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835)

  Source: [miniaudio.h:6191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6191) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835) · [miniaudio.h:6194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6194) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_787a7cc7332d57e5).

  <a id="reading-method-capi_787a7cc7332d57e5"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_spinlock_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51853)

  Unlocks a spinlock.

  **Call shape [`ma_spinlock_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51853):**

  ```lm2
  audio.miniaudio\ma_spinlock_unlock(input_pSpinlock)
  ```

  **Implementation in header:** [miniaudio.h:17630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-17630) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835)

  Source: [miniaudio.h:6196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6196) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835) · [miniaudio.h:6199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6199) · [LMX adapter: audio.lm2:51835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51835)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_956cf8c8630f013d).

  <a id="reading-method-capi_956cf8c8630f013d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-memory"></a>
### Memory

| Arguments | Meaning and use |
| --- | --- |
| `sz`, `alignment`, `p` | Byte size, required alignment and existing block for reallocation/freeing. |
| `pAllocator`, `pConfig`, `capacity`, `pSlot`, `slot` | Fixed-slot allocator, its configuration/capacity and the slot being allocated or returned. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio.ma_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L41319)

  Free's an aligned malloc'd buffer.

  **Call shape [`ma_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L41319):**

  ```lm2
  audio.miniaudio\ma_aligned_free(input_p input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59279) · [LMX adapter: audio.lm2:41310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41310)

  Source: [miniaudio.h:6147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6147) · [LMX adapter: audio.lm2:41310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41310) · [miniaudio.h:6150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6150) · [LMX adapter: audio.lm2:41310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41310)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea5c7820c9d13182).

  <a id="reading-method-capi_ea5c7820c9d13182"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_aligned_malloc`](../../docs/core_catalog/bindings/audio.lm2#L49600)

  Performs an aligned malloc, with the assumption that the alignment is a power of 2.

  **Call shape [`ma_aligned_malloc`](../../docs/core_catalog/bindings/audio.lm2#L49600):**

  ```lm2
  audio.miniaudio\ma_aligned_malloc(input_sz input_alignment input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59256) · [LMX adapter: audio.lm2:49590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49590)

  Source: [miniaudio.h:6142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6142) · [LMX adapter: audio.lm2:49590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49590) · [miniaudio.h:6145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6145) · [LMX adapter: audio.lm2:49590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49590)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1ae82074359cf879).

  <a id="reading-method-capi_1ae82074359cf879"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_calloc`](../../docs/core_catalog/bindings/audio.lm2#L49577)

  calloc()

  **Call shape [`ma_calloc`](../../docs/core_catalog/bindings/audio.lm2#L49577):**

  ```lm2
  audio.miniaudio\ma_calloc(input_sz input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59216) · [LMX adapter: audio.lm2:49568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49568)

  Source: [miniaudio.h:6127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6127) · [LMX adapter: audio.lm2:49568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49568) · [miniaudio.h:6130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6130) · [LMX adapter: audio.lm2:49568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49568)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_60af6d641839866c).

  <a id="reading-method-capi_60af6d641839866c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_free`](../../docs/core_catalog/bindings/audio.lm2#L41328)

  free()

  **Call shape [`ma_free`](../../docs/core_catalog/bindings/audio.lm2#L41328):**

  ```lm2
  audio.miniaudio\ma_free(input_p input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59239) · [LMX adapter: audio.lm2:41310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41310)

  Source: [miniaudio.h:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6137) · [LMX adapter: audio.lm2:41310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41310) · [miniaudio.h:6140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6140) · [LMX adapter: audio.lm2:41310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41310)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e657138045e46d06).

  <a id="reading-method-capi_e657138045e46d06"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_malloc`](../../docs/core_catalog/bindings/audio.lm2#L49585)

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

  **Call shape [`ma_malloc`](../../docs/core_catalog/bindings/audio.lm2#L49585):**

  ```lm2
  audio.miniaudio\ma_malloc(input_sz input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59203) · [LMX adapter: audio.lm2:49568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49568)

  Source: [miniaudio.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6122) · [LMX adapter: audio.lm2:49568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49568) · [miniaudio.h:6125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6125) · [LMX adapter: audio.lm2:49568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49568)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_de71c0397be9a43b).

  <a id="reading-method-capi_de71c0397be9a43b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_realloc`](../../docs/core_catalog/bindings/audio.lm2#L41345)

  realloc()

  **Call shape [`ma_realloc`](../../docs/core_catalog/bindings/audio.lm2#L41345):**

  ```lm2
  audio.miniaudio\ma_realloc(input_p input_sz input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:59226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-59226) · [LMX adapter: audio.lm2:41333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41333)

  Source: [miniaudio.h:6132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6132) · [LMX adapter: audio.lm2:41333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41333) · [miniaudio.h:6135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6135) · [LMX adapter: audio.lm2:41333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41333)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc1f2008d46c06d8).

  <a id="reading-method-capi_fc1f2008d46c06d8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_slot_allocator_alloc`](../../docs/core_catalog/bindings/audio.lm2#L48050)

  **Call shape [`ma_slot_allocator_alloc`](../../docs/core_catalog/bindings/audio.lm2#L48050):**

  ```lm2
  audio.miniaudio\ma_slot_allocator_alloc(input_pAllocator input_pSlot)
  ```

  **Implementation in header:** [miniaudio.h:18813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18813) · [LMX adapter: audio.lm2:48042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48042)

  Source: [miniaudio.h:6385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6385) · [LMX adapter: audio.lm2:48042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48042) · [miniaudio.h:18813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18813) · [LMX adapter: audio.lm2:48042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48042)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4b0d89e4763a7600).

  <a id="reading-method-capi_4b0d89e4763a7600"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_slot_allocator_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39717)

  **Call shape [`ma_slot_allocator_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39717):**

  ```lm2
  audio.miniaudio\ma_slot_allocator_config_init(input_capacity)
  ```

  **Implementation in header:** [miniaudio.h:18660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18660) · [LMX adapter: audio.lm2:39712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39712)

  Source: [miniaudio.h:6361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6361) · [LMX adapter: audio.lm2:39712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39712) · [miniaudio.h:18660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18660) · [LMX adapter: audio.lm2:39712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39712)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4fafbf210b397b1d).

  <a id="reading-method-capi_4fafbf210b397b1d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_slot_allocator_free`](../../docs/core_catalog/bindings/audio.lm2#L48024)

  **Call shape [`ma_slot_allocator_free`](../../docs/core_catalog/bindings/audio.lm2#L48024):**

  ```lm2
  audio.miniaudio\ma_slot_allocator_free(input_pAllocator input_slot)
  ```

  **Implementation in header:** [miniaudio.h:18879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18879) · [LMX adapter: audio.lm2:48016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48016)

  Source: [miniaudio.h:6386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6386) · [LMX adapter: audio.lm2:48016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48016) · [miniaudio.h:18879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18879) · [LMX adapter: audio.lm2:48016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48016)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a3c030931dcce47).

  <a id="reading-method-capi_2a3c030931dcce47"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_slot_allocator_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43420)

  **Call shape [`ma_slot_allocator_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43420):**

  ```lm2
  audio.miniaudio\ma_slot_allocator_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_001e15fcf997029e"></a>
  **LMX example · `ma_slot_allocator_get_heap_size`**

  Configure 64 slots for simultaneous voices and check a 1024-byte budget for bookkeeping.

  ```lm2
  VoiceSlots:
      const: slots :@audio.miniaudio\ma_slot_allocator_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_slot_allocator_get_heap_size(slots, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 1024
  ```

  This sizes the slot allocator. Voice data needs its own storage.

  **Implementation in header:** [miniaudio.h:18721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18721) · [LMX adapter: audio.lm2:43411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43411)

  Source: [miniaudio.h:6381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6381) · [LMX adapter: audio.lm2:43411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43411) · [miniaudio.h:18721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18721) · [LMX adapter: audio.lm2:43411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43411)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_001e15fcf997029e).

  <a id="reading-method-capi_001e15fcf997029e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_slot_allocator_init`](../../docs/core_catalog/bindings/audio.lm2#L43406)

  **Call shape [`ma_slot_allocator_init`](../../docs/core_catalog/bindings/audio.lm2#L43406):**

  ```lm2
  audio.miniaudio\ma_slot_allocator_init(input_pConfig input_pAllocationCallbacks input_pAllocator)
  ```

  **Implementation in header:** [miniaudio.h:18772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18772) · [LMX adapter: audio.lm2:43394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43394)

  Source: [miniaudio.h:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6383) · [LMX adapter: audio.lm2:43394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43394) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:43394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43394)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a9705985d68de81).

  <a id="reading-method-capi_6a9705985d68de81"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_slot_allocator_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43389)

  **Call shape [`ma_slot_allocator_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43389):**

  ```lm2
  audio.miniaudio\ma_slot_allocator_init_preallocated(input_pConfig input_pHeap input_pAllocator)
  ```

  **Implementation in header:** [miniaudio.h:18742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18742) · [LMX adapter: audio.lm2:43377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43377)

  Source: [miniaudio.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6382) · [LMX adapter: audio.lm2:43377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43377) · [miniaudio.h:18742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18742) · [LMX adapter: audio.lm2:43377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43377)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a9da250129408c3).

  <a id="reading-method-capi_2a9da250129408c3"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_slot_allocator_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48037)

  **Call shape [`ma_slot_allocator_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48037):**

  ```lm2
  audio.miniaudio\ma_slot_allocator_uninit(input_pAllocator input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:18802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18802) · [LMX adapter: audio.lm2:48029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48029)

  Source: [miniaudio.h:6384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6384) · [LMX adapter: audio.lm2:48029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48029) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48029)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6fb6735dc8be165d).

  <a id="reading-method-capi_6fb6735dc8be165d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-jobs"></a>
### Job queues and notifications

| Arguments | Meaning and use |
| --- | --- |
| `pQueue`, `pJob`, `code` | Queue, transferred job and its operation code. |
| `capacity`, `flags`, `pConfig` | Queue capacity, operating flags and settings. |
| `pNotification`, `pNotificationEvent`, `pNotificationPoll` | Completion notification represented by an event or a polled state. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio.ma_async_notification_event_init`](../../docs/core_catalog/bindings/audio.lm2#L50889)

  **Call shape [`ma_async_notification_event_init`](../../docs/core_catalog/bindings/audio.lm2#L50889):**

  ```lm2
  audio.miniaudio\ma_async_notification_event_init(input_pNotificationEvent)
  ```

  **Implementation in header:** [miniaudio.h:18575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18575) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883)

  Source: [miniaudio.h:6326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6326) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883) · [miniaudio.h:18575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18575) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d7a0979b719f39b).

  <a id="reading-method-capi_4d7a0979b719f39b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_async_notification_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L50895)

  **Call shape [`ma_async_notification_event_signal`](../../docs/core_catalog/bindings/audio.lm2#L50895):**

  ```lm2
  audio.miniaudio\ma_async_notification_event_signal(input_pNotificationEvent)
  ```

  **Implementation in header:** [miniaudio.h:18636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18636) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883)

  Source: [miniaudio.h:6329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6329) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883) · [miniaudio.h:18636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18636) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee2e3e24788bf908).

  <a id="reading-method-capi_ee2e3e24788bf908"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_async_notification_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50901)

  **Call shape [`ma_async_notification_event_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50901):**

  ```lm2
  audio.miniaudio\ma_async_notification_event_uninit(input_pNotificationEvent)
  ```

  **Implementation in header:** [miniaudio.h:18601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18601) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883)

  Source: [miniaudio.h:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6327) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883) · [miniaudio.h:18601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18601) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_12136ca005fa4501).

  <a id="reading-method-capi_12136ca005fa4501"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_async_notification_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L50907)

  **Call shape [`ma_async_notification_event_wait`](../../docs/core_catalog/bindings/audio.lm2#L50907):**

  ```lm2
  audio.miniaudio\ma_async_notification_event_wait(input_pNotificationEvent)
  ```

  **Implementation in header:** [miniaudio.h:18619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18619) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883)

  Source: [miniaudio.h:6328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6328) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883) · [miniaudio.h:18619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18619) · [LMX adapter: audio.lm2:50883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50883)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_46f2261a90b4394c).

  <a id="reading-method-capi_46f2261a90b4394c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_async_notification_poll_init`](../../docs/core_catalog/bindings/audio.lm2#L50918)

  **Call shape [`ma_async_notification_poll_init`](../../docs/core_catalog/bindings/audio.lm2#L50918):**

  ```lm2
  audio.miniaudio\ma_async_notification_poll_init(input_pNotificationPoll)
  ```

  **Implementation in header:** [miniaudio.h:18548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18548) · [LMX adapter: audio.lm2:50912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50912)

  Source: [miniaudio.h:6309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6309) · [LMX adapter: audio.lm2:50912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50912) · [miniaudio.h:18548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18548) · [LMX adapter: audio.lm2:50912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50912)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_87dd068dd4d4590c).

  <a id="reading-method-capi_87dd068dd4d4590c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_async_notification_poll_is_signalled`](../../docs/core_catalog/bindings/audio.lm2#L49750)

  **Call shape [`ma_async_notification_poll_is_signalled`](../../docs/core_catalog/bindings/audio.lm2#L49750):**

  ```lm2
  audio.miniaudio\ma_async_notification_poll_is_signalled(input_pNotificationPoll)
  ```

  **Implementation in header:** [miniaudio.h:18560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18560) · [LMX adapter: audio.lm2:49744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49744)

  Source: [miniaudio.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6310) · [LMX adapter: audio.lm2:49744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49744) · [miniaudio.h:18560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18560) · [LMX adapter: audio.lm2:49744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49744)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_92e0c578e752caa2).

  <a id="reading-method-capi_92e0c578e752caa2"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_async_notification_signal`](../../docs/core_catalog/bindings/audio.lm2#L50878)

  **Call shape [`ma_async_notification_signal`](../../docs/core_catalog/bindings/audio.lm2#L50878):**

  ```lm2
  audio.miniaudio\ma_async_notification_signal(input_pNotification)
  ```

  **Implementation in header:** [miniaudio.h:18526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18526) · [LMX adapter: audio.lm2:50872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50872)

  Source: [miniaudio.h:6295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6295) · [LMX adapter: audio.lm2:50872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50872) · [miniaudio.h:18526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18526) · [LMX adapter: audio.lm2:50872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50872)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a157874b61b28c9).

  <a id="reading-method-capi_9a157874b61b28c9"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_init`](../../docs/core_catalog/bindings/audio.lm2#L39684)

  **Call shape [`ma_job_init`](../../docs/core_catalog/bindings/audio.lm2#L39684):**

  ```lm2
  audio.miniaudio\ma_job_init(input_code)
  ```

  **Implementation in header:** [miniaudio.h:18960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18960) · [LMX adapter: audio.lm2:39679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39679)

  Source: [miniaudio.h:6540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6540) · [LMX adapter: audio.lm2:39679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39679) · [miniaudio.h:18960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-18960) · [LMX adapter: audio.lm2:39679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39679)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_047bcfa9d31522bb).

  <a id="reading-method-capi_047bcfa9d31522bb"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_process`](../../docs/core_catalog/bindings/audio.lm2#L51329)

  **Call shape [`ma_job_process`](../../docs/core_catalog/bindings/audio.lm2#L51329):**

  ```lm2
  audio.miniaudio\ma_job_process(input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:19013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19013) · [LMX adapter: audio.lm2:51323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51323)

  Source: [miniaudio.h:6541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6541) · [LMX adapter: audio.lm2:51323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51323) · [miniaudio.h:19013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19013) · [LMX adapter: audio.lm2:51323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51323)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_36a1abe696accfaa).

  <a id="reading-method-capi_36a1abe696accfaa"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_queue_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39775)

  **Call shape [`ma_job_queue_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39775):**

  ```lm2
  audio.miniaudio\ma_job_queue_config_init(input_flags input_capacity)
  ```

  **Implementation in header:** [miniaudio.h:19055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19055) · [LMX adapter: audio.lm2:39768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39768)

  Source: [miniaudio.h:6561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6561) · [LMX adapter: audio.lm2:39768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39768) · [miniaudio.h:19055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19055) · [LMX adapter: audio.lm2:39768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39768)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc342072f3435619).

  <a id="reading-method-capi_fc342072f3435619"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_queue_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42580)

  **Call shape [`ma_job_queue_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42580):**

  ```lm2
  audio.miniaudio\ma_job_queue_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_4387484e06f4eae6"></a>
  **LMX example · `ma_job_queue_get_heap_size`**

  A sound loading queue is configured for 16 jobs. Check whether its workspace fits in 8192 bytes.

  ```lm2
  PendingJobs:
      const: queue :@audio.miniaudio\ma_job_queue_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_job_queue_get_heap_size(queue, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 8192
  ```

  The query covers job records. The loaded files themselves are stored separately.

  **Implementation in header:** [miniaudio.h:19113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19113) · [LMX adapter: audio.lm2:42572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42572)

  Source: [miniaudio.h:6584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6584) · [LMX adapter: audio.lm2:42572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42572) · [miniaudio.h:19113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19113) · [LMX adapter: audio.lm2:42572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42572)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4387484e06f4eae6).

  <a id="reading-method-capi_4387484e06f4eae6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_queue_init`](../../docs/core_catalog/bindings/audio.lm2#L42567)

  **Call shape [`ma_job_queue_init`](../../docs/core_catalog/bindings/audio.lm2#L42567):**

  ```lm2
  audio.miniaudio\ma_job_queue_init(input_pConfig input_pAllocationCallbacks input_pQueue)
  ```

  **Implementation in header:** [miniaudio.h:19189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19189) · [LMX adapter: audio.lm2:42556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42556)

  Source: [miniaudio.h:6586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6586) · [LMX adapter: audio.lm2:42556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42556) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:42556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42556)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0b03adb5fd73d7d3).

  <a id="reading-method-capi_0b03adb5fd73d7d3"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_queue_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42551)

  **Call shape [`ma_job_queue_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42551):**

  ```lm2
  audio.miniaudio\ma_job_queue_init_preallocated(input_pConfig input_pHeap input_pQueue)
  ```

  **Implementation in header:** [miniaudio.h:19134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19134) · [LMX adapter: audio.lm2:42540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42540)

  Source: [miniaudio.h:6585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6585) · [LMX adapter: audio.lm2:42540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42540) · [miniaudio.h:19134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19134) · [LMX adapter: audio.lm2:42540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42540)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f01babc91697c13).

  <a id="reading-method-capi_6f01babc91697c13"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_queue_next`](../../docs/core_catalog/bindings/audio.lm2#L45860)

  Returns MA_CANCELLED if the next job is a quit job.

  **Call shape [`ma_job_queue_next`](../../docs/core_catalog/bindings/audio.lm2#L45860):**

  ```lm2
  audio.miniaudio\ma_job_queue_next(input_pQueue input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:19322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19322) · [LMX adapter: audio.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45850)

  Source: [miniaudio.h:6589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6589) · [LMX adapter: audio.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45850) · [miniaudio.h:19322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19322) · [LMX adapter: audio.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45850)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a7b9b0d0ed299aab).

  <a id="reading-method-capi_a7b9b0d0ed299aab"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_queue_post`](../../docs/core_catalog/bindings/audio.lm2#L45845)

  **Call shape [`ma_job_queue_post`](../../docs/core_catalog/bindings/audio.lm2#L45845):**

  ```lm2
  audio.miniaudio\ma_job_queue_post(input_pQueue input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:19251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19251) · [LMX adapter: audio.lm2:45836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45836)

  Source: [miniaudio.h:6588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6588) · [LMX adapter: audio.lm2:45836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45836) · [miniaudio.h:19251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19251) · [LMX adapter: audio.lm2:45836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45836)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0d7e92d74529d683).

  <a id="reading-method-capi_0d7e92d74529d683"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`audio.ma_job_queue_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45831)

  **Call shape [`ma_job_queue_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45831):**

  ```lm2
  audio.miniaudio\ma_job_queue_uninit(input_pQueue input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:19219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19219) · [LMX adapter: audio.lm2:45823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45823)

  Source: [miniaudio.h:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6587) · [LMX adapter: audio.lm2:45823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45823) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45823)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2322bbc2ecf1bb42).

  <a id="reading-method-capi_2322bbc2ecf1bb42"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
