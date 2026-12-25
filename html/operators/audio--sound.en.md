# Playback and sound control

Playback and sound control — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A sound object connects a source to playback. After loading, set volume, looping and position, start playback and update settings while it plays. Fades and scheduled starts use engine time or PCM frames according to the interface.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L883) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio.cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L1305)

  **Call shape [`cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L1305):**

  ```lm2
  audio.cute_sound\cs_get_channel_count(input_audio)
  ```

  **Implementation in header:** [cute_sound.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1748) · [LMX adapter: audio.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1299)

  Source: [cute_sound.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-272) · [LMX adapter: audio.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1299)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_148441c4effa8003).

  <a id="reading-method-capi_148441c4effa8003"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_get_context_ptr`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a8e5ffa270ef66d6)

  Sometimes useful for dynamic library shenanigans.

  **Call form `cs_get_context_ptr`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1506) · [LMX description: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72)

  Source: [cute_sound.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-215) · [LMX description: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72) · [cute_sound.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-218) · [LMX description: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a8e5ffa270ef66d6).

  <a id="reading-method-capi_a8e5ffa270ef66d6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_get_global_context`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_47bce27fc57079dd)

  **Call form `cs_get_global_context`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2418) · [LMX description: bundles_extra_cute_sound.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-73)

  Source: [cute_sound.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-344) · [LMX description: bundles_extra_cute_sound.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_47bce27fc57079dd).

  <a id="reading-method-capi_47bce27fc57079dd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_get_global_user_allocator_context`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b2c2a06f20113d85)

  **Call form `cs_get_global_user_allocator_context`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2428) · [LMX description: bundles_extra_cute_sound.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-74)

  Source: [cute_sound.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-347) · [LMX description: bundles_extra_cute_sound.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b2c2a06f20113d85).

  <a id="reading-method-capi_b2c2a06f20113d85"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L1311)

  **Call shape [`cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L1311):**

  ```lm2
  audio.cute_sound\cs_get_sample_count(input_audio)
  ```

  **Implementation in header:** [cute_sound.h:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1743) · [LMX adapter: audio.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1299)

  Source: [cute_sound.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-271) · [LMX adapter: audio.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1299)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_ea9c8edf52ca843e).

  <a id="reading-method-capi_ea9c8edf52ca843e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L1317)

  **Call shape [`cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L1317):**

  ```lm2
  audio.cute_sound\cs_get_sample_rate(input_audio)
  ```

  **Implementation in header:** [cute_sound.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1738) · [LMX adapter: audio.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1299)

  Source: [cute_sound.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-270) · [LMX adapter: audio.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1299)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_702e3d9a649549bb).

  <a id="reading-method-capi_702e3d9a649549bb"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1217)

  **Call shape [`cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1217):**

  ```lm2
  audio.cute_sound\cs_music_crossfade(input_audio input_cross_fade_time)
  ```

  **Implementation in header:** [cute_sound.h:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2170) · [LMX adapter: audio.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1210)

  Source: [cute_sound.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-285) · [LMX adapter: audio.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1210)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3d2529c4d22f8de7).

  <a id="reading-method-capi_3d2529c4d22f8de7"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_get_time`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_e48951ff974beadc)

  **Call form `cs_music_get_time`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2241) · [LMX description: bundles_extra_cute_sound.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-131)

  Source: [cute_sound.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-286) · [LMX description: bundles_extra_cute_sound.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-131)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_e48951ff974beadc).

  <a id="reading-method-capi_e48951ff974beadc"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_pause`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7dc688770ee49b7b)

  **Call form `cs_music_pause`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2075) · [LMX description: bundles_extra_cute_sound.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-132)

  Source: [cute_sound.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-279) · [LMX description: bundles_extra_cute_sound.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7dc688770ee49b7b).

  <a id="reading-method-capi_7dc688770ee49b7b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1227)

  **Call shape [`cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1227):**

  ```lm2
  audio.cute_sound\cs_music_play(input_audio input_fade_in_time)
  ```

  **Implementation in header:** [cute_sound.h:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1965) · [LMX adapter: audio.lm2:1221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1221)

  Source: [cute_sound.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-277) · [LMX adapter: audio.lm2:1221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1221)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_1cadecee0587ccb2).

  <a id="reading-method-capi_1cadecee0587ccb2"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_resume`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3ea1f11521777fe6)

  **Call form `cs_music_resume`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2085) · [LMX description: bundles_extra_cute_sound.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-134)

  Source: [cute_sound.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-280) · [LMX description: bundles_extra_cute_sound.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-134)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3ea1f11521777fe6).

  <a id="reading-method-capi_3ea1f11521777fe6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L1269)

  **Call shape [`cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L1269):**

  ```lm2
  audio.cute_sound\cs_music_set_loop(input_true_to_loop)
  ```

  **Implementation in header:** [cute_sound.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2068) · [LMX adapter: audio.lm2:1265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1265)

  Source: [cute_sound.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-283) · [LMX adapter: audio.lm2:1265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1265)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_89962fa106e38188).

  <a id="reading-method-capi_89962fa106e38188"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1010)

  **Call shape [`cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1010):**

  ```lm2
  audio.cute_sound\cs_music_set_pitch(input_pitch)
  ```

  **Implementation in header:** [cute_sound.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2061) · [LMX adapter: audio.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1006)

  Source: [cute_sound.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-282) · [LMX adapter: audio.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1006)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a56a5c3298250b45).

  <a id="reading-method-capi_a56a5c3298250b45"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L976)

  **Call shape [`cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L976):**

  ```lm2
  audio.cute_sound\cs_music_set_time(input_time_in_seconds)
  ```

  **Implementation in header:** [cute_sound.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2247) · [LMX adapter: audio.lm2:971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-971)

  Source: [cute_sound.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-287) · [LMX adapter: audio.lm2:971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-971)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_eedff240b515718a).

  <a id="reading-method-capi_eedff240b515718a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1018)

  **Call shape [`cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1018):**

  ```lm2
  audio.cute_sound\cs_music_set_volume(input_volume_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2053) · [LMX adapter: audio.lm2:1014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1014)

  Source: [cute_sound.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-281) · [LMX adapter: audio.lm2:1014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1014)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_503d3bc3f195349f).

  <a id="reading-method-capi_503d3bc3f195349f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L994)

  **Call shape [`cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L994):**

  ```lm2
  audio.cute_sound\cs_music_stop(input_fade_out_time)
  ```

  **Implementation in header:** [cute_sound.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1985) · [LMX adapter: audio.lm2:990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-990)

  Source: [cute_sound.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-278) · [LMX adapter: audio.lm2:990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-990)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7c97e9ac89f1961f).

  <a id="reading-method-capi_7c97e9ac89f1961f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1239)

  **Call shape [`cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1239):**

  ```lm2
  audio.cute_sound\cs_music_switch_to(input_audio input_fade_out_time input_fade_in_time)
  ```

  **Implementation in header:** [cute_sound.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2093) · [LMX adapter: audio.lm2:1232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1232)

  Source: [cute_sound.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-284) · [LMX adapter: audio.lm2:1232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1232)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_33b3852c63e40e93).

  <a id="reading-method-capi_33b3852c63e40e93"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1205)

  **Call shape [`cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1205):**

  ```lm2
  audio.cute_sound\cs_play_sound(input_audio input_params)
  ```

  **Implementation in header:** [cute_sound.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2276) · [LMX adapter: audio.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1197)

  Source: [cute_sound.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-307) · [LMX adapter: audio.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1197)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_08bac8d509749d6c).

  <a id="reading-method-capi_08bac8d509749d6c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1286)

  **Call shape [`cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1286):**

  ```lm2
  audio.cute_sound\cs_set_context_ptr(input_ctx)
  ```

  **Implementation in header:** [cute_sound.h:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1511) · [LMX adapter: audio.lm2:1282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1282)

  Source: [cute_sound.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-219) · [LMX adapter: audio.lm2:1282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1282)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a6eb0537847c77f5).

  <a id="reading-method-capi_a6eb0537847c77f5"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1278)

  **Call shape [`cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1278):**

  ```lm2
  audio.cute_sound\cs_set_global_context(input_context)
  ```

  **Implementation in header:** [cute_sound.h:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2423) · [LMX adapter: audio.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1274)

  Source: [cute_sound.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-345) · [LMX adapter: audio.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1274)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_ffdbbd59267083d8).

  <a id="reading-method-capi_ffdbbd59267083d8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L1261)

  **Call shape [`cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L1261):**

  ```lm2
  audio.cute_sound\cs_set_global_pause(input_true_for_paused)
  ```

  **Implementation in header:** [cute_sound.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1167) · [LMX adapter: audio.lm2:1257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1257)

  Source: [cute_sound.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-213) · [LMX adapter: audio.lm2:1257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1257)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_0c9293dc712899c5).

  <a id="reading-method-capi_0c9293dc712899c5"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1294)

  **Call shape [`cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1294):**

  ```lm2
  audio.cute_sound\cs_set_global_user_allocator_context(input_user_allocator_context)
  ```

  **Implementation in header:** [cute_sound.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2433) · [LMX adapter: audio.lm2:1290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1290)

  Source: [cute_sound.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-348) · [LMX adapter: audio.lm2:1290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1290)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a412059b43d1819c).

  <a id="reading-method-capi_a412059b43d1819c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L1023)

  **Call shape [`cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L1023):**

  ```lm2
  audio.cute_sound\cs_set_global_volume(input_volume_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1154) · [LMX adapter: audio.lm2:1014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1014)

  Source: [cute_sound.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-211) · [LMX adapter: audio.lm2:1014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1014)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a85adf3c5a826d5f).

  <a id="reading-method-capi_a85adf3c5a826d5f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L1028)

  **Call shape [`cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L1028):**

  ```lm2
  audio.cute_sound\cs_set_playing_sounds_volume(input_volume_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2400) · [LMX adapter: audio.lm2:1014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1014)

  Source: [cute_sound.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-338) · [LMX adapter: audio.lm2:1014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1014)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_957767f60272f4ab).

  <a id="reading-method-capi_957767f60272f4ab"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L945)

  **Call shape [`cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L945):**

  ```lm2
  audio.cute_sound\cs_sound_get_is_looped(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2309) · [LMX adapter: audio.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-939)

  Source: [cute_sound.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-325) · [LMX adapter: audio.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-939)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_dd47d890ba72d688).

  <a id="reading-method-capi_dd47d890ba72d688"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L951)

  **Call shape [`cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L951):**

  ```lm2
  audio.cute_sound\cs_sound_get_is_paused(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2302) · [LMX adapter: audio.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-939)

  Source: [cute_sound.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-324) · [LMX adapter: audio.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-939)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7b5137610f41bcf7).

  <a id="reading-method-capi_7b5137610f41bcf7"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L929)

  **Call shape [`cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L929):**

  ```lm2
  audio.cute_sound\cs_sound_get_pitch(input_sound)
  ```

  <a id="worked-capi_36985fb4bc066506"></a>
  **LMX example · `cs_sound_get_pitch`**

  Measure how far the result of `cs_sound_get_pitch` lies from `reference`.

  ```lm2
  float:
      observed := audio.cute_sound\cs_sound_get_pitch(sound)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [cute_sound.h:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2323) · [LMX adapter: audio.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-917)

  Source: [cute_sound.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-327) · [LMX adapter: audio.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-917)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_36985fb4bc066506).

  <a id="reading-method-capi_36985fb4bc066506"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L913)

  **Call shape [`cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L913):**

  ```lm2
  audio.cute_sound\cs_sound_get_time(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2337) · [LMX adapter: audio.lm2:907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-907)

  Source: [cute_sound.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-329) · [LMX adapter: audio.lm2:907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-907)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_6ba9e60f3882ef6f).

  <a id="reading-method-capi_6ba9e60f3882ef6f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L935)

  **Call shape [`cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L935):**

  ```lm2
  audio.cute_sound\cs_sound_get_volume(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2316) · [LMX adapter: audio.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-917)

  Source: [cute_sound.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-326) · [LMX adapter: audio.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-917)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_243b8a34509b5493).

  <a id="reading-method-capi_243b8a34509b5493"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L957)

  **Call shape [`cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L957):**

  ```lm2
  audio.cute_sound\cs_sound_is_active(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2295) · [LMX adapter: audio.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-939)

  Source: [cute_sound.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-323) · [LMX adapter: audio.lm2:939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-939)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_767e52337702525b).

  <a id="reading-method-capi_767e52337702525b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_params_default`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_c6f877a128719520)

  **Call form `cs_sound_params_default`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2259) · [LMX description: bundles_extra_cute_sound.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-176)

  Source: [cute_sound.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-305) · [LMX description: bundles_extra_cute_sound.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-176)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_c6f877a128719520).

  <a id="reading-method-capi_c6f877a128719520"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1156)

  **Call shape [`cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1156):**

  ```lm2
  audio.cute_sound\cs_sound_set_is_looped(input_sound input_true_for_looped)
  ```

  **Implementation in header:** [cute_sound.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2351) · [LMX adapter: audio.lm2:1149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1149)

  Source: [cute_sound.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-331) · [LMX adapter: audio.lm2:1149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1149)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_114943e2bcdfc1df).

  <a id="reading-method-capi_114943e2bcdfc1df"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1167)

  **Call shape [`cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1167):**

  ```lm2
  audio.cute_sound\cs_sound_set_is_paused(input_sound input_true_for_paused)
  ```

  **Implementation in header:** [cute_sound.h:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2344) · [LMX adapter: audio.lm2:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1160)

  Source: [cute_sound.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-330) · [LMX adapter: audio.lm2:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1160)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4f684c4067c483db).

  <a id="reading-method-capi_4f684c4067c483db"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1133)

  **Call shape [`cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1133):**

  ```lm2
  audio.cute_sound\cs_sound_set_pitch(input_sound input_pitch)
  ```

  **Implementation in header:** [cute_sound.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2366) · [LMX adapter: audio.lm2:1126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1126)

  Source: [cute_sound.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-334) · [LMX adapter: audio.lm2:1126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1126)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4fb33356b7fd8cd7).

  <a id="reading-method-capi_4fb33356b7fd8cd7"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1110)

  **Call shape [`cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1110):**

  ```lm2
  audio.cute_sound\cs_sound_set_time(input_sound input_time_in_seconds)
  ```

  **Implementation in header:** [cute_sound.h:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2383) · [LMX adapter: audio.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1102)

  Source: [cute_sound.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-335) · [LMX adapter: audio.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1102)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_2fcbd5f51cd3a7be).

  <a id="reading-method-capi_2fcbd5f51cd3a7be"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1144)

  **Call shape [`cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1144):**

  ```lm2
  audio.cute_sound\cs_sound_set_volume(input_sound input_volume_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2358) · [LMX adapter: audio.lm2:1137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1137)

  Source: [cute_sound.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-332) · [LMX adapter: audio.lm2:1137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1137)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_073e430a0248fa8b).

  <a id="reading-method-capi_073e430a0248fa8b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L966)

  **Call shape [`cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L966):**

  ```lm2
  audio.cute_sound\cs_sound_stop(input_sound)
  ```

  **Implementation in header:** [cute_sound.h:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2393) · [LMX adapter: audio.lm2:961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-961)

  Source: [cute_sound.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-336) · [LMX adapter: audio.lm2:961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-961)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_327f4aca1e1e9295).

  <a id="reading-method-capi_327f4aca1e1e9295"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.cs_stop_all_playing_sounds`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_5a40d38de1f7933b)

  **Call form `cs_stop_all_playing_sounds`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sound.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2406) · [LMX description: bundles_extra_cute_sound.lmx:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-184)

  Source: [cute_sound.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-339) · [LMX description: bundles_extra_cute_sound.lmx:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_5a40d38de1f7933b).

  <a id="reading-method-capi_5a40d38de1f7933b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L50420)

  **Call shape [`ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L50420):**

  ```lm2
  audio.miniaudio\ma_sound_at_end(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79685) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414)

  Source: [miniaudio.h:11480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11480) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9aeacaf20ba9a221).

  <a id="reading-method-capi_9aeacaf20ba9a221"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49721)

  Deprecated. Will be removed in version 0.12. Use ma_sound_config_2() instead.

  **Call shape [`ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49721):**

  ```lm2
  audio.miniaudio\ma_sound_config_init()
  ```

  **Implementation in header:** [miniaudio.h:77677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77677) · [LMX adapter: audio.lm2:49715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49715)

  Source: [miniaudio.h:11254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11254) · [LMX adapter: audio.lm2:49715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49715)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27356147bc1c28a8).

  <a id="reading-method-capi_27356147bc1c28a8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L51178)

  Will be renamed to ma_sound_config_init() in version 0.12.

  **Call shape [`ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L51178):**

  ```lm2
  audio.miniaudio\ma_sound_config_init_2(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:77682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77682) · [LMX adapter: audio.lm2:51171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51171)

  Source: [miniaudio.h:11255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11255) · [LMX adapter: audio.lm2:51171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51171) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51171)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d8ad374bdbc6dd2c).

  <a id="reading-method-capi_d8ad374bdbc6dd2c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L50340)

  **Call shape [`ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L50340):**

  ```lm2
  audio.miniaudio\ma_sound_get_current_fade_volume(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79553) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11468) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9603216883749edd).

  <a id="reading-method-capi_9603216883749edd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43506)

  **Call shape [`ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43506):**

  ```lm2
  audio.miniaudio\ma_sound_get_cursor_in_pcm_frames(input_pSound input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:79770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79770) · [LMX adapter: audio.lm2:43498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43498)

  Source: [miniaudio.h:11484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11484) · [LMX adapter: audio.lm2:43498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43498) · [miniaudio.h:79770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79770) · [LMX adapter: audio.lm2:43498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43498)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d3cda8ec02e04e1d).

  <a id="reading-method-capi_d3cda8ec02e04e1d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L43447)

  **Call shape [`ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L43447):**

  ```lm2
  audio.miniaudio\ma_sound_get_cursor_in_seconds(input_pSound input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:79806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79806) · [LMX adapter: audio.lm2:43439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43439)

  Source: [miniaudio.h:11486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11486) · [LMX adapter: audio.lm2:43439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43439) · [miniaudio.h:79806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79806) · [LMX adapter: audio.lm2:43439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43439)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a3a08918239b3530).

  <a id="reading-method-capi_a3a08918239b3530"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L43493)

  **Call shape [`ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L43493):**

  ```lm2
  audio.miniaudio\ma_sound_get_data_format(input_pSound input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Implementation in header:** [miniaudio.h:79737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79737) · [LMX adapter: audio.lm2:43478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43478)

  Source: [miniaudio.h:11483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11483) · [LMX adapter: audio.lm2:43478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43478) · [miniaudio.h:79737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79737) · [LMX adapter: audio.lm2:43478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b950c1b9502a97e6).

  <a id="reading-method-capi_b950c1b9502a97e6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L50528)

  **Call shape [`ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L50528):**

  ```lm2
  audio.miniaudio\ma_sound_get_data_source(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79011) · [LMX adapter: audio.lm2:50522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50522)

  Source: [miniaudio.h:11415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11415) · [LMX adapter: audio.lm2:50522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50522) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50522)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bede18787314ecd6).

  <a id="reading-method-capi_bede18787314ecd6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50538)

  **Call shape [`ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50538):**

  ```lm2
  audio.miniaudio\ma_sound_get_engine(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79002) · [LMX adapter: audio.lm2:50532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50532)

  Source: [miniaudio.h:11414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11414) · [LMX adapter: audio.lm2:50532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50532) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50532)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9a5448b26d38139).

  <a id="reading-method-capi_b9a5448b26d38139"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43518)

  **Call shape [`ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43518):**

  ```lm2
  audio.miniaudio\ma_sound_get_length_in_pcm_frames(input_pSound input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:79792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79792) · [LMX adapter: audio.lm2:43510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43510)

  Source: [miniaudio.h:11485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11485) · [LMX adapter: audio.lm2:43510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43510) · [miniaudio.h:79792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79792) · [LMX adapter: audio.lm2:43510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43510)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b370bd14a8db03d1).

  <a id="reading-method-capi_b370bd14a8db03d1"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L43459)

  **Call shape [`ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L43459):**

  ```lm2
  audio.miniaudio\ma_sound_get_length_in_seconds(input_pSound input_pLength)
  ```

  **Implementation in header:** [miniaudio.h:79832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79832) · [LMX adapter: audio.lm2:43451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43451)

  Source: [miniaudio.h:11487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11487) · [LMX adapter: audio.lm2:43451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43451) · [miniaudio.h:79832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79832) · [LMX adapter: audio.lm2:43451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43451)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_96dc4109f9300c06).

  <a id="reading-method-capi_96dc4109f9300c06"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50358)

  **Call shape [`ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50358):**

  ```lm2
  audio.miniaudio\ma_sound_get_max_distance(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79429) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11457) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_456d49ed3abff35e).

  <a id="reading-method-capi_456d49ed3abff35e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50364)

  **Call shape [`ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50364):**

  ```lm2
  audio.miniaudio\ma_sound_get_max_gain(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79393) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11453) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_756abb593e3f25c8).

  <a id="reading-method-capi_756abb593e3f25c8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50370)

  **Call shape [`ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50370):**

  ```lm2
  audio.miniaudio\ma_sound_get_min_distance(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79411) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11455) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c138b8f7098e6218).

  <a id="reading-method-capi_c138b8f7098e6218"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50376)

  **Call shape [`ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50376):**

  ```lm2
  audio.miniaudio\ma_sound_get_min_gain(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79375) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11451) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7fe942a0b2582d40).

  <a id="reading-method-capi_7fe942a0b2582d40"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50388)

  **Call shape [`ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50388):**

  ```lm2
  audio.miniaudio\ma_sound_get_pitch(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79177) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11431) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27c7bf0c4f54eb2a).

  <a id="reading-method-capi_27c7bf0c4f54eb2a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50394)

  **Call shape [`ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50394):**

  ```lm2
  audio.miniaudio\ma_sound_get_rolloff(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79357) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11449) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b1cf762573a2e1d).

  <a id="reading-method-capi_9b1cf762573a2e1d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L50484)

  **Call shape [`ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L50484):**

  ```lm2
  audio.miniaudio\ma_sound_get_time_in_milliseconds(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79646) · [LMX adapter: audio.lm2:50478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50478)

  Source: [miniaudio.h:11477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11477) · [LMX adapter: audio.lm2:50478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50478) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b09e06f5e3b80bd).

  <a id="reading-method-capi_6b09e06f5e3b80bd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50490)

  **Call shape [`ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50490):**

  ```lm2
  audio.miniaudio\ma_sound_get_time_in_pcm_frames(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79637) · [LMX adapter: audio.lm2:50478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50478)

  Source: [miniaudio.h:11476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11476) · [LMX adapter: audio.lm2:50478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50478) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3eac4258168e7594).

  <a id="reading-method-capi_3eac4258168e7594"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50400)

  **Call shape [`ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50400):**

  ```lm2
  audio.miniaudio\ma_sound_get_volume(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79115) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  Source: [miniaudio.h:11425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11425) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50334)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d39c728eeb41f885).

  <a id="reading-method-capi_d39c728eeb41f885"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49730)

  Deprecated. Will be removed in version 0.12. Use ma_sound_config_2() instead.

  **Call shape [`ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49730):**

  ```lm2
  audio.miniaudio\ma_sound_group_config_init()
  ```

  **Implementation in header:** [miniaudio.h:77704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77704) · [LMX adapter: audio.lm2:49724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49724)

  Source: [miniaudio.h:11292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11292) · [LMX adapter: audio.lm2:49724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49724)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6ad968473b50712b).

  <a id="reading-method-capi_6ad968473b50712b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L51189)

  Will be renamed to ma_sound_config_init() in version 0.12.

  **Call shape [`ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L51189):**

  ```lm2
  audio.miniaudio\ma_sound_group_config_init_2(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:77709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77709) · [LMX adapter: audio.lm2:51182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51182)

  Source: [miniaudio.h:11293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11293) · [LMX adapter: audio.lm2:51182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51182) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0cfce4c1e172eb5d).

  <a id="reading-method-capi_0cfce4c1e172eb5d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L51772)

  **Call shape [`ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L51772):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_current_fade_volume(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80133) · [LMX adapter: audio.lm2:51766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51766)

  Source: [miniaudio.h:11538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11538) · [LMX adapter: audio.lm2:51766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51766) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51766)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5fd19045e0bab794).

  <a id="reading-method-capi_5fd19045e0bab794"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50713)

  **Call shape [`ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50713):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_engine(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79908) · [LMX adapter: audio.lm2:50707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50707)

  Source: [miniaudio.h:11493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11493) · [LMX adapter: audio.lm2:50707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50707) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50707)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f415854e1573d502).

  <a id="reading-method-capi_f415854e1573d502"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50561)

  **Call shape [`ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50561):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_max_distance(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80088) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11529) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7a6e7bbea421627d).

  <a id="reading-method-capi_7a6e7bbea421627d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50567)

  **Call shape [`ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50567):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_max_gain(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80068) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11525) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_48e234147e6db4ea).

  <a id="reading-method-capi_48e234147e6db4ea"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50573)

  **Call shape [`ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50573):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_min_distance(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80078) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11527) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8991834af02584d2).

  <a id="reading-method-capi_8991834af02584d2"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50579)

  **Call shape [`ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50579):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_min_gain(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80058) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11523) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_22efb08efe10d3f9).

  <a id="reading-method-capi_22efb08efe10d3f9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50591)

  **Call shape [`ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50591):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_pitch(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79958) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11503) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_75420a6b7e81de2a).

  <a id="reading-method-capi_75420a6b7e81de2a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50597)

  **Call shape [`ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50597):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_rolloff(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80048) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11521) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_26923efae70e5a02).

  <a id="reading-method-capi_26923efae70e5a02"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50675)

  **Call shape [`ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50675):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_time_in_pcm_frames(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80163) · [LMX adapter: audio.lm2:50669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50669)

  Source: [miniaudio.h:11544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11544) · [LMX adapter: audio.lm2:50669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50669) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50669)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_61b2edb0ba9685a4).

  <a id="reading-method-capi_61b2edb0ba9685a4"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50603)

  **Call shape [`ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50603):**

  ```lm2
  audio.miniaudio\ma_sound_group_get_volume(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79928) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  Source: [miniaudio.h:11497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11497) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2eaafffbcd0dc9d7).

  <a id="reading-method-capi_2eaafffbcd0dc9d7"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L45191)

  **Call shape [`ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L45191):**

  ```lm2
  audio.miniaudio\ma_sound_group_init(input_pEngine input_flags input_pParentGroup input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79864) · [LMX adapter: audio.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45177)

  Source: [miniaudio.h:11490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11490) · [LMX adapter: audio.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45177) · [miniaudio.h:79864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79864) · [LMX adapter: audio.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45177)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_31b83c969e9c468e).

  <a id="reading-method-capi_31b83c969e9c468e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45286)

  **Call shape [`ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45286):**

  ```lm2
  audio.miniaudio\ma_sound_group_init_ex(input_pEngine input_pConfig input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79872) · [LMX adapter: audio.lm2:45274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45274)

  Source: [miniaudio.h:11491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11491) · [LMX adapter: audio.lm2:45274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45274) · [miniaudio.h:79872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79872) · [LMX adapter: audio.lm2:45274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45274)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_acbaa9fd3cdfd7ab).

  <a id="reading-method-capi_acbaa9fd3cdfd7ab"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50623)

  **Call shape [`ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50623):**

  ```lm2
  audio.miniaudio\ma_sound_group_is_playing(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80158) · [LMX adapter: audio.lm2:50617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50617)

  Source: [miniaudio.h:11543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11543) · [LMX adapter: audio.lm2:50617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50617) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50617)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c2c17f5fe84245a6).

  <a id="reading-method-capi_c2c17f5fe84245a6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48474)

  **Call shape [`ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48474):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_fade_in_milliseconds(input_pGroup input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:80128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80128) · [LMX adapter: audio.lm2:48463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48463)

  Source: [miniaudio.h:11537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11537) · [LMX adapter: audio.lm2:48463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48463) · [miniaudio.h:80128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80128) · [LMX adapter: audio.lm2:48463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48463)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_467cd7212e5f2640).

  <a id="reading-method-capi_467cd7212e5f2640"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48459)

  **Call shape [`ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48459):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_fade_in_pcm_frames(input_pGroup input_volumeBeg input_volumeEnd input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:80123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80123) · [LMX adapter: audio.lm2:48448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48448)

  Source: [miniaudio.h:11536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11536) · [LMX adapter: audio.lm2:48448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48448) · [miniaudio.h:80123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80123) · [LMX adapter: audio.lm2:48448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48448)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e529268f00a172dc).

  <a id="reading-method-capi_e529268f00a172dc"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48320)

  **Call shape [`ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48320):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_max_distance(input_pGroup input_maxDistance)
  ```

  **Implementation in header:** [miniaudio.h:80083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80083) · [LMX adapter: audio.lm2:48313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48313)

  Source: [miniaudio.h:11528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11528) · [LMX adapter: audio.lm2:48313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48313) · [miniaudio.h:80083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80083) · [LMX adapter: audio.lm2:48313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48313)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a7d6558954b12616).

  <a id="reading-method-capi_a7d6558954b12616"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48331)

  **Call shape [`ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48331):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_max_gain(input_pGroup input_maxGain)
  ```

  **Implementation in header:** [miniaudio.h:80063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80063) · [LMX adapter: audio.lm2:48324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48324)

  Source: [miniaudio.h:11524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11524) · [LMX adapter: audio.lm2:48324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48324) · [miniaudio.h:80063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80063) · [LMX adapter: audio.lm2:48324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48324)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5333d5ce962acfe).

  <a id="reading-method-capi_d5333d5ce962acfe"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48342)

  **Call shape [`ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48342):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_min_distance(input_pGroup input_minDistance)
  ```

  **Implementation in header:** [miniaudio.h:80073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80073) · [LMX adapter: audio.lm2:48335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48335)

  Source: [miniaudio.h:11526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11526) · [LMX adapter: audio.lm2:48335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48335) · [miniaudio.h:80073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80073) · [LMX adapter: audio.lm2:48335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48335)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d424b97ca721bebb).

  <a id="reading-method-capi_d424b97ca721bebb"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48353)

  **Call shape [`ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48353):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_min_gain(input_pGroup input_minGain)
  ```

  **Implementation in header:** [miniaudio.h:80053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80053) · [LMX adapter: audio.lm2:48346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48346)

  Source: [miniaudio.h:11522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11522) · [LMX adapter: audio.lm2:48346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48346) · [miniaudio.h:80053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80053) · [LMX adapter: audio.lm2:48346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48346)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2467fef6928b680d).

  <a id="reading-method-capi_2467fef6928b680d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L48375)

  **Call shape [`ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L48375):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_pitch(input_pGroup input_pitch)
  ```

  **Implementation in header:** [miniaudio.h:79953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79953) · [LMX adapter: audio.lm2:48368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48368)

  Source: [miniaudio.h:11502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11502) · [LMX adapter: audio.lm2:48368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48368) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_57b79e06fdabc2b7).

  <a id="reading-method-capi_57b79e06fdabc2b7"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48386)

  **Call shape [`ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48386):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_rolloff(input_pGroup input_rolloff)
  ```

  **Implementation in header:** [miniaudio.h:80043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80043) · [LMX adapter: audio.lm2:48379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48379)

  Source: [miniaudio.h:11520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11520) · [LMX adapter: audio.lm2:48379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48379) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2b4c80dad36d9b2e).

  <a id="reading-method-capi_2b4c80dad36d9b2e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48568)

  **Call shape [`ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48568):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_start_time_in_milliseconds(input_pGroup input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:80143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80143) · [LMX adapter: audio.lm2:48560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48560)

  Source: [miniaudio.h:11540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11540) · [LMX adapter: audio.lm2:48560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48560) · [miniaudio.h:80143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80143) · [LMX adapter: audio.lm2:48560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48560)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f54e1287e1bbcee).

  <a id="reading-method-capi_4f54e1287e1bbcee"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48548)

  **Call shape [`ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48548):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_start_time_in_pcm_frames(input_pGroup input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:80138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80138) · [LMX adapter: audio.lm2:48540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48540)

  Source: [miniaudio.h:11539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11539) · [LMX adapter: audio.lm2:48540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48540) · [miniaudio.h:80138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80138) · [LMX adapter: audio.lm2:48540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48540)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_13bb3a4ff81c16e9).

  <a id="reading-method-capi_13bb3a4ff81c16e9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48576)

  **Call shape [`ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48576):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_stop_time_in_milliseconds(input_pGroup input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:80153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80153) · [LMX adapter: audio.lm2:48560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48560)

  Source: [miniaudio.h:11542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11542) · [LMX adapter: audio.lm2:48560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48560) · [miniaudio.h:80153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80153) · [LMX adapter: audio.lm2:48560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48560)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3577a9e659da4cd9).

  <a id="reading-method-capi_3577a9e659da4cd9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48556)

  **Call shape [`ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48556):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_stop_time_in_pcm_frames(input_pGroup input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:80148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80148) · [LMX adapter: audio.lm2:48540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48540)

  Source: [miniaudio.h:11541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11541) · [LMX adapter: audio.lm2:48540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48540) · [miniaudio.h:80148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80148) · [LMX adapter: audio.lm2:48540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48540)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d2528ee5beacae8).

  <a id="reading-method-capi_4d2528ee5beacae8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L48398)

  **Call shape [`ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L48398):**

  ```lm2
  audio.miniaudio\ma_sound_group_set_volume(input_pGroup input_volume)
  ```

  **Implementation in header:** [miniaudio.h:79923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79923) · [LMX adapter: audio.lm2:48390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48390)

  Source: [miniaudio.h:11496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11496) · [LMX adapter: audio.lm2:48390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48390) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:48390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48390)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1e8fb5b7ec9730ca).

  <a id="reading-method-capi_1e8fb5b7ec9730ca"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L51782)

  **Call shape [`ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L51782):**

  ```lm2
  audio.miniaudio\ma_sound_group_start(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79913) · [LMX adapter: audio.lm2:51776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51776)

  Source: [miniaudio.h:11494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11494) · [LMX adapter: audio.lm2:51776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51776) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51776)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_00730a1e4e9b3c35).

  <a id="reading-method-capi_00730a1e4e9b3c35"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L51788)

  **Call shape [`ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L51788):**

  ```lm2
  audio.miniaudio\ma_sound_group_stop(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79918) · [LMX adapter: audio.lm2:51776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51776)

  Source: [miniaudio.h:11495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11495) · [LMX adapter: audio.lm2:51776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51776) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51776)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_235e13a2ef6f3645).

  <a id="reading-method-capi_235e13a2ef6f3645"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51797)

  **Call shape [`ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51797):**

  ```lm2
  audio.miniaudio\ma_sound_group_uninit(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79903) · [LMX adapter: audio.lm2:51792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51792)

  Source: [miniaudio.h:11492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11492) · [LMX adapter: audio.lm2:51792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51792) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51792)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0c98b2e8aaf1cbe5).

  <a id="reading-method-capi_0c98b2e8aaf1cbe5"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L45310)

  **Call shape [`ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L45310):**

  ```lm2
  audio.miniaudio\ma_sound_init_copy(input_pEngine input_pExistingSound input_flags input_pGroup input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78875) · [LMX adapter: audio.lm2:45291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45291)

  Source: [miniaudio.h:11409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11409) · [LMX adapter: audio.lm2:45291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45291) · [miniaudio.h:78875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78875) · [LMX adapter: audio.lm2:45291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45291)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_17a1a7fd6a23dd4a).

  <a id="reading-method-capi_17a1a7fd6a23dd4a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45269)

  **Call shape [`ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45269):**

  ```lm2
  audio.miniaudio\ma_sound_init_ex(input_pEngine input_pConfig input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78940) · [LMX adapter: audio.lm2:45256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45256)

  Source: [miniaudio.h:11412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11412) · [LMX adapter: audio.lm2:45256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45256) · [miniaudio.h:11252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11252) · [LMX adapter: audio.lm2:45256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45256)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_340f7a27a97bef21).

  <a id="reading-method-capi_340f7a27a97bef21"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L45333)

  **Call shape [`ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L45333):**

  ```lm2
  audio.miniaudio\ma_sound_init_from_data_source(input_pEngine input_pDataSource input_flags input_pGroup input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78931) · [LMX adapter: audio.lm2:45315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45315)

  Source: [miniaudio.h:11411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11411) · [LMX adapter: audio.lm2:45315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45315) · [miniaudio.h:78931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78931) · [LMX adapter: audio.lm2:45315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45315)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7d2383271bdc8ed7).

  <a id="reading-method-capi_7d2383271bdc8ed7"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L44996)

  **Call shape [`ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L44996):**

  ```lm2
  audio.miniaudio\ma_sound_init_from_file(input_pEngine input_pFilePath input_flags input_pGroup input_pDoneFence input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78841) · [LMX adapter: audio.lm2:44977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44977)

  Source: [miniaudio.h:11407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11407) · [LMX adapter: audio.lm2:44977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44977) · [miniaudio.h:78841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78841) · [LMX adapter: audio.lm2:44977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44977)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_785d81b08ec3d4c5).

  <a id="reading-method-capi_785d81b08ec3d4c5"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L45055)

  **Call shape [`ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L45055):**

  ```lm2
  audio.miniaudio\ma_sound_init_from_file_w(input_pEngine input_pFilePath input_flags input_pGroup input_pDoneFence input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78858) · [LMX adapter: audio.lm2:45036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45036)

  Source: [miniaudio.h:11408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11408) · [LMX adapter: audio.lm2:45036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45036) · [miniaudio.h:78858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78858) · [LMX adapter: audio.lm2:45036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45036)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0b344a99e0437abd).

  <a id="reading-method-capi_0b344a99e0437abd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50426)

  **Call shape [`ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50426):**

  ```lm2
  audio.miniaudio\ma_sound_is_looping(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79671) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414)

  Source: [miniaudio.h:11479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11479) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_857aaee5766ba158).

  <a id="reading-method-capi_857aaee5766ba158"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50432)

  **Call shape [`ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50432):**

  ```lm2
  audio.miniaudio\ma_sound_is_playing(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79628) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414)

  Source: [miniaudio.h:11475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11475) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50414)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5c9347aadb5e9552).

  <a id="reading-method-capi_5c9347aadb5e9552"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L51736)

  **Call shape [`ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L51736):**

  ```lm2
  audio.miniaudio\ma_sound_reset_fade(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79095) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  Source: [miniaudio.h:11422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11422) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e111abe8111bd111).

  <a id="reading-method-capi_e111abe8111bd111"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L51742)

  **Call shape [`ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L51742):**

  ```lm2
  audio.miniaudio\ma_sound_reset_start_time(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79085) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  Source: [miniaudio.h:11420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11420) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_60a34d31841f2100).

  <a id="reading-method-capi_60a34d31841f2100"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L51748)

  **Call shape [`ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L51748):**

  ```lm2
  audio.miniaudio\ma_sound_reset_stop_time(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79090) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  Source: [miniaudio.h:11421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11421) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a977a74d05601254).

  <a id="reading-method-capi_a977a74d05601254"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L51755)

  Resets fades and scheduled stop time. Does not seek back to the start.

  **Call shape [`ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L51755):**

  ```lm2
  audio.miniaudio\ma_sound_reset_stop_time_and_fade(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79100) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  Source: [miniaudio.h:11423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11423) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b302df93784bc851).

  <a id="reading-method-capi_b302df93784bc851"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L48740)

  Just a wrapper around ma_data_source_seek_to_pcm_frame().

  **Call shape [`ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L48740):**

  ```lm2
  audio.miniaudio\ma_sound_seek_to_pcm_frame(input_pSound input_frameIndex)
  ```

  **Implementation in header:** [miniaudio.h:79699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79699) · [LMX adapter: audio.lm2:48731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48731)

  Source: [miniaudio.h:11481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11481) · [LMX adapter: audio.lm2:48731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48731) · [miniaudio.h:79699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79699) · [LMX adapter: audio.lm2:48731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48731)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9e2a890a97553c29).

  <a id="reading-method-capi_9e2a890a97553c29"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L48163)

  Abstraction to ma_sound_seek_to_pcm_frame()

  **Call shape [`ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L48163):**

  ```lm2
  audio.miniaudio\ma_sound_seek_to_second(input_pSound input_seekPointInSeconds)
  ```

  **Implementation in header:** [miniaudio.h:79716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79716) · [LMX adapter: audio.lm2:48154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48154)

  Source: [miniaudio.h:11482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11482) · [LMX adapter: audio.lm2:48154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48154) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48154)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a719eec9b433701).

  <a id="reading-method-capi_9a719eec9b433701"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L48651)

  **Call shape [`ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L48651):**

  ```lm2
  audio.miniaudio\ma_sound_set_end_callback(input_pSound input_callback input_pUserData)
  ```

  **Implementation in header:** [miniaudio.h:79846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79846) · [LMX adapter: audio.lm2:48641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48641)

  Source: [miniaudio.h:11488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11488) · [LMX adapter: audio.lm2:48641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48641) · [miniaudio.h:79846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79846) · [LMX adapter: audio.lm2:48641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48641)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c92edd50a9f6b98c).

  <a id="reading-method-capi_c92edd50a9f6b98c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48251)

  **Call shape [`ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48251):**

  ```lm2
  audio.miniaudio\ma_sound_set_fade_in_milliseconds(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79514) · [LMX adapter: audio.lm2:48240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48240)

  Source: [miniaudio.h:11465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11465) · [LMX adapter: audio.lm2:48240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48240) · [miniaudio.h:79514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79514) · [LMX adapter: audio.lm2:48240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48240)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5e427b21b354ff8).

  <a id="reading-method-capi_d5e427b21b354ff8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48236)

  **Call shape [`ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48236):**

  ```lm2
  audio.miniaudio\ma_sound_set_fade_in_pcm_frames(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79505) · [LMX adapter: audio.lm2:48225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48225)

  Source: [miniaudio.h:11464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11464) · [LMX adapter: audio.lm2:48225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48225) · [miniaudio.h:79505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79505) · [LMX adapter: audio.lm2:48225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48225)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b2c8fd1d3c466c69).

  <a id="reading-method-capi_b2c8fd1d3c466c69"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48286)

  **Call shape [`ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48286):**

  ```lm2
  audio.miniaudio\ma_sound_set_fade_start_in_milliseconds(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79540) · [LMX adapter: audio.lm2:48273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48273)

  Source: [miniaudio.h:11467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11467) · [LMX adapter: audio.lm2:48273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48273) · [miniaudio.h:79540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79540) · [LMX adapter: audio.lm2:48273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48273)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b1f5cd3c0da002b0).

  <a id="reading-method-capi_b1f5cd3c0da002b0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48269)

  **Call shape [`ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48269):**

  ```lm2
  audio.miniaudio\ma_sound_set_fade_start_in_pcm_frames(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInFrames input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79523) · [LMX adapter: audio.lm2:48256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48256)

  Source: [miniaudio.h:11466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11466) · [LMX adapter: audio.lm2:48256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48256) · [miniaudio.h:79523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79523) · [LMX adapter: audio.lm2:48256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48256)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e143d072d8cef7d4).

  <a id="reading-method-capi_e143d072d8cef7d4"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L48611)

  **Call shape [`ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L48611):**

  ```lm2
  audio.miniaudio\ma_sound_set_looping(input_pSound input_isLooping)
  ```

  **Implementation in header:** [miniaudio.h:79656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79656) · [LMX adapter: audio.lm2:48604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48604)

  Source: [miniaudio.h:11478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11478) · [LMX adapter: audio.lm2:48604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48604) · [miniaudio.h:79656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79656) · [LMX adapter: audio.lm2:48604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48604)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3db215562ed33b30).

  <a id="reading-method-capi_3db215562ed33b30"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48084)

  **Call shape [`ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48084):**

  ```lm2
  audio.miniaudio\ma_sound_set_max_distance(input_pSound input_maxDistance)
  ```

  **Implementation in header:** [miniaudio.h:79420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79420) · [LMX adapter: audio.lm2:48077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48077)

  Source: [miniaudio.h:11456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11456) · [LMX adapter: audio.lm2:48077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48077) · [miniaudio.h:79420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79420) · [LMX adapter: audio.lm2:48077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48077)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb24583df8506cdd).

  <a id="reading-method-capi_eb24583df8506cdd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48095)

  **Call shape [`ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48095):**

  ```lm2
  audio.miniaudio\ma_sound_set_max_gain(input_pSound input_maxGain)
  ```

  **Implementation in header:** [miniaudio.h:79384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79384) · [LMX adapter: audio.lm2:48088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48088)

  Source: [miniaudio.h:11452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11452) · [LMX adapter: audio.lm2:48088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48088) · [miniaudio.h:79384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79384) · [LMX adapter: audio.lm2:48088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48088)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d3e8ec4762a0968).

  <a id="reading-method-capi_4d3e8ec4762a0968"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48106)

  **Call shape [`ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48106):**

  ```lm2
  audio.miniaudio\ma_sound_set_min_distance(input_pSound input_minDistance)
  ```

  **Implementation in header:** [miniaudio.h:79402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79402) · [LMX adapter: audio.lm2:48099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48099)

  Source: [miniaudio.h:11454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11454) · [LMX adapter: audio.lm2:48099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48099) · [miniaudio.h:79402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79402) · [LMX adapter: audio.lm2:48099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48099)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7ef6d6020cdf2c68).

  <a id="reading-method-capi_7ef6d6020cdf2c68"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48117)

  **Call shape [`ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48117):**

  ```lm2
  audio.miniaudio\ma_sound_set_min_gain(input_pSound input_minGain)
  ```

  **Implementation in header:** [miniaudio.h:79366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79366) · [LMX adapter: audio.lm2:48110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48110)

  Source: [miniaudio.h:11450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11450) · [LMX adapter: audio.lm2:48110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48110) · [miniaudio.h:79366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79366) · [LMX adapter: audio.lm2:48110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48110)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a99e860ff2cec42c).

  <a id="reading-method-capi_a99e860ff2cec42c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L48139)

  **Call shape [`ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L48139):**

  ```lm2
  audio.miniaudio\ma_sound_set_pitch(input_pSound input_pitch)
  ```

  **Implementation in header:** [miniaudio.h:79164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79164) · [LMX adapter: audio.lm2:48132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48132)

  Source: [miniaudio.h:11430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11430) · [LMX adapter: audio.lm2:48132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48132) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_643f3520eb4d397b).

  <a id="reading-method-capi_643f3520eb4d397b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48150)

  **Call shape [`ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48150):**

  ```lm2
  audio.miniaudio\ma_sound_set_rolloff(input_pSound input_rolloff)
  ```

  **Implementation in header:** [miniaudio.h:79348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79348) · [LMX adapter: audio.lm2:48143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48143)

  Source: [miniaudio.h:11448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11448) · [LMX adapter: audio.lm2:48143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48143) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48143)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a2754d3601a1a6c).

  <a id="reading-method-capi_0a2754d3601a1a6c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48696)

  **Call shape [`ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48696):**

  ```lm2
  audio.miniaudio\ma_sound_set_start_time_in_milliseconds(input_pSound input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79571) · [LMX adapter: audio.lm2:48688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48688)

  Source: [miniaudio.h:11470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11470) · [LMX adapter: audio.lm2:48688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48688) · [miniaudio.h:79571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79571) · [LMX adapter: audio.lm2:48688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48688)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_56c67843b41b78e8).

  <a id="reading-method-capi_56c67843b41b78e8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48676)

  **Call shape [`ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48676):**

  ```lm2
  audio.miniaudio\ma_sound_set_start_time_in_pcm_frames(input_pSound input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79562) · [LMX adapter: audio.lm2:48668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48668)

  Source: [miniaudio.h:11469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11469) · [LMX adapter: audio.lm2:48668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48668) · [miniaudio.h:79562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79562) · [LMX adapter: audio.lm2:48668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48668)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1951485dca614afd).

  <a id="reading-method-capi_1951485dca614afd"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48704)

  **Call shape [`ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48704):**

  ```lm2
  audio.miniaudio\ma_sound_set_stop_time_in_milliseconds(input_pSound input_absoluteGlobalTimeInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79589) · [LMX adapter: audio.lm2:48688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48688)

  Source: [miniaudio.h:11472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11472) · [LMX adapter: audio.lm2:48688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48688) · [miniaudio.h:79589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79589) · [LMX adapter: audio.lm2:48688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48688)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f22318cf42184032).

  <a id="reading-method-capi_f22318cf42184032"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48684)

  **Call shape [`ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48684):**

  ```lm2
  audio.miniaudio\ma_sound_set_stop_time_in_pcm_frames(input_pSound input_absoluteGlobalTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79580) · [LMX adapter: audio.lm2:48668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48668)

  Source: [miniaudio.h:11471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11471) · [LMX adapter: audio.lm2:48668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48668) · [miniaudio.h:79580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79580) · [LMX adapter: audio.lm2:48668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48668)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_de63e0e4c01caa91).

  <a id="reading-method-capi_de63e0e4c01caa91"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48767)

  **Call shape [`ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48767):**

  ```lm2
  audio.miniaudio\ma_sound_set_stop_time_with_fade_in_milliseconds(input_pSound input_stopAbsoluteGlobalTimeInMilliseconds input_fadeLengthInMilliseconds)
  ```

  **Implementation in header:** [miniaudio.h:79615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79615) · [LMX adapter: audio.lm2:48758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48758)

  Source: [miniaudio.h:11474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11474) · [LMX adapter: audio.lm2:48758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48758) · [miniaudio.h:79615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79615) · [LMX adapter: audio.lm2:48758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48758)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ef54d6e36c41c5bb).

  <a id="reading-method-capi_ef54d6e36c41c5bb"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48754)

  **Call shape [`ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48754):**

  ```lm2
  audio.miniaudio\ma_sound_set_stop_time_with_fade_in_pcm_frames(input_pSound input_stopAbsoluteGlobalTimeInFrames input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79598) · [LMX adapter: audio.lm2:48745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48745)

  Source: [miniaudio.h:11473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11473) · [LMX adapter: audio.lm2:48745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48745) · [miniaudio.h:79598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79598) · [LMX adapter: audio.lm2:48745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48745)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cc57a9d281f978d8).

  <a id="reading-method-capi_cc57a9d281f978d8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L48175)

  **Call shape [`ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L48175):**

  ```lm2
  audio.miniaudio\ma_sound_set_volume(input_pSound input_volume)
  ```

  **Implementation in header:** [miniaudio.h:79106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79106) · [LMX adapter: audio.lm2:48167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48167)

  Source: [miniaudio.h:11424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11424) · [LMX adapter: audio.lm2:48167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48167) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:48167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48167)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_773fad982a54748a).

  <a id="reading-method-capi_773fad982a54748a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L51721)

  **Call shape [`ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L51721):**

  ```lm2
  audio.miniaudio\ma_sound_start(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79020) · [LMX adapter: audio.lm2:51715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51715)

  Source: [miniaudio.h:11416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11416) · [LMX adapter: audio.lm2:51715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51715) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51715)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_597e0e7cb7da1597).

  <a id="reading-method-capi_597e0e7cb7da1597"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L51727)

  **Call shape [`ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L51727):**

  ```lm2
  audio.miniaudio\ma_sound_stop(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79048) · [LMX adapter: audio.lm2:51715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51715)

  Source: [miniaudio.h:11417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11417) · [LMX adapter: audio.lm2:51715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51715) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51715)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c5759ee2ec2aba64).

  <a id="reading-method-capi_c5759ee2ec2aba64"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48718)

  Will overwrite any scheduled stop and fade. If you want to restart the sound, first reset it with `ma_sound_reset_stop_time_and_fade()`. There are plans to make this less awkward in the future.

  **Call shape [`ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48718):**

  ```lm2
  audio.miniaudio\ma_sound_stop_with_fade_in_milliseconds(input_pSound input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79072) · [LMX adapter: audio.lm2:48708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48708)

  Source: [miniaudio.h:11419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11419) · [LMX adapter: audio.lm2:48708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48708) · [miniaudio.h:79072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79072) · [LMX adapter: audio.lm2:48708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48708)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_937c0d6f4d967263).

  <a id="reading-method-capi_937c0d6f4d967263"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48727)

  Will overwrite any scheduled stop and fade. If you want to restart the sound, first reset it with `ma_sound_reset_stop_time_and_fade()`. There are plans to make this less awkward in the future.

  **Call shape [`ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48727):**

  ```lm2
  audio.miniaudio\ma_sound_stop_with_fade_in_pcm_frames(input_pSound input_fadeLengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:79060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79060) · [LMX adapter: audio.lm2:48708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48708)

  Source: [miniaudio.h:11418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11418) · [LMX adapter: audio.lm2:48708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48708) · [miniaudio.h:79060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79060) · [LMX adapter: audio.lm2:48708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48708)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcf49de8ace13dd3).

  <a id="reading-method-capi_dcf49de8ace13dd3"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51761)

  **Call shape [`ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51761):**

  ```lm2
  audio.miniaudio\ma_sound_uninit(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:78973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78973) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  Source: [miniaudio.h:11413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11413) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51731)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dffa10a37ea003ce).

  <a id="reading-method-capi_dffa10a37ea003ce"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="example-capi_148441c4effa8003"></a>
### LMX example · `cs_get_channel_count`

Inspect a loaded audio source before choosing a processing path.

```lm2
MonoSource:
    const: recording :@audio.cute_sound\cs_audio_source_t
    return: int
    run:
        channels :int audio.cute_sound\cs_get_channel_count(recording)
        return: channels = 1
```

A mono recording reports one channel. The method identifies sources suitable for single-channel processing.

[`cs_get_channel_count`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_148441c4effa8003) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2#L60)

**Practical examples**

- [Load a WAV source without an audio device](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#scenario-more_systems_cute_sound_wav)
