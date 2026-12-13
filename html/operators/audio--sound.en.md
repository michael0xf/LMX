# Playback and sound control

Playback and sound control — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A sound object connects a source to playback. After loading, set volume, looping and position, start playback and update settings while it plays. Fades and scheduled starts use engine time or PCM frames according to the interface.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L918) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-sound"></a>
## Playback and sound control

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `sound`, `audio`, `pEngine` | Playing sound, group or loaded data, and the engine owning the sound. |
| `volume_0_to_1`, `pitch` | cute_sound linear volume and pitch/playback-rate multiplier. |
| `volumeBeg`, `volumeEnd` | Fade start/end linear volume; −1 in miniaudio selects the current volume. |
| `fadeLengthInFrames`, `absoluteGlobalTimeInFrames`, `pCursor`, `pLength` | Duration/time and positions measured in PCM frames. |
| `fadeLengthInMilliseconds`, `absoluteGlobalTimeInMilliseconds` | Fade duration or start time in milliseconds. |
| `fade_in_time`, `fade_out_time`, `time_in_seconds` | cute_sound times are in seconds. |
| `flags`, `pFilePath`, `pDataSource`, `pConfig` | Sound creation flags, file/source and settings. |

- [`audio\cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L1413)

  **Call shape [`cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L1413):**

  ```lm2
  audio\cute_sound\cs_get_channel_count(input_audio)
  ```

  **Implementation in header:** [cute_sound.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1748) · [LMX adapter: audio.lm2:1407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

  Source: [cute_sound.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-272) · [LMX adapter: audio.lm2:1407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_148441c4effa8003).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_context_ptr`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a8e5ffa270ef66d6)

  Sometimes useful for dynamic library shenanigans.

  **Call form `cs_get_context_ptr`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1506) · [LMX description: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72)

  Source: [cute_sound.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-215) · [LMX description: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72) · [cute_sound.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-218) · [LMX description: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a8e5ffa270ef66d6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_global_context`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_47bce27fc57079dd)

  **Call form `cs_get_global_context`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2418) · [LMX description: bundles_extra_cute_sound.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-73)

  Source: [cute_sound.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-344) · [LMX description: bundles_extra_cute_sound.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_47bce27fc57079dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_global_user_allocator_context`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b2c2a06f20113d85)

  **Call form `cs_get_global_user_allocator_context`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2428) · [LMX description: bundles_extra_cute_sound.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-74)

  Source: [cute_sound.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-347) · [LMX description: bundles_extra_cute_sound.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b2c2a06f20113d85).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L1419)

  **Call shape [`cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L1419):**

  ```lm2
  audio\cute_sound\cs_get_sample_count(input_audio)
  ```

  **Implementation in header:** [cute_sound.h:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1743) · [LMX adapter: audio.lm2:1407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

  Source: [cute_sound.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-271) · [LMX adapter: audio.lm2:1407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_ea9c8edf52ca843e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L1425)

  **Call shape [`cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L1425):**

  ```lm2
  audio\cute_sound\cs_get_sample_rate(input_audio)
  ```

  **Implementation in header:** [cute_sound.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1738) · [LMX adapter: audio.lm2:1407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

  Source: [cute_sound.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-270) · [LMX adapter: audio.lm2:1407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_702e3d9a649549bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1325)

  **Call shape [`cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1325):**

  ```lm2
  audio\cute_sound\cs_music_crossfade(input_audio input_cross_fade_time)
  ```

  **Implementation in header:** [cute_sound.h:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2170) · [LMX adapter: audio.lm2:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1318)

  Source: [cute_sound.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-285) · [LMX adapter: audio.lm2:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1318)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3d2529c4d22f8de7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_get_time`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_e48951ff974beadc)

  **Call form `cs_music_get_time`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2241) · [LMX description: bundles_extra_cute_sound.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-131)

  Source: [cute_sound.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-286) · [LMX description: bundles_extra_cute_sound.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-131)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_e48951ff974beadc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_pause`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7dc688770ee49b7b)

  **Call form `cs_music_pause`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2075) · [LMX description: bundles_extra_cute_sound.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-132)

  Source: [cute_sound.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-279) · [LMX description: bundles_extra_cute_sound.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7dc688770ee49b7b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1335)

  **Call shape [`cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1335):**

  ```lm2
  audio\cute_sound\cs_music_play(input_audio input_fade_in_time)
  ```

  **Implementation in header:** [cute_sound.h:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1965) · [LMX adapter: audio.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1329)

  Source: [cute_sound.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-277) · [LMX adapter: audio.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1329)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_1cadecee0587ccb2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_resume`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3ea1f11521777fe6)

  **Call form `cs_music_resume`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2085) · [LMX description: bundles_extra_cute_sound.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-134)

  Source: [cute_sound.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-280) · [LMX description: bundles_extra_cute_sound.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-134)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3ea1f11521777fe6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L1377)

  **Call shape [`cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L1377):**

  ```lm2
  audio\cute_sound\cs_music_set_loop(input_true_to_loop)
  ```

  **Implementation in header:** [cute_sound.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2068) · [LMX adapter: audio.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1373)

  Source: [cute_sound.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-283) · [LMX adapter: audio.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1373)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_89962fa106e38188).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1118)

  **Call shape [`cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1118):**

  ```lm2
  audio\cute_sound\cs_music_set_pitch(input_pitch)
  ```

  **Implementation in header:** [cute_sound.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2061) · [LMX adapter: audio.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1114)

  Source: [cute_sound.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-282) · [LMX adapter: audio.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1114)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a56a5c3298250b45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1084)

  **Call shape [`cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1084):**

  ```lm2
  audio\cute_sound\cs_music_set_time(input_time_in_seconds)
  ```

  **Implementation in header:** [cute_sound.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2247) · [LMX adapter: audio.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1079)

  Source: [cute_sound.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-287) · [LMX adapter: audio.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1079)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_eedff240b515718a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1126)

  **Call shape [`cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1126):**

  ```lm2
  audio\cute_sound\cs_music_set_volume(input_volume_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2053) · [LMX adapter: audio.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

  Source: [cute_sound.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-281) · [LMX adapter: audio.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_503d3bc3f195349f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L1102)

  **Call shape [`cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L1102):**

  ```lm2
  audio\cute_sound\cs_music_stop(input_fade_out_time)
  ```

  **Implementation in header:** [cute_sound.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1985) · [LMX adapter: audio.lm2:1098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1098)

  Source: [cute_sound.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-278) · [LMX adapter: audio.lm2:1098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1098)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7c97e9ac89f1961f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1347)

  **Call shape [`cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1347):**

  ```lm2
  audio\cute_sound\cs_music_switch_to(input_audio input_fade_out_time input_fade_in_time)
  ```

  **Implementation in header:** [cute_sound.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2093) · [LMX adapter: audio.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1340)

  Source: [cute_sound.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-284) · [LMX adapter: audio.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1340)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_33b3852c63e40e93).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1313)

  **Call shape [`cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1313):**

  ```lm2
  audio\cute_sound\cs_play_sound(input_audio input_params)
  ```

  **Implementation in header:** [cute_sound.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2276) · [LMX adapter: audio.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1305)

  Source: [cute_sound.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-307) · [LMX adapter: audio.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1305)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_08bac8d509749d6c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1394)

  **Call shape [`cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1394):**

  ```lm2
  audio\cute_sound\cs_set_context_ptr(input_ctx)
  ```

  **Implementation in header:** [cute_sound.h:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1511) · [LMX adapter: audio.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1390)

  Source: [cute_sound.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-219) · [LMX adapter: audio.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1390)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a6eb0537847c77f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1386)

  **Call shape [`cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1386):**

  ```lm2
  audio\cute_sound\cs_set_global_context(input_context)
  ```

  **Implementation in header:** [cute_sound.h:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2423) · [LMX adapter: audio.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1382)

  Source: [cute_sound.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-345) · [LMX adapter: audio.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1382)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_ffdbbd59267083d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L1369)

  **Call shape [`cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L1369):**

  ```lm2
  audio\cute_sound\cs_set_global_pause(input_true_for_paused)
  ```

  **Implementation in header:** [cute_sound.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1167) · [LMX adapter: audio.lm2:1365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1365)

  Source: [cute_sound.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-213) · [LMX adapter: audio.lm2:1365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1365)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_0c9293dc712899c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1402)

  **Call shape [`cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1402):**

  ```lm2
  audio\cute_sound\cs_set_global_user_allocator_context(input_user_allocator_context)
  ```

  **Implementation in header:** [cute_sound.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2433) · [LMX adapter: audio.lm2:1398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1398)

  Source: [cute_sound.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-348) · [LMX adapter: audio.lm2:1398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1398)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a412059b43d1819c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L1131)

  **Call shape [`cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L1131):**

  ```lm2
  audio\cute_sound\cs_set_global_volume(input_volume_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1154) · [LMX adapter: audio.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

  Source: [cute_sound.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-211) · [LMX adapter: audio.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a85adf3c5a826d5f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L1136)

  **Call shape [`cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L1136):**

  ```lm2
  audio\cute_sound\cs_set_playing_sounds_volume(input_volume_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2400) · [LMX adapter: audio.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

  Source: [cute_sound.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-338) · [LMX adapter: audio.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_957767f60272f4ab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1041)

  **Call shape [`cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1041):**

  ```lm2
  audio\cute_sound\cs_sound_get_is_looped(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2309) · [LMX adapter: audio.lm2:1035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

  Source: [cute_sound.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-325) · [LMX adapter: audio.lm2:1035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_dd47d890ba72d688).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1047)

  **Call shape [`cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1047):**

  ```lm2
  audio\cute_sound\cs_sound_get_is_paused(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2302) · [LMX adapter: audio.lm2:1035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

  Source: [cute_sound.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-324) · [LMX adapter: audio.lm2:1035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7b5137610f41bcf7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1025)

  **Call shape [`cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1025):**

  ```lm2
  audio\cute_sound\cs_sound_get_pitch(input_sound)
  ```

  <a id="worked-capi_36985fb4bc066506"></a>
  **LMX example · `cs_sound_get_pitch`**

  Measure how far the result of `cs_sound_get_pitch` lies from `reference`.

  ```lm2
  float:
      observed := audio\cute_sound\cs_sound_get_pitch(sound)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [cute_sound.h:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2323) · [LMX adapter: audio.lm2:1013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

  Source: [cute_sound.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-327) · [LMX adapter: audio.lm2:1013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_36985fb4bc066506).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L1009)

  **Call shape [`cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L1009):**

  ```lm2
  audio\cute_sound\cs_sound_get_time(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2337) · [LMX adapter: audio.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1003)

  Source: [cute_sound.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-329) · [LMX adapter: audio.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1003)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_6ba9e60f3882ef6f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L1031)

  **Call shape [`cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L1031):**

  ```lm2
  audio\cute_sound\cs_sound_get_volume(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2316) · [LMX adapter: audio.lm2:1013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

  Source: [cute_sound.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-326) · [LMX adapter: audio.lm2:1013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_243b8a34509b5493).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L1053)

  **Call shape [`cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L1053):**

  ```lm2
  audio\cute_sound\cs_sound_is_active(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2295) · [LMX adapter: audio.lm2:1035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

  Source: [cute_sound.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-323) · [LMX adapter: audio.lm2:1035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_767e52337702525b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_params_default`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_c6f877a128719520)

  **Call form `cs_sound_params_default`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2259) · [LMX description: bundles_extra_cute_sound.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-176)

  Source: [cute_sound.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-305) · [LMX description: bundles_extra_cute_sound.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-176)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_c6f877a128719520).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1264)

  **Call shape [`cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1264):**

  ```lm2
  audio\cute_sound\cs_sound_set_is_looped(input_sound input_true_for_looped)
  ```

  **Implementation in header:** [cute_sound.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2351) · [LMX adapter: audio.lm2:1257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1257)

  Source: [cute_sound.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-331) · [LMX adapter: audio.lm2:1257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1257)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_114943e2bcdfc1df).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1275)

  **Call shape [`cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1275):**

  ```lm2
  audio\cute_sound\cs_sound_set_is_paused(input_sound input_true_for_paused)
  ```

  **Implementation in header:** [cute_sound.h:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2344) · [LMX adapter: audio.lm2:1268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1268)

  Source: [cute_sound.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-330) · [LMX adapter: audio.lm2:1268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1268)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4f684c4067c483db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1241)

  **Call shape [`cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1241):**

  ```lm2
  audio\cute_sound\cs_sound_set_pitch(input_sound input_pitch)
  ```

  **Implementation in header:** [cute_sound.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2366) · [LMX adapter: audio.lm2:1234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1234)

  Source: [cute_sound.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-334) · [LMX adapter: audio.lm2:1234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1234)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4fb33356b7fd8cd7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1218)

  **Call shape [`cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1218):**

  ```lm2
  audio\cute_sound\cs_sound_set_time(input_sound input_time_in_seconds)
  ```

  **Implementation in header:** [cute_sound.h:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2383) · [LMX adapter: audio.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1210)

  Source: [cute_sound.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-335) · [LMX adapter: audio.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1210)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_2fcbd5f51cd3a7be).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1252)

  **Call shape [`cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1252):**

  ```lm2
  audio\cute_sound\cs_sound_set_volume(input_sound input_volume_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2358) · [LMX adapter: audio.lm2:1245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1245)

  Source: [cute_sound.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-332) · [LMX adapter: audio.lm2:1245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1245)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_073e430a0248fa8b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L1062)

  **Call shape [`cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L1062):**

  ```lm2
  audio\cute_sound\cs_sound_stop(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2393) · [LMX adapter: audio.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1057)

  Source: [cute_sound.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-336) · [LMX adapter: audio.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1057)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_327f4aca1e1e9295).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_stop_all_playing_sounds`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_5a40d38de1f7933b)

  **Call form `cs_stop_all_playing_sounds`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2406) · [LMX description: bundles_extra_cute_sound.lmx:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-184)

  Source: [cute_sound.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-339) · [LMX description: bundles_extra_cute_sound.lmx:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_5a40d38de1f7933b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L53557)

  **Call shape [`ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L53557):**

  ```lm2
  audio\miniaudio\ma_sound_at_end(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79685) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  Source: [miniaudio.h:11480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11480) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9aeacaf20ba9a221).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52858)

  Deprecated. Will be removed in version 0.12. Use ma_sound_config_2() instead.

  **Call shape [`ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52858):**

  ```lm2
  audio\miniaudio\ma_sound_config_init()
  ```

  **Implementation in header:** [miniaudio.h:77677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77677) · [LMX adapter: audio.lm2:52852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52852)

  Source: [miniaudio.h:11254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11254) · [LMX adapter: audio.lm2:52852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52852)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27356147bc1c28a8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L54315)

  Will be renamed to ma_sound_config_init() in version 0.12.

  **Call shape [`ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L54315):**

  ```lm2
  audio\miniaudio\ma_sound_config_init_2(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:77682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77682) · [LMX adapter: audio.lm2:54308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54308)

  Source: [miniaudio.h:11255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11255) · [LMX adapter: audio.lm2:54308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54308) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:54308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54308)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d8ad374bdbc6dd2c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L53477)

  **Call shape [`ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L53477):**

  ```lm2
  audio\miniaudio\ma_sound_get_current_fade_volume(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79553) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11468) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9603216883749edd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46643)

  **Call shape [`ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46643):**

  ```lm2
  audio\miniaudio\ma_sound_get_cursor_in_pcm_frames(input_pSound input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:79770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79770) · [LMX adapter: audio.lm2:46635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46635)

  Source: [miniaudio.h:11484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11484) · [LMX adapter: audio.lm2:46635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46635) · [miniaudio.h:79770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79770) · [LMX adapter: audio.lm2:46635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46635)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d3cda8ec02e04e1d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L46584)

  **Call shape [`ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L46584):**

  ```lm2
  audio\miniaudio\ma_sound_get_cursor_in_seconds(input_pSound input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:79806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79806) · [LMX adapter: audio.lm2:46576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46576)

  Source: [miniaudio.h:11486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11486) · [LMX adapter: audio.lm2:46576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46576) · [miniaudio.h:79806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79806) · [LMX adapter: audio.lm2:46576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46576)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a3a08918239b3530).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46630)

  **Call shape [`ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46630):**

  ```lm2
  audio\miniaudio\ma_sound_get_data_format(input_pSound input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Implementation in header:** [miniaudio.h:79737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79737) · [LMX adapter: audio.lm2:46615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46615)

  Source: [miniaudio.h:11483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11483) · [LMX adapter: audio.lm2:46615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46615) · [miniaudio.h:79737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79737) · [LMX adapter: audio.lm2:46615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46615)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b950c1b9502a97e6).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L53665)

  **Call shape [`ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L53665):**

  ```lm2
  audio\miniaudio\ma_sound_get_data_source(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79011) · [LMX adapter: audio.lm2:53659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53659)

  Source: [miniaudio.h:11415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11415) · [LMX adapter: audio.lm2:53659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53659) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53659)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bede18787314ecd6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L53675)

  **Call shape [`ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L53675):**

  ```lm2
  audio\miniaudio\ma_sound_get_engine(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79002) · [LMX adapter: audio.lm2:53669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53669)

  Source: [miniaudio.h:11414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11414) · [LMX adapter: audio.lm2:53669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53669) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53669)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9a5448b26d38139).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46655)

  **Call shape [`ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46655):**

  ```lm2
  audio\miniaudio\ma_sound_get_length_in_pcm_frames(input_pSound input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:79792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79792) · [LMX adapter: audio.lm2:46647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46647)

  Source: [miniaudio.h:11485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11485) · [LMX adapter: audio.lm2:46647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46647) · [miniaudio.h:79792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79792) · [LMX adapter: audio.lm2:46647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46647)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b370bd14a8db03d1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L46596)

  **Call shape [`ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L46596):**

  ```lm2
  audio\miniaudio\ma_sound_get_length_in_seconds(input_pSound input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:79832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79832) · [LMX adapter: audio.lm2:46588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46588)

  Source: [miniaudio.h:11487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11487) · [LMX adapter: audio.lm2:46588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46588) · [miniaudio.h:79832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79832) · [LMX adapter: audio.lm2:46588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46588)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_96dc4109f9300c06).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53495)

  **Call shape [`ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53495):**

  ```lm2
  audio\miniaudio\ma_sound_get_max_distance(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79429) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11457) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_456d49ed3abff35e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53501)

  **Call shape [`ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53501):**

  ```lm2
  audio\miniaudio\ma_sound_get_max_gain(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79393) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11453) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_756abb593e3f25c8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53507)

  **Call shape [`ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53507):**

  ```lm2
  audio\miniaudio\ma_sound_get_min_distance(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79411) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11455) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c138b8f7098e6218).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53513)

  **Call shape [`ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53513):**

  ```lm2
  audio\miniaudio\ma_sound_get_min_gain(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79375) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11451) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7fe942a0b2582d40).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L53525)

  **Call shape [`ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L53525):**

  ```lm2
  audio\miniaudio\ma_sound_get_pitch(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79177) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11431) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27c7bf0c4f54eb2a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53531)

  **Call shape [`ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53531):**

  ```lm2
  audio\miniaudio\ma_sound_get_rolloff(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79357) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11449) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b1cf762573a2e1d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L53621)

  **Call shape [`ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L53621):**

  ```lm2
  audio\miniaudio\ma_sound_get_time_in_milliseconds(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79646) · [LMX adapter: audio.lm2:53615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53615)

  Source: [miniaudio.h:11477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11477) · [LMX adapter: audio.lm2:53615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53615) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53615)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b09e06f5e3b80bd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L53627)

  **Call shape [`ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L53627):**

  ```lm2
  audio\miniaudio\ma_sound_get_time_in_pcm_frames(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79637) · [LMX adapter: audio.lm2:53615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53615)

  Source: [miniaudio.h:11476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11476) · [LMX adapter: audio.lm2:53615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53615) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53615)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3eac4258168e7594).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L53537)

  **Call shape [`ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L53537):**

  ```lm2
  audio\miniaudio\ma_sound_get_volume(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79115) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  Source: [miniaudio.h:11425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11425) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d39c728eeb41f885).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52867)

  Deprecated. Will be removed in version 0.12. Use ma_sound_config_2() instead.

  **Call shape [`ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52867):**

  ```lm2
  audio\miniaudio\ma_sound_group_config_init()
  ```

  **Implementation in header:** [miniaudio.h:77704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77704) · [LMX adapter: audio.lm2:52861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52861)

  Source: [miniaudio.h:11292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11292) · [LMX adapter: audio.lm2:52861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52861)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6ad968473b50712b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L54326)

  Will be renamed to ma_sound_config_init() in version 0.12.

  **Call shape [`ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L54326):**

  ```lm2
  audio\miniaudio\ma_sound_group_config_init_2(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:77709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77709) · [LMX adapter: audio.lm2:54319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54319)

  Source: [miniaudio.h:11293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11293) · [LMX adapter: audio.lm2:54319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54319) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:54319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54319)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0cfce4c1e172eb5d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L54909)

  **Call shape [`ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L54909):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_current_fade_volume(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80133) · [LMX adapter: audio.lm2:54903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54903)

  Source: [miniaudio.h:11538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11538) · [LMX adapter: audio.lm2:54903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54903) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:54903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54903)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5fd19045e0bab794).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L53850)

  **Call shape [`ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L53850):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_engine(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79908) · [LMX adapter: audio.lm2:53844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53844)

  Source: [miniaudio.h:11493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11493) · [LMX adapter: audio.lm2:53844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53844) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53844)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f415854e1573d502).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53698)

  **Call shape [`ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53698):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_max_distance(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80088) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11529) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7a6e7bbea421627d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53704)

  **Call shape [`ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53704):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_max_gain(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80068) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11525) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_48e234147e6db4ea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53710)

  **Call shape [`ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53710):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_min_distance(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80078) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11527) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8991834af02584d2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53716)

  **Call shape [`ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53716):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_min_gain(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80058) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11523) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_22efb08efe10d3f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L53728)

  **Call shape [`ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L53728):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pitch(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79958) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11503) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_75420a6b7e81de2a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53734)

  **Call shape [`ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53734):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_rolloff(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80048) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11521) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_26923efae70e5a02).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L53812)

  **Call shape [`ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L53812):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_time_in_pcm_frames(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80163) · [LMX adapter: audio.lm2:53806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53806)

  Source: [miniaudio.h:11544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11544) · [LMX adapter: audio.lm2:53806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53806) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53806)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_61b2edb0ba9685a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L53740)

  **Call shape [`ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L53740):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_volume(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79928) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  Source: [miniaudio.h:11497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11497) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53680)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2eaafffbcd0dc9d7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L48328)

  **Call shape [`ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L48328):**

  ```lm2
  audio\miniaudio\ma_sound_group_init(input_pEngine input_flags input_pParentGroup input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79864) · [LMX adapter: audio.lm2:48314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48314)

  Source: [miniaudio.h:11490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11490) · [LMX adapter: audio.lm2:48314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48314) · [miniaudio.h:79864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79864) · [LMX adapter: audio.lm2:48314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48314)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_31b83c969e9c468e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L48423)

  **Call shape [`ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L48423):**

  ```lm2
  audio\miniaudio\ma_sound_group_init_ex(input_pEngine input_pConfig input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79872) · [LMX adapter: audio.lm2:48411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48411)

  Source: [miniaudio.h:11491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11491) · [LMX adapter: audio.lm2:48411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48411) · [miniaudio.h:79872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79872) · [LMX adapter: audio.lm2:48411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48411)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_acbaa9fd3cdfd7ab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L53760)

  **Call shape [`ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L53760):**

  ```lm2
  audio\miniaudio\ma_sound_group_is_playing(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80158) · [LMX adapter: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53754)

  Source: [miniaudio.h:11543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11543) · [LMX adapter: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53754) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53754)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c2c17f5fe84245a6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51611)

  **Call shape [`ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51611):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_fade_in_milliseconds(input_pGroup input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:80128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80128) · [LMX adapter: audio.lm2:51600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51600)

  Source: [miniaudio.h:11537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11537) · [LMX adapter: audio.lm2:51600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51600) · [miniaudio.h:80128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80128) · [LMX adapter: audio.lm2:51600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51600)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_467cd7212e5f2640).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51596)

  **Call shape [`ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51596):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_fade_in_pcm_frames(input_pGroup input_volumeBeg input_volumeEnd input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:80123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80123) · [LMX adapter: audio.lm2:51585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51585)

  Source: [miniaudio.h:11536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11536) · [LMX adapter: audio.lm2:51585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51585) · [miniaudio.h:80123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80123) · [LMX adapter: audio.lm2:51585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51585)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e529268f00a172dc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51457)

  **Call shape [`ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51457):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_max_distance(input_pGroup input_maxDistance)
  ```

  **Implementation in header:** [miniaudio.h:80083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80083) · [LMX adapter: audio.lm2:51450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51450)

  Source: [miniaudio.h:11528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11528) · [LMX adapter: audio.lm2:51450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51450) · [miniaudio.h:80083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80083) · [LMX adapter: audio.lm2:51450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51450)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a7d6558954b12616).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51468)

  **Call shape [`ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51468):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_max_gain(input_pGroup input_maxGain)
  ```

  **Implementation in header:** [miniaudio.h:80063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80063) · [LMX adapter: audio.lm2:51461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51461)

  Source: [miniaudio.h:11524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11524) · [LMX adapter: audio.lm2:51461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51461) · [miniaudio.h:80063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80063) · [LMX adapter: audio.lm2:51461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51461)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5333d5ce962acfe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51479)

  **Call shape [`ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51479):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_min_distance(input_pGroup input_minDistance)
  ```

  **Implementation in header:** [miniaudio.h:80073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80073) · [LMX adapter: audio.lm2:51472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51472)

  Source: [miniaudio.h:11526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11526) · [LMX adapter: audio.lm2:51472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51472) · [miniaudio.h:80073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80073) · [LMX adapter: audio.lm2:51472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51472)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d424b97ca721bebb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51490)

  **Call shape [`ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51490):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_min_gain(input_pGroup input_minGain)
  ```

  **Implementation in header:** [miniaudio.h:80053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80053) · [LMX adapter: audio.lm2:51483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51483)

  Source: [miniaudio.h:11522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11522) · [LMX adapter: audio.lm2:51483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51483) · [miniaudio.h:80053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80053) · [LMX adapter: audio.lm2:51483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51483)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2467fef6928b680d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L51512)

  **Call shape [`ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L51512):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pitch(input_pGroup input_pitch)
  ```

  **Implementation in header:** [miniaudio.h:79953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79953) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505)

  Source: [miniaudio.h:11502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11502) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_57b79e06fdabc2b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51523)

  **Call shape [`ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51523):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_rolloff(input_pGroup input_rolloff)
  ```

  **Implementation in header:** [miniaudio.h:80043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80043) · [LMX adapter: audio.lm2:51516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51516)

  Source: [miniaudio.h:11520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11520) · [LMX adapter: audio.lm2:51516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51516) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51516)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2b4c80dad36d9b2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51705)

  **Call shape [`ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51705):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_start_time_in_milliseconds(input_pGroup input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:80143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80143) · [LMX adapter: audio.lm2:51697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51697)

  Source: [miniaudio.h:11540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11540) · [LMX adapter: audio.lm2:51697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51697) · [miniaudio.h:80143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80143) · [LMX adapter: audio.lm2:51697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51697)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f54e1287e1bbcee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51685)

  **Call shape [`ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51685):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_start_time_in_pcm_frames(input_pGroup input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:80138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80138) · [LMX adapter: audio.lm2:51677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51677)

  Source: [miniaudio.h:11539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11539) · [LMX adapter: audio.lm2:51677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51677) · [miniaudio.h:80138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80138) · [LMX adapter: audio.lm2:51677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51677)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_13bb3a4ff81c16e9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51713)

  **Call shape [`ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51713):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_stop_time_in_milliseconds(input_pGroup input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:80153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80153) · [LMX adapter: audio.lm2:51697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51697)

  Source: [miniaudio.h:11542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11542) · [LMX adapter: audio.lm2:51697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51697) · [miniaudio.h:80153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80153) · [LMX adapter: audio.lm2:51697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51697)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3577a9e659da4cd9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51693)

  **Call shape [`ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51693):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_stop_time_in_pcm_frames(input_pGroup input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:80148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80148) · [LMX adapter: audio.lm2:51677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51677)

  Source: [miniaudio.h:11541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11541) · [LMX adapter: audio.lm2:51677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51677) · [miniaudio.h:80148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80148) · [LMX adapter: audio.lm2:51677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51677)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d2528ee5beacae8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L51535)

  **Call shape [`ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L51535):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_volume(input_pGroup input_volume)
  ```

  **Implementation in header:** [miniaudio.h:79923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79923) · [LMX adapter: audio.lm2:51527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51527)

  Source: [miniaudio.h:11496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11496) · [LMX adapter: audio.lm2:51527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51527) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51527)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1e8fb5b7ec9730ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L54919)

  **Call shape [`ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L54919):**

  ```lm2
  audio\miniaudio\ma_sound_group_start(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79913) · [LMX adapter: audio.lm2:54913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54913)

  Source: [miniaudio.h:11494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11494) · [LMX adapter: audio.lm2:54913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54913) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:54913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54913)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_00730a1e4e9b3c35).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L54925)

  **Call shape [`ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L54925):**

  ```lm2
  audio\miniaudio\ma_sound_group_stop(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79918) · [LMX adapter: audio.lm2:54913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54913)

  Source: [miniaudio.h:11495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11495) · [LMX adapter: audio.lm2:54913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54913) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:54913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54913)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_235e13a2ef6f3645).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54934)

  **Call shape [`ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54934):**

  ```lm2
  audio\miniaudio\ma_sound_group_uninit(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79903) · [LMX adapter: audio.lm2:54929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54929)

  Source: [miniaudio.h:11492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11492) · [LMX adapter: audio.lm2:54929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54929) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:54929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54929)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0c98b2e8aaf1cbe5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L48447)

  **Call shape [`ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L48447):**

  ```lm2
  audio\miniaudio\ma_sound_init_copy(input_pEngine input_pExistingSound input_flags input_pGroup input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78875) · [LMX adapter: audio.lm2:48428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48428)

  Source: [miniaudio.h:11409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11409) · [LMX adapter: audio.lm2:48428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48428) · [miniaudio.h:78875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78875) · [LMX adapter: audio.lm2:48428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48428)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_17a1a7fd6a23dd4a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L48406)

  **Call shape [`ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L48406):**

  ```lm2
  audio\miniaudio\ma_sound_init_ex(input_pEngine input_pConfig input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78940) · [LMX adapter: audio.lm2:48393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48393)

  Source: [miniaudio.h:11412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11412) · [LMX adapter: audio.lm2:48393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48393) · [miniaudio.h:11252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11252) · [LMX adapter: audio.lm2:48393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48393)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_340f7a27a97bef21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L48470)

  **Call shape [`ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L48470):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_data_source(input_pEngine input_pDataSource input_flags input_pGroup input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78931) · [LMX adapter: audio.lm2:48452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48452)

  Source: [miniaudio.h:11411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11411) · [LMX adapter: audio.lm2:48452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48452) · [miniaudio.h:78931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78931) · [LMX adapter: audio.lm2:48452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48452)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7d2383271bdc8ed7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L48133)

  **Call shape [`ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L48133):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_file(input_pEngine input_pFilePath input_flags input_pGroup input_pDoneFence input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78841) · [LMX adapter: audio.lm2:48114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48114)

  Source: [miniaudio.h:11407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11407) · [LMX adapter: audio.lm2:48114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48114) · [miniaudio.h:78841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78841) · [LMX adapter: audio.lm2:48114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48114)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_785d81b08ec3d4c5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L48192)

  **Call shape [`ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L48192):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_file_w(input_pEngine input_pFilePath input_flags input_pGroup input_pDoneFence input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78858) · [LMX adapter: audio.lm2:48173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48173)

  Source: [miniaudio.h:11408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11408) · [LMX adapter: audio.lm2:48173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48173) · [miniaudio.h:78858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78858) · [LMX adapter: audio.lm2:48173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48173)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0b344a99e0437abd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53563)

  **Call shape [`ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53563):**

  ```lm2
  audio\miniaudio\ma_sound_is_looping(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79671) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  Source: [miniaudio.h:11479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11479) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_857aaee5766ba158).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L53569)

  **Call shape [`ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L53569):**

  ```lm2
  audio\miniaudio\ma_sound_is_playing(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79628) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  Source: [miniaudio.h:11475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11475) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53551)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5c9347aadb5e9552).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L54873)

  **Call shape [`ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L54873):**

  ```lm2
  audio\miniaudio\ma_sound_reset_fade(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79095) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  Source: [miniaudio.h:11422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11422) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e111abe8111bd111).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L54879)

  **Call shape [`ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L54879):**

  ```lm2
  audio\miniaudio\ma_sound_reset_start_time(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79085) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  Source: [miniaudio.h:11420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11420) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_60a34d31841f2100).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L54885)

  **Call shape [`ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L54885):**

  ```lm2
  audio\miniaudio\ma_sound_reset_stop_time(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79090) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  Source: [miniaudio.h:11421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11421) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a977a74d05601254).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L54892)

  Resets fades and scheduled stop time. Does not seek back to the start.

  **Call shape [`ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L54892):**

  ```lm2
  audio\miniaudio\ma_sound_reset_stop_time_and_fade(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79100) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  Source: [miniaudio.h:11423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11423) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b302df93784bc851).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L51877)

  Just a wrapper around ma_data_source_seek_to_pcm_frame().

  **Call shape [`ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L51877):**

  ```lm2
  audio\miniaudio\ma_sound_seek_to_pcm_frame(input_pSound input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:79699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79699) · [LMX adapter: audio.lm2:51868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51868)

  Source: [miniaudio.h:11481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11481) · [LMX adapter: audio.lm2:51868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51868) · [miniaudio.h:79699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79699) · [LMX adapter: audio.lm2:51868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51868)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9e2a890a97553c29).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L51300)

  Abstraction to ma_sound_seek_to_pcm_frame()

  **Call shape [`ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L51300):**

  ```lm2
  audio\miniaudio\ma_sound_seek_to_second(input_pSound input_seekPointInSeconds)
  ```

  **Implementation in header:** [miniaudio.h:79716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79716) · [LMX adapter: audio.lm2:51291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51291)

  Source: [miniaudio.h:11482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11482) · [LMX adapter: audio.lm2:51291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51291) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a719eec9b433701).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L51788)

  **Call shape [`ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L51788):**

  ```lm2
  audio\miniaudio\ma_sound_set_end_callback(input_pSound input_callback input_pUserData)
  ```

  **Implementation in header:** [miniaudio.h:79846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79846) · [LMX adapter: audio.lm2:51778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51778)

  Source: [miniaudio.h:11488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11488) · [LMX adapter: audio.lm2:51778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51778) · [miniaudio.h:79846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79846) · [LMX adapter: audio.lm2:51778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51778)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c92edd50a9f6b98c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51388)

  **Call shape [`ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51388):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_in_milliseconds(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79514) · [LMX adapter: audio.lm2:51377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51377)

  Source: [miniaudio.h:11465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11465) · [LMX adapter: audio.lm2:51377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51377) · [miniaudio.h:79514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79514) · [LMX adapter: audio.lm2:51377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51377)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5e427b21b354ff8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51373)

  **Call shape [`ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51373):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_in_pcm_frames(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79505) · [LMX adapter: audio.lm2:51362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51362)

  Source: [miniaudio.h:11464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11464) · [LMX adapter: audio.lm2:51362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51362) · [miniaudio.h:79505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79505) · [LMX adapter: audio.lm2:51362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51362)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b2c8fd1d3c466c69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51423)

  **Call shape [`ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51423):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_start_in_milliseconds(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79540) · [LMX adapter: audio.lm2:51410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51410)

  Source: [miniaudio.h:11467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11467) · [LMX adapter: audio.lm2:51410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51410) · [miniaudio.h:79540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79540) · [LMX adapter: audio.lm2:51410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51410)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b1f5cd3c0da002b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51406)

  **Call shape [`ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51406):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_start_in_pcm_frames(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInFrames input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79523) · [LMX adapter: audio.lm2:51393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51393)

  Source: [miniaudio.h:11466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11466) · [LMX adapter: audio.lm2:51393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51393) · [miniaudio.h:79523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79523) · [LMX adapter: audio.lm2:51393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51393)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e143d072d8cef7d4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L51748)

  **Call shape [`ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L51748):**

  ```lm2
  audio\miniaudio\ma_sound_set_looping(input_pSound input_isLooping)
  ```

  **Implementation in header:** [miniaudio.h:79656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79656) · [LMX adapter: audio.lm2:51741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51741)

  Source: [miniaudio.h:11478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11478) · [LMX adapter: audio.lm2:51741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51741) · [miniaudio.h:79656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79656) · [LMX adapter: audio.lm2:51741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51741)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3db215562ed33b30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51221)

  **Call shape [`ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51221):**

  ```lm2
  audio\miniaudio\ma_sound_set_max_distance(input_pSound input_maxDistance)
  ```

  **Implementation in header:** [miniaudio.h:79420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79420) · [LMX adapter: audio.lm2:51214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51214)

  Source: [miniaudio.h:11456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11456) · [LMX adapter: audio.lm2:51214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51214) · [miniaudio.h:79420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79420) · [LMX adapter: audio.lm2:51214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51214)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb24583df8506cdd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51232)

  **Call shape [`ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51232):**

  ```lm2
  audio\miniaudio\ma_sound_set_max_gain(input_pSound input_maxGain)
  ```

  **Implementation in header:** [miniaudio.h:79384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79384) · [LMX adapter: audio.lm2:51225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51225)

  Source: [miniaudio.h:11452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11452) · [LMX adapter: audio.lm2:51225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51225) · [miniaudio.h:79384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79384) · [LMX adapter: audio.lm2:51225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51225)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d3e8ec4762a0968).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51243)

  **Call shape [`ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51243):**

  ```lm2
  audio\miniaudio\ma_sound_set_min_distance(input_pSound input_minDistance)
  ```

  **Implementation in header:** [miniaudio.h:79402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79402) · [LMX adapter: audio.lm2:51236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51236)

  Source: [miniaudio.h:11454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11454) · [LMX adapter: audio.lm2:51236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51236) · [miniaudio.h:79402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79402) · [LMX adapter: audio.lm2:51236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51236)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7ef6d6020cdf2c68).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51254)

  **Call shape [`ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51254):**

  ```lm2
  audio\miniaudio\ma_sound_set_min_gain(input_pSound input_minGain)
  ```

  **Implementation in header:** [miniaudio.h:79366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79366) · [LMX adapter: audio.lm2:51247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51247)

  Source: [miniaudio.h:11450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11450) · [LMX adapter: audio.lm2:51247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51247) · [miniaudio.h:79366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79366) · [LMX adapter: audio.lm2:51247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51247)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a99e860ff2cec42c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L51276)

  **Call shape [`ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L51276):**

  ```lm2
  audio\miniaudio\ma_sound_set_pitch(input_pSound input_pitch)
  ```

  **Implementation in header:** [miniaudio.h:79164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79164) · [LMX adapter: audio.lm2:51269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51269)

  Source: [miniaudio.h:11430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11430) · [LMX adapter: audio.lm2:51269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51269) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51269)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_643f3520eb4d397b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51287)

  **Call shape [`ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51287):**

  ```lm2
  audio\miniaudio\ma_sound_set_rolloff(input_pSound input_rolloff)
  ```

  **Implementation in header:** [miniaudio.h:79348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79348) · [LMX adapter: audio.lm2:51280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51280)

  Source: [miniaudio.h:11448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11448) · [LMX adapter: audio.lm2:51280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51280) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51280)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a2754d3601a1a6c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51833)

  **Call shape [`ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51833):**

  ```lm2
  audio\miniaudio\ma_sound_set_start_time_in_milliseconds(input_pSound input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79571) · [LMX adapter: audio.lm2:51825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51825)

  Source: [miniaudio.h:11470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11470) · [LMX adapter: audio.lm2:51825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51825) · [miniaudio.h:79571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79571) · [LMX adapter: audio.lm2:51825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51825)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_56c67843b41b78e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51813)

  **Call shape [`ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51813):**

  ```lm2
  audio\miniaudio\ma_sound_set_start_time_in_pcm_frames(input_pSound input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79562) · [LMX adapter: audio.lm2:51805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51805)

  Source: [miniaudio.h:11469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11469) · [LMX adapter: audio.lm2:51805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51805) · [miniaudio.h:79562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79562) · [LMX adapter: audio.lm2:51805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51805)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1951485dca614afd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51841)

  **Call shape [`ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51841):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_in_milliseconds(input_pSound input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79589) · [LMX adapter: audio.lm2:51825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51825)

  Source: [miniaudio.h:11472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11472) · [LMX adapter: audio.lm2:51825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51825) · [miniaudio.h:79589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79589) · [LMX adapter: audio.lm2:51825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51825)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f22318cf42184032).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51821)

  **Call shape [`ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51821):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_in_pcm_frames(input_pSound input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79580) · [LMX adapter: audio.lm2:51805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51805)

  Source: [miniaudio.h:11471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11471) · [LMX adapter: audio.lm2:51805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51805) · [miniaudio.h:79580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79580) · [LMX adapter: audio.lm2:51805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51805)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_de63e0e4c01caa91).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51904)

  **Call shape [`ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51904):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_with_fade_in_milliseconds(input_pSound input_stopAbsoluteGlobalTimeInMilliseconds input_fadeLengthInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79615) · [LMX adapter: audio.lm2:51895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51895)

  Source: [miniaudio.h:11474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11474) · [LMX adapter: audio.lm2:51895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51895) · [miniaudio.h:79615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79615) · [LMX adapter: audio.lm2:51895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51895)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ef54d6e36c41c5bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51891)

  **Call shape [`ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51891):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_with_fade_in_pcm_frames(input_pSound input_stopAbsoluteGlobalTimeInFrames input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79598) · [LMX adapter: audio.lm2:51882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51882)

  Source: [miniaudio.h:11473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11473) · [LMX adapter: audio.lm2:51882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51882) · [miniaudio.h:79598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79598) · [LMX adapter: audio.lm2:51882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51882)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cc57a9d281f978d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L51312)

  **Call shape [`ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L51312):**

  ```lm2
  audio\miniaudio\ma_sound_set_volume(input_pSound input_volume)
  ```

  **Implementation in header:** [miniaudio.h:79106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79106) · [LMX adapter: audio.lm2:51304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51304)

  Source: [miniaudio.h:11424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11424) · [LMX adapter: audio.lm2:51304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51304) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51304)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_773fad982a54748a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L54858)

  **Call shape [`ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L54858):**

  ```lm2
  audio\miniaudio\ma_sound_start(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79020) · [LMX adapter: audio.lm2:54852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54852)

  Source: [miniaudio.h:11416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11416) · [LMX adapter: audio.lm2:54852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54852) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:54852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54852)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_597e0e7cb7da1597).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L54864)

  **Call shape [`ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L54864):**

  ```lm2
  audio\miniaudio\ma_sound_stop(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79048) · [LMX adapter: audio.lm2:54852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54852)

  Source: [miniaudio.h:11417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11417) · [LMX adapter: audio.lm2:54852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54852) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:54852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54852)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c5759ee2ec2aba64).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51855)

  Will overwrite any scheduled stop and fade. If you want to restart the sound, first reset it with `ma_sound_reset_stop_time_and_fade()`. There are plans to make this less awkward in the future.

  **Call shape [`ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L51855):**

  ```lm2
  audio\miniaudio\ma_sound_stop_with_fade_in_milliseconds(input_pSound input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79072) · [LMX adapter: audio.lm2:51845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51845)

  Source: [miniaudio.h:11419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11419) · [LMX adapter: audio.lm2:51845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51845) · [miniaudio.h:79072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79072) · [LMX adapter: audio.lm2:51845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51845)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_937c0d6f4d967263).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51864)

  Will overwrite any scheduled stop and fade. If you want to restart the sound, first reset it with `ma_sound_reset_stop_time_and_fade()`. There are plans to make this less awkward in the future.

  **Call shape [`ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51864):**

  ```lm2
  audio\miniaudio\ma_sound_stop_with_fade_in_pcm_frames(input_pSound input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79060) · [LMX adapter: audio.lm2:51845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51845)

  Source: [miniaudio.h:11418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11418) · [LMX adapter: audio.lm2:51845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51845) · [miniaudio.h:79060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79060) · [LMX adapter: audio.lm2:51845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51845)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcf49de8ace13dd3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54898)

  **Call shape [`ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54898):**

  ```lm2
  audio\miniaudio\ma_sound_uninit(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78973) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  Source: [miniaudio.h:11413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11413) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:54868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54868)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dffa10a37ea003ce).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="example-capi_148441c4effa8003"></a>
### LMX example · `cs_get_channel_count`

Inspect a loaded audio source before choosing a processing path.

```lm2
MonoSource:
    const: @audio\cute_sound\cs_audio_source_t: recording
    return: int
    run:
        int: channels := audio\cute_sound\cs_get_channel_count(recording)
        return: channels = 1
```

A mono recording reports one channel. The method identifies sources suitable for single-channel processing.

[`cs_get_channel_count`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_148441c4effa8003) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2#L67)

**Practical examples**

- [Load a WAV source without an audio device](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#scenario-more_systems_cute_sound_wav)
