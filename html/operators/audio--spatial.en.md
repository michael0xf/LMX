# Spatial audio

Spatial audio — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Spatial processing relates a source's position and direction to the listener. Attenuation, directionality and Doppler settings determine changes in gain and pitch; geometry must use a common coordinate system.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L905) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40077) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-spatial"></a>
## Spatial audio


<a id="family-audio-gain"></a>
### Gain and panning

**Arguments:** `pan_0_to_1` — Music pan: 0 is left, 1 is right, 0.5 is center.

- [`audio\cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1085)

  **Call shape [`cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1085):**

  ```lm2
  audio\cute_sound\cs_set_global_pan(input_pan_0_to_1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sound.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1160)

  Source: [cute_sound.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b76b4c8473298edc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

<a id="family-audio-sound"></a>
### Sounds and sound groups

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `sound` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `pan`, `pan_0_to_1`, `panMode` | miniaudio pan ranges from −1 to 1; cute_sound `pan_0_to_1` from 0 to 1. `panMode` selects the panning method. |

- [`audio\cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L1002)

  **Call shape [`cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L1002):**

  ```lm2
  audio\cute_sound\cs_sound_get_pan(input_sound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sound.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2330)

  Source: [cute_sound.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_2f4fc24a5d806b69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1202)

  **Call shape [`cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1202):**

  ```lm2
  audio\cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sound.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2373)

  Source: [cute_sound.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_af8da3a693df7024).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53237)

  **Call shape [`ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53237):**

  ```lm2
  audio\miniaudio\ma_sound_get_attenuation_model(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79321)

  Source: [miniaudio.h:11445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11445) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b723270316d07cd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46615)

  **Call shape [`ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46615):**

  ```lm2
  audio\miniaudio\ma_sound_get_cone(input_pSound input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79447)

  Source: [miniaudio.h:11459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11459) · [miniaudio.h:79447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79447)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2dbd98a6b6efb0db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53327)

  **Call shape [`ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53327):**

  ```lm2
  audio\miniaudio\ma_sound_get_direction(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79285)

  Source: [miniaudio.h:11441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11441) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cce8a8f37e4ad9a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53173)

  **Call shape [`ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53173):**

  ```lm2
  audio\miniaudio\ma_sound_get_directional_attenuation_factor(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79495)

  Source: [miniaudio.h:11463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11463) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_773bd4c043ec8a60).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53179)

  **Call shape [`ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53179):**

  ```lm2
  audio\miniaudio\ma_sound_get_doppler_factor(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79477)

  Source: [miniaudio.h:11461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11461) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8bb820ff213efbc8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53209)

  **Call shape [`ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53209):**

  ```lm2
  audio\miniaudio\ma_sound_get_pan(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79137)

  Source: [miniaudio.h:11427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11427) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a8196153d797637).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53275)

  **Call shape [`ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53275):**

  ```lm2
  audio\miniaudio\ma_sound_get_pan_mode(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79155)

  Source: [miniaudio.h:11429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11429) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c13395f9df238e47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53339)

  **Call shape [`ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53339):**

  ```lm2
  audio\miniaudio\ma_sound_get_position(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79267)

  Source: [miniaudio.h:11439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11439) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eac624510cc8f760).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53285)

  **Call shape [`ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53285):**

  ```lm2
  audio\miniaudio\ma_sound_get_positioning(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79339)

  Source: [miniaudio.h:11447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11447) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b8f512d7d72f1f7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53345)

  **Call shape [`ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53345):**

  ```lm2
  audio\miniaudio\ma_sound_get_velocity(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79303)

  Source: [miniaudio.h:11443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11443) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a317f64e154886c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53440)

  **Call shape [`ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53440):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_attenuation_model(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80028)

  Source: [miniaudio.h:11517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11517) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d1d89040ffa5c443).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46574)

  **Call shape [`ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46574):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_cone(input_pGroup input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80098)

  Source: [miniaudio.h:11531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11531) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b7286e74803926ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53512)

  **Call shape [`ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53512):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_direction(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80008)

  Source: [miniaudio.h:11513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11513) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0d2a58729ef9e703).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53376)

  **Call shape [`ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53376):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_directional_attenuation_factor(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80118)

  Source: [miniaudio.h:11535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11535) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc5e3c2ebb0b7143).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53382)

  **Call shape [`ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53382):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_doppler_factor(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80108)

  Source: [miniaudio.h:11533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11533) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_02e8ca186de5bda6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53412)

  **Call shape [`ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53412):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pan(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79938)

  Source: [miniaudio.h:11499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11499) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5101d57d7e7e528).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53466)

  **Call shape [`ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53466):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pan_mode(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79948)

  Source: [miniaudio.h:11501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11501) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_708d54b40d5af4a8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53524)

  **Call shape [`ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53524):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_position(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79998)

  Source: [miniaudio.h:11511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11511) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d7fd477cf8f010b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53476)

  **Call shape [`ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53476):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_positioning(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80038)

  Source: [miniaudio.h:11519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11519) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_94971a97c24b60da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53530)

  **Call shape [`ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53530):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_velocity(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80018)

  Source: [miniaudio.h:11515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11515) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b6accbaee33bc6c2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53456)

  **Call shape [`ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53456):**

  ```lm2
  audio\miniaudio\ma_sound_group_is_spatialization_enabled(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79968)

  Source: [miniaudio.h:11505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11505) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a342486f47f8cf7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51379)

  **Call shape [`ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51379):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_attenuation_model(input_pGroup input_attenuationModel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80023)

  Source: [miniaudio.h:11516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11516) · [miniaudio.h:80023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L80023)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5d0b1bd8b274d343).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51303)

  **Call shape [`ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51303):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_cone(input_pGroup input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80093)

  Source: [miniaudio.h:11530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11530) · [miniaudio.h:80093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L80093)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bf20cb0f0c0b5225).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51318)

  **Call shape [`ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51318):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_direction(input_pGroup input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80003)

  Source: [miniaudio.h:11512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11512) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_23ebaf1ae4af310b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51188)

  **Call shape [`ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51188):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_directional_attenuation_factor(input_pGroup input_directionalAttenuationFactor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80113)

  Source: [miniaudio.h:11534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11534) · [miniaudio.h:80113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L80113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_388edd3173991910).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51199)

  **Call shape [`ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51199):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_doppler_factor(input_pGroup input_dopplerFactor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80103)

  Source: [miniaudio.h:11532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11532) · [miniaudio.h:80103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L80103)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2e4762f250a482a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51254)

  **Call shape [`ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51254):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pan(input_pGroup input_pan)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79933)

  Source: [miniaudio.h:11498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11498) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1065500386bffa2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51403)

  **Call shape [`ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51403):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pan_mode(input_pGroup input_panMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79943)

  Source: [miniaudio.h:11500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11500) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d4601eb5b39e4a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51327)

  **Call shape [`ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51327):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_position(input_pGroup input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79993)

  Source: [miniaudio.h:11510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11510) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2d7f3b06a31fc7ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51415)

  **Call shape [`ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51415):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_positioning(input_pGroup input_positioning)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80033)

  Source: [miniaudio.h:11518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11518) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a7751fc2b8e1c70).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51391)

  **Call shape [`ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51391):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_spatialization_enabled(input_pGroup input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79963)

  Source: [miniaudio.h:11504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11504) · [miniaudio.h:79963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79963)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_588ceea65b0b2bcf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51336)

  **Call shape [`ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51336):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_velocity(input_pGroup input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:80013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80013)

  Source: [miniaudio.h:11514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11514) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_774d7582612229dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53265)

  **Call shape [`ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53265):**

  ```lm2
  audio\miniaudio\ma_sound_is_spatialization_enabled(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79195)

  Source: [miniaudio.h:11433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11433) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3b005d9caf0a53f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51476)

  **Call shape [`ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51476):**

  ```lm2
  audio\miniaudio\ma_sound_set_attenuation_model(input_pSound input_attenuationModel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79312)

  Source: [miniaudio.h:11444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11444) · [miniaudio.h:79312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79312)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4502218039b860c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51077)

  **Call shape [`ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51077):**

  ```lm2
  audio\miniaudio\ma_sound_set_cone(input_pSound input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79438)

  Source: [miniaudio.h:11458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11458) · [miniaudio.h:79438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79438)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f83cd270cf52b45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51092)

  **Call shape [`ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51092):**

  ```lm2
  audio\miniaudio\ma_sound_set_direction(input_pSound input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79276)

  Source: [miniaudio.h:11440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11440) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1154da2a655f6808).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50949)

  **Call shape [`ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50949):**

  ```lm2
  audio\miniaudio\ma_sound_set_directional_attenuation_factor(input_pSound input_directionalAttenuationFactor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79486)

  Source: [miniaudio.h:11462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11462) · [miniaudio.h:79486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79486)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_93a493f9b20454fd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50960)

  **Call shape [`ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50960):**

  ```lm2
  audio\miniaudio\ma_sound_set_doppler_factor(input_pSound input_dopplerFactor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79468)

  Source: [miniaudio.h:11460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11460) · [miniaudio.h:79468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79468)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d7ce3c6958b31c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51015)

  **Call shape [`ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51015):**

  ```lm2
  audio\miniaudio\ma_sound_set_pan(input_pSound input_pan)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79128)

  Source: [miniaudio.h:11426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11426) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_17dc83d346219229).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51511)

  **Call shape [`ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51511):**

  ```lm2
  audio\miniaudio\ma_sound_set_pan_mode(input_pSound input_panMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79146)

  Source: [miniaudio.h:11428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11428) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6e6abc972df15d1d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51101)

  **Call shape [`ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51101):**

  ```lm2
  audio\miniaudio\ma_sound_set_position(input_pSound input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79258)

  Source: [miniaudio.h:11438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11438) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c85ede509dfa6dec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51523)

  **Call shape [`ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51523):**

  ```lm2
  audio\miniaudio\ma_sound_set_positioning(input_pSound input_positioning)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79330)

  Source: [miniaudio.h:11446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11446) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3d7d378a8247cc7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51488)

  **Call shape [`ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51488):**

  ```lm2
  audio\miniaudio\ma_sound_set_spatialization_enabled(input_pSound input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79186)

  Source: [miniaudio.h:11432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11432) · [miniaudio.h:79186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79186)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2e33e4b2a6b8b26e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51110)

  **Call shape [`ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51110):**

  ```lm2
  audio\miniaudio\ma_sound_set_velocity(input_pSound input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79294)

  Source: [miniaudio.h:11442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11442) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9147518248c54499).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-channels"></a>
### Channels and channel maps

| Arguments | Meaning and use |
| --- | --- |
| `pPanner`, `pConfig` | Panner state and settings. |
| `pan`, `mode` | Pan from −1 (left) to 1 (right), and panning mode. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channels` | PCM buffers, frame count and channel count. |
| `pChannelMap`, `channelPosition`, `channel`, `pChannelIndex` | Channel map, sought position/index and destination for the resulting index. |

- [`audio\ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L44158)

  Helper for determining whether or not a channel is present in the given channel map.

  **Call shape [`ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L44158):**

  ```lm2
  audio\miniaudio\ma_channel_map_contains_channel_position(input_channels input_pChannelMap input_channelPosition)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58104)

  Source: [miniaudio.h:5782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5782) · [miniaudio.h:5787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5787)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2fec6b1672d9413).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L44176)

  Find a channel position in the given channel map. Returns MA_TRUE if the channel is found; MA_FALSE otherwise. The index of the channel is output to `pChannelIndex`.

  **Call shape [`ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L44176):**

  ```lm2
  audio\miniaudio\ma_channel_map_find_channel_position(input_channels input_pChannelMap input_channelPosition input_pChannelIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58109)

  Source: [miniaudio.h:5789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5789) · [miniaudio.h:5795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5795)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d8b74270b8b015f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L41414)

  Retrieves a human readable version of a channel position.

  **Call shape [`ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L41414):**

  ```lm2
  audio\miniaudio\ma_channel_position_to_string(input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:58169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58169)

  Source: [miniaudio.h:5806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5806) · [miniaudio.h:5809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5809)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f1541dc58a1e028).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43396)

  **Call shape [`ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43396):**

  ```lm2
  audio\miniaudio\ma_panner_config_init(input_format input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51277)

  Source: [miniaudio.h:5090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5090) · [miniaudio.h:51277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L51277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2d142388f417499).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L53035)

  **Call shape [`ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L53035):**

  ```lm2
  audio\miniaudio\ma_panner_get_mode(input_pPanner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51455)

  Source: [miniaudio.h:5104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5104) · [miniaudio.h:5088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5088)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_acd4e269377cdfb9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53025)

  **Call shape [`ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53025):**

  ```lm2
  audio\miniaudio\ma_panner_get_pan(input_pPanner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51473)

  Source: [miniaudio.h:5106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5106) · [miniaudio.h:5088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5088)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_079d39a3ad42c0ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L46343)

  **Call shape [`ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L46343):**

  ```lm2
  audio\miniaudio\ma_panner_init(input_pConfig input_pPanner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51291)

  Source: [miniaudio.h:5101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5101) · [miniaudio.h:5088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5088)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5c1125d7f9bf738f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49804)

  **Call shape [`ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49804):**

  ```lm2
  audio\miniaudio\ma_panner_process_pcm_frames(input_pPanner input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51420)

  Source: [miniaudio.h:5102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5102) · [miniaudio.h:51420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L51420)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_39a00eaaa2cccfbf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L49787)

  **Call shape [`ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L49787):**

  ```lm2
  audio\miniaudio\ma_panner_set_mode(input_pPanner input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51446)

  Source: [miniaudio.h:5103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5103) · [miniaudio.h:51446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L51446)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab568f8c76eaac53).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L49775)

  **Call shape [`ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L49775):**

  ```lm2
  audio\miniaudio\ma_panner_set_pan(input_pPanner input_pan)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51464)

  Source: [miniaudio.h:5105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5105) · [miniaudio.h:5088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5088)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8203ea9afe1772c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-engine"></a>
### Engine

| Arguments | Meaning and use |
| --- | --- |
| `pEngine`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |

- [`audio\ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L45322)

  **Call shape [`ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L45322):**

  ```lm2
  audio\miniaudio\ma_engine_find_closest_listener(input_pEngine input_absolutePosX input_absolutePosY input_absolutePosZ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78364)

  Source: [miniaudio.h:11387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11387) · [miniaudio.h:78364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78364)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ae33d21dcffebe79).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L52793)

  **Call shape [`ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L52793):**

  ```lm2
  audio\miniaudio\ma_engine_get_listener_count(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78355)

  Source: [miniaudio.h:11386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11386) · [miniaudio.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d741bd2febb61f89).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L45386)

  **Call shape [`ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L45386):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_cone(input_pEngine input_listenerIndex input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78452)

  Source: [miniaudio.h:11395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11395) · [miniaudio.h:78452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78452)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6cb0db50a8ac2bfa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L45347)

  **Call shape [`ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L45347):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_direction(input_pEngine input_listenerIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78416)

  Source: [miniaudio.h:11391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11391) · [miniaudio.h:78416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78416)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_97c6572ac724f9c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L45354)

  **Call shape [`ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L45354):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_position(input_pEngine input_listenerIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78398)

  Source: [miniaudio.h:11389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11389) · [miniaudio.h:78398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78398)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_314be0b86efa28b8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45361)

  **Call shape [`ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45361):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_velocity(input_pEngine input_listenerIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78434)

  Source: [miniaudio.h:11393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11393) · [miniaudio.h:78434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78434)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a78994b87f7ae6c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45368)

  **Call shape [`ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45368):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_world_up(input_pEngine input_listenerIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78482)

  Source: [miniaudio.h:11397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11397) · [miniaudio.h:78482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78482)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4accfe915e0cc20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45335)

  **Call shape [`ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45335):**

  ```lm2
  audio\miniaudio\ma_engine_listener_is_enabled(input_pEngine input_listenerIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78500)

  Source: [miniaudio.h:11399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11399) · [miniaudio.h:78500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78500)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f45c476a014b171f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48191)

  **Call shape [`ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48191):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_cone(input_pEngine input_listenerIndex input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78443)

  Source: [miniaudio.h:11394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11394) · [miniaudio.h:78443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78443)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8abf044abf7869d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48208)

  **Call shape [`ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48208):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_direction(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78407)

  Source: [miniaudio.h:11390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11390) · [miniaudio.h:78407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78407)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_775d2ce4a74578c9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48252)

  **Call shape [`ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48252):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_enabled(input_pEngine input_listenerIndex input_isEnabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78491)

  Source: [miniaudio.h:11398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11398) · [miniaudio.h:78491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78491)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8a5f4fa8d5e4211a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48218)

  **Call shape [`ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48218):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_position(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78389)

  Source: [miniaudio.h:11388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11388) · [miniaudio.h:78389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78389)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_baf56f70438259d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48228)

  **Call shape [`ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48228):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_velocity(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78425)

  Source: [miniaudio.h:11392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11392) · [miniaudio.h:78425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78425)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe8667a9570c1ab3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L48238)

  **Call shape [`ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L48238):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_world_up(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78473)

  Source: [miniaudio.h:11396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11396) · [miniaudio.h:78473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L78473)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8193eb0187d0f63a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-listener"></a>
### Listener

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `pListener`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `channelsOut` | Spatial-processing input/output, PCM-frame count and channels on each side. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53333)

  **Call shape [`ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53333):**

  ```lm2
  audio\miniaudio\ma_sound_get_direction_to_listener(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79239)

  Source: [miniaudio.h:11437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11437) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2ca73dbab0fde1b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53295)

  **Call shape [`ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53295):**

  ```lm2
  audio\miniaudio\ma_sound_get_listener_index(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79222)

  Source: [miniaudio.h:11436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11436) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a91d943b2c7e83d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53301)

  **Call shape [`ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53301):**

  ```lm2
  audio\miniaudio\ma_sound_get_pinned_listener_index(input_pSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79213)

  Source: [miniaudio.h:11435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11435) · [miniaudio.h:11257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11257)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd8890ac99efa8ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53518)

  **Call shape [`ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53518):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_direction_to_listener(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79988)

  Source: [miniaudio.h:11509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11509) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a1749ab15da54f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53486)

  **Call shape [`ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53486):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_listener_index(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79983)

  Source: [miniaudio.h:11508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11508) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0f1836066f14654).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53492)

  **Call shape [`ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53492):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pinned_listener_index(input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79978)

  Source: [miniaudio.h:11507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11507) · [miniaudio.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6948b25c30b56578).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51427)

  **Call shape [`ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51427):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pinned_listener_index(input_pGroup input_listenerIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79973)

  Source: [miniaudio.h:11506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11506) · [miniaudio.h:79973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79973)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a9643dde75c98162).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51550)

  **Call shape [`ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51550):**

  ```lm2
  audio\miniaudio\ma_sound_set_pinned_listener_index(input_pSound input_listenerIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79204)

  Source: [miniaudio.h:11434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11434) · [miniaudio.h:79204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L79204)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_df7628aaff151465).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42962)

  **Call shape [`ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42962):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_config_init(input_channelsOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51945)

  Source: [miniaudio.h:5185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5185) · [miniaudio.h:51945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L51945)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78365e9d774232a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L54614)

  **Call shape [`ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L54614):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_channel_map(input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52100)

  Source: [miniaudio.h:5205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5205) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e10b865fbace0e57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46769)

  **Call shape [`ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46769):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_cone(input_pListener input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52120)

  Source: [miniaudio.h:5207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5207) · [miniaudio.h:52120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52120)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4901168c56cec579).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53676)

  **Call shape [`ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53676):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_direction(input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52166)

  Source: [miniaudio.h:5211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5211) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3b534c02af444b57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46753)

  **Call shape [`ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46753):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:51993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51993)

  Source: [miniaudio.h:5201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5201) · [miniaudio.h:5183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5183)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ab380350d17bf52).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53682)

  **Call shape [`ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53682):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_position(input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52148)

  Source: [miniaudio.h:5209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5209) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_86f1f8d504d0a7b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L53656)

  **Call shape [`ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L53656):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_speed_of_sound(input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52202)

  Source: [miniaudio.h:5215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5215) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aa430bef239d0bab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53688)

  **Call shape [`ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53688):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_velocity(input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52184)

  Source: [miniaudio.h:5213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5213) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b5fe9a3c308ea332).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L53694)

  **Call shape [`ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L53694):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_world_up(input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52220)

  Source: [miniaudio.h:5217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5217) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bd376b9afb7c9343).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L46740)

  **Call shape [`ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L46740):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_init(input_pConfig input_pAllocationCallbacks input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52059)

  Source: [miniaudio.h:5203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5203) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_158170ec807aceec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46723)

  **Call shape [`ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46723):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_init_preallocated(input_pConfig input_pHeap input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52014)

  Source: [miniaudio.h:5202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5202) · [miniaudio.h:5183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5183)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a8540b12fcf7d285).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53666)

  **Call shape [`ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53666):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_is_enabled(input_pListener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52238)

  Source: [miniaudio.h:5219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5219) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67e33591feeab95e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51817)

  **Call shape [`ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51817):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_cone(input_pListener input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52109)

  Source: [miniaudio.h:5206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5206) · [miniaudio.h:52109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52109)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1628cb8c6c563102).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51832)

  **Call shape [`ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51832):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_direction(input_pListener input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52157)

  Source: [miniaudio.h:5210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5210) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b27093219e747017).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51871)

  **Call shape [`ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51871):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_enabled(input_pListener input_isEnabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52229)

  Source: [miniaudio.h:5218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5218) · [miniaudio.h:52229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52229)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c68039c7186015b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51841)

  **Call shape [`ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51841):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_position(input_pListener input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52139)

  Source: [miniaudio.h:5208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5208) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4aaef29ef8c5ba8b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L51801)

  **Call shape [`ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L51801):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_speed_of_sound(input_pListener input_speedOfSound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52193)

  Source: [miniaudio.h:5214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5214) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_735dc062050d17cc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51850)

  **Call shape [`ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51850):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_velocity(input_pListener input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52175)

  Source: [miniaudio.h:5212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5212) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e276859a4c8f0ccc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L51859)

  **Call shape [`ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L51859):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_world_up(input_pListener input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52211)

  Source: [miniaudio.h:5216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5216) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9474cf2393becd86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51884)

  **Call shape [`ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51884):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_uninit(input_pListener input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52089)

  Source: [miniaudio.h:5204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5204) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a1880f9cecc3f73).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-spatial"></a>
### Position and spatial processing

| Arguments | Meaning and use |
| --- | --- |
| `pListener`, `pSpatializer` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channelsIn`, `channelsOut` | Spatial-processing input/output, PCM-frame count and channels on each side. |
| `pRelativePos`, `pRelativeDir`, `pVolume` | `pRelativePos`/`pRelativeDir` receive listener-relative position/direction; `pVolume` receives current master gain. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42953)

  **Call shape [`ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42953):**

  ```lm2
  audio\miniaudio\ma_spatializer_config_init(input_channelsIn input_channelsOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52250)

  Source: [miniaudio.h:5244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5244) · [miniaudio.h:52250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52250)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e8632896e86651b9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53597)

  **Call shape [`ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53597):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_attenuation_model(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52885)

  Source: [miniaudio.h:5289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5289) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_82e1220098553ced).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46815)

  **Call shape [`ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46815):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_cone(input_pSpatializer input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53013)

  Source: [miniaudio.h:5303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5303) · [miniaudio.h:53013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L53013)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_42e42171b9d81275).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53633)

  **Call shape [`ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53633):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_direction(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53095)

  Source: [miniaudio.h:5311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5311) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea7a5598c2636019).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53551)

  **Call shape [`ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53551):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_directional_attenuation_factor(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53059)

  Source: [miniaudio.h:5307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5307) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f7680dc46890c3bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53557)

  **Call shape [`ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53557):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_doppler_factor(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53041)

  Source: [miniaudio.h:5305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5305) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_68463ec0b9f10c57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46707)

  **Call shape [`ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46707):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52352)

  Source: [miniaudio.h:5279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5279) · [miniaudio.h:5242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5242)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9d51b47c6d6f568).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L53617)

  **Call shape [`ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L53617):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_input_channels(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52858)

  Source: [miniaudio.h:5286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5286) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e6fe9642584220d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L46799)

  **Call shape [`ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L46799):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_master_volume(input_pSpatializer input_pVolume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52849)

  Source: [miniaudio.h:5285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5285) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a1dfde1e6d7ab78e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53563)

  **Call shape [`ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53563):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_max_distance(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52993)

  Source: [miniaudio.h:5301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5301) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9c8b96516f57451).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53569)

  **Call shape [`ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53569):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_max_gain(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52957)

  Source: [miniaudio.h:5297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5297) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_71747e08d7747322).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53575)

  **Call shape [`ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53575):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_min_distance(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52975)

  Source: [miniaudio.h:5299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5299) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_192fc6c2bb762317).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53581)

  **Call shape [`ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53581):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_min_gain(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52939)

  Source: [miniaudio.h:5295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5295) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fac289ca702cb28a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L53623)

  **Call shape [`ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L53623):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_output_channels(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52867)

  Source: [miniaudio.h:5287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5287) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_358e3ed249959666).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53639)

  **Call shape [`ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53639):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_position(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53077)

  Source: [miniaudio.h:5309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5309) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e95ef7544289afcd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53607)

  **Call shape [`ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53607):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_positioning(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52903)

  Source: [miniaudio.h:5291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5291) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2f366b600d790563).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L46786)

  **Call shape [`ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L46786):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_relative_position_and_direction(input_pSpatializer input_pListener input_pRelativePos input_pRelativeDir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53122)

  Source: [miniaudio.h:5314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5314) · [miniaudio.h:5199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09a4343e6e7fa083).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53587)

  **Call shape [`ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53587):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_rolloff(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52921)

  Source: [miniaudio.h:5293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5293) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_69d4e13c583315b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53645)

  **Call shape [`ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53645):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_velocity(input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53113)

  Source: [miniaudio.h:5313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5313) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6e95a2e5b73334fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L46694)

  **Call shape [`ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L46694):**

  ```lm2
  audio\miniaudio\ma_spatializer_init(input_pConfig input_pAllocationCallbacks input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52446)

  Source: [miniaudio.h:5281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5281) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c73b84bb907b2a3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46677)

  **Call shape [`ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46677):**

  ```lm2
  audio\miniaudio\ma_spatializer_init_preallocated(input_pConfig input_pHeap input_pSpatializer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52374)

  Source: [miniaudio.h:5280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5280) · [miniaudio.h:5242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5242)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c87aa88681bf0848).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51941)

  **Call shape [`ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51941):**

  ```lm2
  audio\miniaudio\ma_spatializer_process_pcm_frames(input_pSpatializer input_pListener input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52534)

  Source: [miniaudio.h:5283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5283) · [miniaudio.h:52534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52534)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b91a456fe125378).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51896)

  **Call shape [`ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51896):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_attenuation_model(input_pSpatializer input_attenuationModel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52876)

  Source: [miniaudio.h:5288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5288) · [miniaudio.h:52876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52876)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7a554a67d51ccb2b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51756)

  **Call shape [`ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51756):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_cone(input_pSpatializer input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53002)

  Source: [miniaudio.h:5302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5302) · [miniaudio.h:53002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L53002)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e295d892de072637).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51771)

  **Call shape [`ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51771):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_direction(input_pSpatializer input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53086)

  Source: [miniaudio.h:5310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5310) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_606de4b19c90b35a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51662)

  **Call shape [`ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51662):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_directional_attenuation_factor(input_pSpatializer input_directionalAttenuationFactor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53050)

  Source: [miniaudio.h:5306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5306) · [miniaudio.h:53050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L53050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_775ec5c62b2923e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51673)

  **Call shape [`ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51673):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_doppler_factor(input_pSpatializer input_dopplerFactor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53032)

  Source: [miniaudio.h:5304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5304) · [miniaudio.h:53032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L53032)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_888f654ae1ef9818).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51740)

  **Call shape [`ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51740):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_master_volume(input_pSpatializer input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52840)

  Source: [miniaudio.h:5284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5284) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5a0c7284301dab4e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51684)

  **Call shape [`ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51684):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_max_distance(input_pSpatializer input_maxDistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52984)

  Source: [miniaudio.h:5300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5300) · [miniaudio.h:52984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52984)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ecfbe209202cea1b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51695)

  **Call shape [`ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51695):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_max_gain(input_pSpatializer input_maxGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52948)

  Source: [miniaudio.h:5296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5296) · [miniaudio.h:52948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52948)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_84f3f9c0f04c2c28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51706)

  **Call shape [`ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51706):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_min_distance(input_pSpatializer input_minDistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52966)

  Source: [miniaudio.h:5298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5298) · [miniaudio.h:52966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52966)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b9afce00dc5df06).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51717)

  **Call shape [`ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51717):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_min_gain(input_pSpatializer input_minGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52930)

  Source: [miniaudio.h:5294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5294) · [miniaudio.h:52930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L52930)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ae8d46e9ffdecd32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51780)

  **Call shape [`ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51780):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_position(input_pSpatializer input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53068)

  Source: [miniaudio.h:5308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5308) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_001e7b913ab0ac2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51908)

  **Call shape [`ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51908):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_positioning(input_pSpatializer input_positioning)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52894)

  Source: [miniaudio.h:5290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5290) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77d6b4c5bb2e7c4f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51728)

  **Call shape [`ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51728):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_rolloff(input_pSpatializer input_rolloff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52912)

  Source: [miniaudio.h:5292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5292) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f1994acc51bdcbba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51789)

  **Call shape [`ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51789):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_velocity(input_pSpatializer input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:53104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53104)

  Source: [miniaudio.h:5312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5312) · [miniaudio.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5277)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2288b7ede4691ce0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51921)

  **Call shape [`ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51921):**

  ```lm2
  audio\miniaudio\ma_spatializer_uninit(input_pSpatializer input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:52477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52477)

  Source: [miniaudio.h:5282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5282) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e7b51af7f515e623).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
