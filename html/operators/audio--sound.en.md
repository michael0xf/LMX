# Playback and sound control

Playback and sound control — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A sound object connects a source to playback. After loading, set volume, looping and position, start playback and update settings while it plays. Fades and scheduled starts use engine time or PCM frames according to the interface.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L735) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L37149) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L826)

  **Call shape [`cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L826):**

  ```lm2
  audio\cute_sound\cs_get_channel_count(input_audio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_148441c4effa8003).

- [`audio\cs_get_context_ptr`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a8e5ffa270ef66d6)

  Sometimes useful for dynamic library shenanigans.

  **Call form `cs_get_context_ptr`:** C99 f() does not establish the argument contract

  Source: [cute_sound.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L215) · [cute_sound.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a8e5ffa270ef66d6).

- [`audio\cs_get_global_context`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_47bce27fc57079dd)

  **Call form `cs_get_global_context`:** C99 f() does not establish the argument contract

  Source: [cute_sound.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_47bce27fc57079dd).

- [`audio\cs_get_global_user_allocator_context`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b2c2a06f20113d85)

  **Call form `cs_get_global_user_allocator_context`:** C99 f() does not establish the argument contract

  Source: [cute_sound.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b2c2a06f20113d85).

- [`audio\cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L831)

  **Call shape [`cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L831):**

  ```lm2
  audio\cute_sound\cs_get_sample_count(input_audio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_ea9c8edf52ca843e).

- [`audio\cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L836)

  **Call shape [`cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L836):**

  ```lm2
  audio\cute_sound\cs_get_sample_rate(input_audio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_702e3d9a649549bb).

- [`audio\cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1078)

  **Call shape [`cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1078):**

  ```lm2
  audio\cute_sound\cs_music_crossfade(input_audio input_cross_fade_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3d2529c4d22f8de7).

- [`audio\cs_music_get_time`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_e48951ff974beadc)

  **Call form `cs_music_get_time`:** C99 f() does not establish the argument contract

  Source: [cute_sound.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_e48951ff974beadc).

- [`audio\cs_music_pause`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7dc688770ee49b7b)

  **Call form `cs_music_pause`:** C99 f() does not establish the argument contract

  Source: [cute_sound.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7dc688770ee49b7b).

- [`audio\cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1088)

  **Call shape [`cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1088):**

  ```lm2
  audio\cute_sound\cs_music_play(input_audio input_fade_in_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_1cadecee0587ccb2).

- [`audio\cs_music_resume`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3ea1f11521777fe6)

  **Call form `cs_music_resume`:** C99 f() does not establish the argument contract

  Source: [cute_sound.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3ea1f11521777fe6).

- [`audio\cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L750)

  **Call shape [`cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L750):**

  ```lm2
  audio\cute_sound\cs_music_set_loop(input_true_to_loop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_89962fa106e38188).

- [`audio\cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L880)

  **Call shape [`cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L880):**

  ```lm2
  audio\cute_sound\cs_music_set_pitch(input_pitch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a56a5c3298250b45).

- [`audio\cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L846)

  **Call shape [`cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L846):**

  ```lm2
  audio\cute_sound\cs_music_set_time(input_time_in_seconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_eedff240b515718a).

- [`audio\cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L888)

  **Call shape [`cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L888):**

  ```lm2
  audio\cute_sound\cs_music_set_volume(input_volume_0_to_1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_503d3bc3f195349f).

- [`audio\cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L864)

  **Call shape [`cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L864):**

  ```lm2
  audio\cute_sound\cs_music_stop(input_fade_out_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7c97e9ac89f1961f).

- [`audio\cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1101)

  **Call shape [`cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1101):**

  ```lm2
  audio\cute_sound\cs_music_switch_to(input_audio input_fade_out_time input_fade_in_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_33b3852c63e40e93).

- [`audio\cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1067)

  **Call shape [`cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1067):**

  ```lm2
  audio\cute_sound\cs_play_sound(input_audio input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_08bac8d509749d6c).

- [`audio\cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1131)

  **Call shape [`cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1131):**

  ```lm2
  audio\cute_sound\cs_set_context_ptr(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a6eb0537847c77f5).

- [`audio\cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1123)

  **Call shape [`cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1123):**

  ```lm2
  audio\cute_sound\cs_set_global_context(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_ffdbbd59267083d8).

- [`audio\cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L742)

  **Call shape [`cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L742):**

  ```lm2
  audio\cute_sound\cs_set_global_pause(input_true_for_paused)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_0c9293dc712899c5).

- [`audio\cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1139)

  **Call shape [`cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1139):**

  ```lm2
  audio\cute_sound\cs_set_global_user_allocator_context(input_user_allocator_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a412059b43d1819c).

- [`audio\cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L893)

  **Call shape [`cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L893):**

  ```lm2
  audio\cute_sound\cs_set_global_volume(input_volume_0_to_1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a85adf3c5a826d5f).

- [`audio\cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L898)

  **Call shape [`cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L898):**

  ```lm2
  audio\cute_sound\cs_set_playing_sounds_volume(input_volume_0_to_1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_957767f60272f4ab).

- [`audio\cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L770)

  **Call shape [`cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L770):**

  ```lm2
  audio\cute_sound\cs_sound_get_is_looped(input_sound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_dd47d890ba72d688).

- [`audio\cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L775)

  **Call shape [`cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L775):**

  ```lm2
  audio\cute_sound\cs_sound_get_is_paused(input_sound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7b5137610f41bcf7).

- [`audio\cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L803)

  **Call shape [`cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L803):**

  ```lm2
  audio\cute_sound\cs_sound_get_pitch(input_sound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_36985fb4bc066506).

- [`audio\cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L789)

  **Call shape [`cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L789):**

  ```lm2
  audio\cute_sound\cs_sound_get_time(input_sound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_6ba9e60f3882ef6f).

- [`audio\cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L808)

  **Call shape [`cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L808):**

  ```lm2
  audio\cute_sound\cs_sound_get_volume(input_sound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_243b8a34509b5493).

- [`audio\cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L780)

  **Call shape [`cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L780):**

  ```lm2
  audio\cute_sound\cs_sound_is_active(input_sound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_767e52337702525b).

- [`audio\cs_sound_params_default`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_c6f877a128719520)

  **Call form `cs_sound_params_default`:** C99 f() does not establish the argument contract

  Source: [cute_sound.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_c6f877a128719520).

- [`audio\cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L909)

  **Call shape [`cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L909):**

  ```lm2
  audio\cute_sound\cs_sound_set_is_looped(input_sound input_true_for_looped)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_114943e2bcdfc1df).

- [`audio\cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L919)

  **Call shape [`cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L919):**

  ```lm2
  audio\cute_sound\cs_sound_set_is_paused(input_sound input_true_for_paused)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4f684c4067c483db).

- [`audio\cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L952)

  **Call shape [`cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L952):**

  ```lm2
  audio\cute_sound\cs_sound_set_pitch(input_sound input_pitch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_4fb33356b7fd8cd7).

- [`audio\cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L931)

  **Call shape [`cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L931):**

  ```lm2
  audio\cute_sound\cs_sound_set_time(input_sound input_time_in_seconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_2fcbd5f51cd3a7be).

- [`audio\cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L962)

  **Call shape [`cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L962):**

  ```lm2
  audio\cute_sound\cs_sound_set_volume(input_sound input_volume_0_to_1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_073e430a0248fa8b).

- [`audio\cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L816)

  **Call shape [`cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L816):**

  ```lm2
  audio\cute_sound\cs_sound_stop(input_sound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_327f4aca1e1e9295).

- [`audio\cs_stop_all_playing_sounds`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_5a40d38de1f7933b)

  **Call form `cs_stop_all_playing_sounds`:** C99 f() does not establish the argument contract

  Source: [cute_sound.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_5a40d38de1f7933b).

- [`audio\ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L37695)

  **Call shape [`ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L37695):**

  ```lm2
  audio\miniaudio\ma_sound_at_end(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11480)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9aeacaf20ba9a221).

- [`audio\ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47253)

  Deprecated. Will be removed in version 0.12. Use ma_sound_config_2() instead.

  **Call shape [`ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47253):**

  ```lm2
  audio\miniaudio\ma_sound_config_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [miniaudio.h:11254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11254) · [miniaudio.h:11254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11254)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27356147bc1c28a8).

- [`audio\ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L47541)

  Will be renamed to ma_sound_config_init() in version 0.12.

  **Call shape [`ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L47541):**

  ```lm2
  audio\miniaudio\ma_sound_config_init_2(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11255) · [miniaudio.h:11255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11255)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d8ad374bdbc6dd2c).

- [`audio\ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L37789)

  **Call shape [`ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L37789):**

  ```lm2
  audio\miniaudio\ma_sound_get_current_fade_volume(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11468)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9603216883749edd).

- [`audio\ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L40301)

  **Call shape [`ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L40301):**

  ```lm2
  audio\miniaudio\ma_sound_get_cursor_in_pcm_frames(input_pSound input_pCursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11484)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d3cda8ec02e04e1d).

- [`audio\ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L40324)

  **Call shape [`ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L40324):**

  ```lm2
  audio\miniaudio\ma_sound_get_cursor_in_seconds(input_pSound input_pCursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11486)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a3a08918239b3530).

- [`audio\ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L40289)

  **Call shape [`ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L40289):**

  ```lm2
  audio\miniaudio\ma_sound_get_data_format(input_pSound input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11483)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b950c1b9502a97e6).

- [`audio\ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L37848)

  **Call shape [`ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L37848):**

  ```lm2
  audio\miniaudio\ma_sound_get_data_source(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11415)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bede18787314ecd6).

- [`audio\ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L37857)

  **Call shape [`ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L37857):**

  ```lm2
  audio\miniaudio\ma_sound_get_engine(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11414)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9a5448b26d38139).

- [`audio\ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L40312)

  **Call shape [`ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L40312):**

  ```lm2
  audio\miniaudio\ma_sound_get_length_in_pcm_frames(input_pSound input_pLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11485)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b370bd14a8db03d1).

- [`audio\ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L40335)

  **Call shape [`ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L40335):**

  ```lm2
  audio\miniaudio\ma_sound_get_length_in_seconds(input_pSound input_pLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11487)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_96dc4109f9300c06).

- [`audio\ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L37804)

  **Call shape [`ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L37804):**

  ```lm2
  audio\miniaudio\ma_sound_get_max_distance(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11457)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_456d49ed3abff35e).

- [`audio\ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L37809)

  **Call shape [`ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L37809):**

  ```lm2
  audio\miniaudio\ma_sound_get_max_gain(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11453)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_756abb593e3f25c8).

- [`audio\ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L37814)

  **Call shape [`ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L37814):**

  ```lm2
  audio\miniaudio\ma_sound_get_min_distance(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11455)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c138b8f7098e6218).

- [`audio\ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L37819)

  **Call shape [`ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L37819):**

  ```lm2
  audio\miniaudio\ma_sound_get_min_gain(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11451)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7fe942a0b2582d40).

- [`audio\ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L37829)

  **Call shape [`ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L37829):**

  ```lm2
  audio\miniaudio\ma_sound_get_pitch(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11431)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27c7bf0c4f54eb2a).

- [`audio\ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L37834)

  **Call shape [`ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L37834):**

  ```lm2
  audio\miniaudio\ma_sound_get_rolloff(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11449)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b1cf762573a2e1d).

- [`audio\ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L37751)

  **Call shape [`ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L37751):**

  ```lm2
  audio\miniaudio\ma_sound_get_time_in_milliseconds(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11477)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b09e06f5e3b80bd).

- [`audio\ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L37756)

  **Call shape [`ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L37756):**

  ```lm2
  audio\miniaudio\ma_sound_get_time_in_pcm_frames(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11476)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3eac4258168e7594).

- [`audio\ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L37839)

  **Call shape [`ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L37839):**

  ```lm2
  audio\miniaudio\ma_sound_get_volume(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11425)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d39c728eeb41f885).

- [`audio\ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47262)

  Deprecated. Will be removed in version 0.12. Use ma_sound_config_2() instead.

  **Call shape [`ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47262):**

  ```lm2
  audio\miniaudio\ma_sound_group_config_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [miniaudio.h:11292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11292) · [miniaudio.h:11292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11292)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6ad968473b50712b).

- [`audio\ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L47551)

  Will be renamed to ma_sound_config_init() in version 0.12.

  **Call shape [`ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L47551):**

  ```lm2
  audio\miniaudio\ma_sound_group_config_init_2(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11293) · [miniaudio.h:11293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11293)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0cfce4c1e172eb5d).

- [`audio\ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L48107)

  **Call shape [`ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L48107):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_current_fade_volume(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11538)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5fd19045e0bab794).

- [`audio\ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L38009)

  **Call shape [`ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L38009):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_engine(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11493)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f415854e1573d502).

- [`audio\ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L37965)

  **Call shape [`ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L37965):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_max_distance(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11529)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7a6e7bbea421627d).

- [`audio\ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L37970)

  **Call shape [`ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L37970):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_max_gain(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11525)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_48e234147e6db4ea).

- [`audio\ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L37975)

  **Call shape [`ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L37975):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_min_distance(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11527)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8991834af02584d2).

- [`audio\ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L37980)

  **Call shape [`ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L37980):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_min_gain(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11523)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_22efb08efe10d3f9).

- [`audio\ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L37990)

  **Call shape [`ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L37990):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pitch(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11503)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_75420a6b7e81de2a).

- [`audio\ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L37995)

  **Call shape [`ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L37995):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_rolloff(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11521)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_26923efae70e5a02).

- [`audio\ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L37922)

  **Call shape [`ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L37922):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_time_in_pcm_frames(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11544)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_61b2edb0ba9685a4).

- [`audio\ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L38000)

  **Call shape [`ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L38000):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_volume(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11497)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2eaafffbcd0dc9d7).

- [`audio\ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L43151)

  **Call shape [`ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L43151):**

  ```lm2
  audio\miniaudio\ma_sound_group_init(input_pEngine input_flags input_pParentGroup input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11490)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_31b83c969e9c468e).

- [`audio\ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43028)

  **Call shape [`ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43028):**

  ```lm2
  audio\miniaudio\ma_sound_group_init_ex(input_pEngine input_pConfig input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11491)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_acbaa9fd3cdfd7ab).

- [`audio\ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L37876)

  **Call shape [`ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L37876):**

  ```lm2
  audio\miniaudio\ma_sound_group_is_playing(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11543)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c2c17f5fe84245a6).

- [`audio\ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L46189)

  **Call shape [`ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L46189):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_fade_in_milliseconds(input_pGroup input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11537)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_467cd7212e5f2640).

- [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46175)

  **Call shape [`ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46175):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_fade_in_pcm_frames(input_pGroup input_volumeBeg input_volumeEnd input_fadeLengthInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11536)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e529268f00a172dc).

- [`audio\ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L46090)

  **Call shape [`ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L46090):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_max_distance(input_pGroup input_maxDistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11528)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a7d6558954b12616).

- [`audio\ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L46100)

  **Call shape [`ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L46100):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_max_gain(input_pGroup input_maxGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11524)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5333d5ce962acfe).

- [`audio\ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L46110)

  **Call shape [`ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L46110):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_min_distance(input_pGroup input_minDistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11526)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d424b97ca721bebb).

- [`audio\ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L46120)

  **Call shape [`ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L46120):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_min_gain(input_pGroup input_minGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11522)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2467fef6928b680d).

- [`audio\ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L46140)

  **Call shape [`ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L46140):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pitch(input_pGroup input_pitch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11502)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_57b79e06fdabc2b7).

- [`audio\ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L46150)

  **Call shape [`ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L46150):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_rolloff(input_pGroup input_rolloff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11520)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2b4c80dad36d9b2e).

- [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L46053)

  **Call shape [`ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L46053):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_start_time_in_milliseconds(input_pGroup input_absoluteGlobalTimeInMilliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11540)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f54e1287e1bbcee).

- [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46037)

  **Call shape [`ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46037):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_start_time_in_pcm_frames(input_pGroup input_absoluteGlobalTimeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11539)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_13bb3a4ff81c16e9).

- [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L46059)

  **Call shape [`ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L46059):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_stop_time_in_milliseconds(input_pGroup input_absoluteGlobalTimeInMilliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3577a9e659da4cd9).

- [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46043)

  **Call shape [`ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46043):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_stop_time_in_pcm_frames(input_pGroup input_absoluteGlobalTimeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11541)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d2528ee5beacae8).

- [`audio\ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L46160)

  **Call shape [`ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L46160):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_volume(input_pGroup input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11496)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1e8fb5b7ec9730ca).

- [`audio\ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L48093)

  **Call shape [`ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L48093):**

  ```lm2
  audio\miniaudio\ma_sound_group_start(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11494)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_00730a1e4e9b3c35).

- [`audio\ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L48098)

  **Call shape [`ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L48098):**

  ```lm2
  audio\miniaudio\ma_sound_group_stop(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11495)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_235e13a2ef6f3645).

- [`audio\ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48115)

  **Call shape [`ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48115):**

  ```lm2
  audio\miniaudio\ma_sound_group_uninit(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11492)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0c98b2e8aaf1cbe5).

- [`audio\ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L43000)

  **Call shape [`ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L43000):**

  ```lm2
  audio\miniaudio\ma_sound_init_copy(input_pEngine input_pExistingSound input_flags input_pGroup input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11409)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_17a1a7fd6a23dd4a).

- [`audio\ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43014)

  **Call shape [`ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43014):**

  ```lm2
  audio\miniaudio\ma_sound_init_ex(input_pEngine input_pConfig input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11412)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_340f7a27a97bef21).

- [`audio\ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L43244)

  **Call shape [`ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L43244):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_data_source(input_pEngine input_pDataSource input_flags input_pGroup input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11411)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7d2383271bdc8ed7).

- [`audio\ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L42951)

  **Call shape [`ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L42951):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_file(input_pEngine input_pFilePath input_flags input_pGroup input_pDoneFence input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11407)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_785d81b08ec3d4c5).

- [`audio\ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43048)

  **Call shape [`ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43048):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_file_w(input_pEngine input_pFilePath input_flags input_pGroup input_pDoneFence input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11408)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0b344a99e0437abd).

- [`audio\ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37700)

  **Call shape [`ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37700):**

  ```lm2
  audio\miniaudio\ma_sound_is_looping(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11479)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_857aaee5766ba158).

- [`audio\ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L37705)

  **Call shape [`ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L37705):**

  ```lm2
  audio\miniaudio\ma_sound_is_playing(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11475)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5c9347aadb5e9552).

- [`audio\ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L48062)

  **Call shape [`ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L48062):**

  ```lm2
  audio\miniaudio\ma_sound_reset_fade(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11422)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e111abe8111bd111).

- [`audio\ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L48067)

  **Call shape [`ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L48067):**

  ```lm2
  audio\miniaudio\ma_sound_reset_start_time(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11420)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_60a34d31841f2100).

- [`audio\ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L48072)

  **Call shape [`ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L48072):**

  ```lm2
  audio\miniaudio\ma_sound_reset_stop_time(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11421)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a977a74d05601254).

- [`audio\ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L48078)

  Resets fades and scheduled stop time. Does not seek back to the start.

  **Call shape [`ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L48078):**

  ```lm2
  audio\miniaudio\ma_sound_reset_stop_time_and_fade(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11423) · [miniaudio.h:11423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11423)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b302df93784bc851).

- [`audio\ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45726)

  Just a wrapper around ma_data_source_seek_to_pcm_frame().

  **Call shape [`ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45726):**

  ```lm2
  audio\miniaudio\ma_sound_seek_to_pcm_frame(input_pSound input_frameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11481) · [miniaudio.h:11481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11481)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9e2a890a97553c29).

- [`audio\ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L45854)

  Abstraction to ma_sound_seek_to_pcm_frame()

  **Call shape [`ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L45854):**

  ```lm2
  audio\miniaudio\ma_sound_seek_to_second(input_pSound input_seekPointInSeconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11482) · [miniaudio.h:11482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11482)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a719eec9b433701).

- [`audio\ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L45649)

  **Call shape [`ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L45649):**

  ```lm2
  audio\miniaudio\ma_sound_set_end_callback(input_pSound input_callback input_pUserData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11488)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c92edd50a9f6b98c).

- [`audio\ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45893)

  **Call shape [`ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45893):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_in_milliseconds(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11465)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5e427b21b354ff8).

- [`audio\ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45879)

  **Call shape [`ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45879):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_in_pcm_frames(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11464)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b2c8fd1d3c466c69).

- [`audio\ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45926)

  **Call shape [`ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45926):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_start_in_milliseconds(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds input_absoluteGlobalTimeInMilliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11467)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b1f5cd3c0da002b0).

- [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45910)

  **Call shape [`ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45910):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_start_in_pcm_frames(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInFrames input_absoluteGlobalTimeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11466)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e143d072d8cef7d4).

- [`audio\ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45613)

  **Call shape [`ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45613):**

  ```lm2
  audio\miniaudio\ma_sound_set_looping(input_pSound input_isLooping)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3db215562ed33b30).

- [`audio\ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L45782)

  **Call shape [`ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L45782):**

  ```lm2
  audio\miniaudio\ma_sound_set_max_distance(input_pSound input_maxDistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11456)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb24583df8506cdd).

- [`audio\ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L45792)

  **Call shape [`ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L45792):**

  ```lm2
  audio\miniaudio\ma_sound_set_max_gain(input_pSound input_maxGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11452)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d3e8ec4762a0968).

- [`audio\ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L45802)

  **Call shape [`ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L45802):**

  ```lm2
  audio\miniaudio\ma_sound_set_min_distance(input_pSound input_minDistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11454)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7ef6d6020cdf2c68).

- [`audio\ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L45812)

  **Call shape [`ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L45812):**

  ```lm2
  audio\miniaudio\ma_sound_set_min_gain(input_pSound input_minGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11450)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a99e860ff2cec42c).

- [`audio\ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L45832)

  **Call shape [`ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L45832):**

  ```lm2
  audio\miniaudio\ma_sound_set_pitch(input_pSound input_pitch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11430)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_643f3520eb4d397b).

- [`audio\ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L45842)

  **Call shape [`ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L45842):**

  ```lm2
  audio\miniaudio\ma_sound_set_rolloff(input_pSound input_rolloff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11448)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a2754d3601a1a6c).

- [`audio\ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45687)

  **Call shape [`ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45687):**

  ```lm2
  audio\miniaudio\ma_sound_set_start_time_in_milliseconds(input_pSound input_absoluteGlobalTimeInMilliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11470)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_56c67843b41b78e8).

- [`audio\ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45671)

  **Call shape [`ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45671):**

  ```lm2
  audio\miniaudio\ma_sound_set_start_time_in_pcm_frames(input_pSound input_absoluteGlobalTimeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11469)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1951485dca614afd).

- [`audio\ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45693)

  **Call shape [`ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45693):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_in_milliseconds(input_pSound input_absoluteGlobalTimeInMilliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11472)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f22318cf42184032).

- [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45677)

  **Call shape [`ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45677):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_in_pcm_frames(input_pSound input_absoluteGlobalTimeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_de63e0e4c01caa91).

- [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45751)

  **Call shape [`ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45751):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_with_fade_in_milliseconds(input_pSound input_stopAbsoluteGlobalTimeInMilliseconds input_fadeLengthInMilliseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11474)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ef54d6e36c41c5bb).

- [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45739)

  **Call shape [`ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45739):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_with_fade_in_pcm_frames(input_pSound input_stopAbsoluteGlobalTimeInFrames input_fadeLengthInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11473)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cc57a9d281f978d8).

- [`audio\ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L45864)

  **Call shape [`ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L45864):**

  ```lm2
  audio\miniaudio\ma_sound_set_volume(input_pSound input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11424)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_773fad982a54748a).

- [`audio\ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L48049)

  **Call shape [`ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L48049):**

  ```lm2
  audio\miniaudio\ma_sound_start(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11416)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_597e0e7cb7da1597).

- [`audio\ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L48054)

  **Call shape [`ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L48054):**

  ```lm2
  audio\miniaudio\ma_sound_stop(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11417)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c5759ee2ec2aba64).

- [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45706)

  Will overwrite any scheduled stop and fade. If you want to restart the sound, first reset it with `ma_sound_reset_stop_time_and_fade()`. There are plans to make this less awkward in the future.

  **Call shape [`ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45706):**

  ```lm2
  audio\miniaudio\ma_sound_stop_with_fade_in_milliseconds(input_pSound input_fadeLengthInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11419) · [miniaudio.h:11419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11419)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_937c0d6f4d967263).

- [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45714)

  Will overwrite any scheduled stop and fade. If you want to restart the sound, first reset it with `ma_sound_reset_stop_time_and_fade()`. There are plans to make this less awkward in the future.

  **Call shape [`ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45714):**

  ```lm2
  audio\miniaudio\ma_sound_stop_with_fade_in_pcm_frames(input_pSound input_fadeLengthInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11418) · [miniaudio.h:11418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11418)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dcf49de8ace13dd3).

- [`audio\ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48083)

  **Call shape [`ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48083):**

  ```lm2
  audio\miniaudio\ma_sound_uninit(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11413)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dffa10a37ea003ce).

<a id="example-capi_148441c4effa8003"></a>
### Call template: `audio\cs_get_channel_count`

Inspect the channel count of a prepared mono PCM source.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_bundles_extra_cute_sound_readonly_cs_audio_source_t_afbe031c11: audio
        return: int
        run:
            return: audio\cs_get_channel_count(audio)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `audio` | A live cs_audio_source_t loaded from a valid mono PCM WAV fixture; it has one channel. |

Conditions of this example:

- Prepare the mono source through the supported loader, retain it for the query and release it with the matching source-free function; no device playback is required.

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2#L59)

Test execution status: `NOT_RUN`.
