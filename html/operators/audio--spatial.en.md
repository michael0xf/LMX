# Spatial audio

Spatial audio — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Spatial processing relates a source's position and direction to the listener. Attenuation, directionality and Doppler settings determine changes in gain and pitch; geometry must use a common coordinate system.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L905) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40270) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-spatial"></a>
## Spatial audio


<a id="family-audio-gain"></a>
### Gain and panning

**Arguments:** `pan_0_to_1` — Music pan: 0 is left, 1 is right, 0.5 is center.

- [`audio\cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1083)

  **Call shape [`cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1083):**

  ```lm2
  audio\cute_sound\cs_set_global_pan(input_pan_0_to_1)
  ```

  <a id="worked-capi_b76b4c8473298edc"></a>
  **LMX example · `cs_set_global_pan`**

  Place the sound at the centre of the stereo field.

  ```lm2
  float: left := 0.0
  float: right := 1.0
  audio\cute_sound\cs_set_global_pan((left + right) / 2.0)
  ```

  Position 0.5 is halfway between the two extremes.

  **Implementation in header:** [cute_sound.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1160) · [LMX adapter: audio.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1079)

  Source: [cute_sound.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-212) · [LMX adapter: audio.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1079)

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

- [`audio\cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L994)

  **Call shape [`cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L994):**

  ```lm2
  audio\cute_sound\cs_sound_get_pan(input_sound)
  ```

  <a id="worked-capi_2f4fc24a5d806b69"></a>
  **LMX example · `cs_sound_get_pan`**

  Measure how far the result of `cs_sound_get_pan` lies from `reference`.

  ```lm2
  float: observed := audio\cute_sound\cs_sound_get_pan(sound)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [cute_sound.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2330) · [LMX adapter: audio.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-988)

  Source: [cute_sound.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-328) · [LMX adapter: audio.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-988)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_2f4fc24a5d806b69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1203)

  **Call shape [`cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1203):**

  ```lm2
  audio\cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
  ```

  **Implementation in header:** [cute_sound.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2373) · [LMX adapter: audio.lm2:1196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1196)

  Source: [cute_sound.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-333) · [LMX adapter: audio.lm2:1196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1196)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_af8da3a693df7024).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53049)

  **Call shape [`ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53049):**

  ```lm2
  audio\miniaudio\ma_sound_get_attenuation_model(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79321) · [LMX adapter: audio.lm2:53043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53043)

  Source: [miniaudio.h:11445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11445) · [LMX adapter: audio.lm2:53043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53043) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53043)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b723270316d07cd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46054)

  **Call shape [`ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46054):**

  ```lm2
  audio\miniaudio\ma_sound_get_cone(input_pSound input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79447) · [LMX adapter: audio.lm2:46043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46043)

  Source: [miniaudio.h:11459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11459) · [LMX adapter: audio.lm2:46043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46043) · [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79447) · [LMX adapter: audio.lm2:46043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46043)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2dbd98a6b6efb0db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53139)

  **Call shape [`ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53139):**

  ```lm2
  audio\miniaudio\ma_sound_get_direction(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79285) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133)

  Source: [miniaudio.h:11441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11441) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cce8a8f37e4ad9a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L52985)

  **Call shape [`ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L52985):**

  ```lm2
  audio\miniaudio\ma_sound_get_directional_attenuation_factor(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79495) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973)

  Source: [miniaudio.h:11463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11463) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_773bd4c043ec8a60).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L52991)

  **Call shape [`ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L52991):**

  ```lm2
  audio\miniaudio\ma_sound_get_doppler_factor(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79477) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973)

  Source: [miniaudio.h:11461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11461) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8bb820ff213efbc8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53021)

  **Call shape [`ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53021):**

  ```lm2
  audio\miniaudio\ma_sound_get_pan(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79137) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973)

  Source: [miniaudio.h:11427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11427) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:52973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52973)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6a8196153d797637).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53087)

  **Call shape [`ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53087):**

  ```lm2
  audio\miniaudio\ma_sound_get_pan_mode(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79155) · [LMX adapter: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53081)

  Source: [miniaudio.h:11429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11429) · [LMX adapter: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53081) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53081)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c13395f9df238e47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53151)

  **Call shape [`ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53151):**

  ```lm2
  audio\miniaudio\ma_sound_get_position(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79267) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133)

  Source: [miniaudio.h:11439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11439) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eac624510cc8f760).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53097)

  **Call shape [`ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53097):**

  ```lm2
  audio\miniaudio\ma_sound_get_positioning(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79339) · [LMX adapter: audio.lm2:53091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53091)

  Source: [miniaudio.h:11447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11447) · [LMX adapter: audio.lm2:53091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53091) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53091)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b8f512d7d72f1f7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53157)

  **Call shape [`ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53157):**

  ```lm2
  audio\miniaudio\ma_sound_get_velocity(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79303) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133)

  Source: [miniaudio.h:11443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11443) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a317f64e154886c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53252)

  **Call shape [`ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53252):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_attenuation_model(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80028) · [LMX adapter: audio.lm2:53246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53246)

  Source: [miniaudio.h:11517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11517) · [LMX adapter: audio.lm2:53246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53246) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53246)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d1d89040ffa5c443).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46013)

  **Call shape [`ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46013):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_cone(input_pGroup input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:80098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80098) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46002)

  Source: [miniaudio.h:11531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11531) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46002) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46002)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b7286e74803926ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53324)

  **Call shape [`ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53324):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_direction(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80008) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318)

  Source: [miniaudio.h:11513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11513) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0d2a58729ef9e703).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53188)

  **Call shape [`ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53188):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_directional_attenuation_factor(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80118) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  Source: [miniaudio.h:11535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11535) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fc5e3c2ebb0b7143).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53194)

  **Call shape [`ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53194):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_doppler_factor(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80108) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  Source: [miniaudio.h:11533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11533) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_02e8ca186de5bda6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53224)

  **Call shape [`ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53224):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pan(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79938) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  Source: [miniaudio.h:11499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11499) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5101d57d7e7e528).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53278)

  **Call shape [`ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53278):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pan_mode(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79948) · [LMX adapter: audio.lm2:53272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53272)

  Source: [miniaudio.h:11501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11501) · [LMX adapter: audio.lm2:53272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53272) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53272)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_708d54b40d5af4a8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53336)

  **Call shape [`ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53336):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_position(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79998) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318)

  Source: [miniaudio.h:11511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11511) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d7fd477cf8f010b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53288)

  **Call shape [`ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53288):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_positioning(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80038) · [LMX adapter: audio.lm2:53282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53282)

  Source: [miniaudio.h:11519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11519) · [LMX adapter: audio.lm2:53282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53282) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53282)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_94971a97c24b60da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53342)

  **Call shape [`ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53342):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_velocity(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:80018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80018) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318)

  Source: [miniaudio.h:11515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11515) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b6accbaee33bc6c2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53268)

  **Call shape [`ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53268):**

  ```lm2
  audio\miniaudio\ma_sound_group_is_spatialization_enabled(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79968) · [LMX adapter: audio.lm2:53256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53256)

  Source: [miniaudio.h:11505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11505) · [LMX adapter: audio.lm2:53256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53256) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53256)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a342486f47f8cf7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51111)

  **Call shape [`ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51111):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_attenuation_model(input_pGroup input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80023) · [LMX adapter: audio.lm2:51104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51104)

  Source: [miniaudio.h:11516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11516) · [LMX adapter: audio.lm2:51104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51104) · [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80023) · [LMX adapter: audio.lm2:51104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51104)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5d0b1bd8b274d343).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51033)

  **Call shape [`ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51033):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_cone(input_pGroup input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80093) · [LMX adapter: audio.lm2:51022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51022)

  Source: [miniaudio.h:11530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11530) · [LMX adapter: audio.lm2:51022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51022) · [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80093) · [LMX adapter: audio.lm2:51022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51022)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bf20cb0f0c0b5225).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51048)

  **Call shape [`ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51048):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_direction(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:80003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80003) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037)

  Source: [miniaudio.h:11512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11512) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_23ebaf1ae4af310b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50917)

  **Call shape [`ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50917):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_directional_attenuation_factor(input_pGroup input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80113) · [LMX adapter: audio.lm2:50910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50910)

  Source: [miniaudio.h:11534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11534) · [LMX adapter: audio.lm2:50910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50910) · [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80113) · [LMX adapter: audio.lm2:50910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50910)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_388edd3173991910).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50928)

  **Call shape [`ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50928):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_doppler_factor(input_pGroup input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80103) · [LMX adapter: audio.lm2:50921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50921)

  Source: [miniaudio.h:11532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11532) · [LMX adapter: audio.lm2:50921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50921) · [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80103) · [LMX adapter: audio.lm2:50921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50921)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2e4762f250a482a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L50983)

  **Call shape [`ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L50983):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pan(input_pGroup input_pan)
  ```

  **Implementation in header:** [miniaudio.h:79933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79933) · [LMX adapter: audio.lm2:50976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50976)

  Source: [miniaudio.h:11498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11498) · [LMX adapter: audio.lm2:50976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50976) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:50976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50976)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1065500386bffa2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51135)

  **Call shape [`ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51135):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pan_mode(input_pGroup input_panMode)
  ```

  **Implementation in header:** [miniaudio.h:79943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79943) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128)

  Source: [miniaudio.h:11500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11500) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51128)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d4601eb5b39e4a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51057)

  **Call shape [`ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51057):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_position(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79993) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037)

  Source: [miniaudio.h:11510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11510) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2d7f3b06a31fc7ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51148)

  **Call shape [`ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51148):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_positioning(input_pGroup input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:80033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80033) · [LMX adapter: audio.lm2:51140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51140)

  Source: [miniaudio.h:11518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11518) · [LMX adapter: audio.lm2:51140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51140) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51140)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a7751fc2b8e1c70).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51123)

  **Call shape [`ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51123):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_spatialization_enabled(input_pGroup input_enabled)
  ```

  **Implementation in header:** [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79963) · [LMX adapter: audio.lm2:51116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51116)

  Source: [miniaudio.h:11504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11504) · [LMX adapter: audio.lm2:51116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51116) · [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79963) · [LMX adapter: audio.lm2:51116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51116)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_588ceea65b0b2bcf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51066)

  **Call shape [`ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51066):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_velocity(input_pGroup input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:80013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-80013) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037)

  Source: [miniaudio.h:11514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11514) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:51037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51037)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_774d7582612229dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53077)

  **Call shape [`ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53077):**

  ```lm2
  audio\miniaudio\ma_sound_is_spatialization_enabled(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79195) · [LMX adapter: audio.lm2:53053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53053)

  Source: [miniaudio.h:11433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11433) · [LMX adapter: audio.lm2:53053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53053) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53053)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3b005d9caf0a53f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51213)

  **Call shape [`ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51213):**

  ```lm2
  audio\miniaudio\ma_sound_set_attenuation_model(input_pSound input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79312) · [LMX adapter: audio.lm2:51206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51206)

  Source: [miniaudio.h:11444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11444) · [LMX adapter: audio.lm2:51206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51206) · [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79312) · [LMX adapter: audio.lm2:51206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51206)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4502218039b860c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L50800)

  **Call shape [`ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L50800):**

  ```lm2
  audio\miniaudio\ma_sound_set_cone(input_pSound input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79438) · [LMX adapter: audio.lm2:50789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50789)

  Source: [miniaudio.h:11458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11458) · [LMX adapter: audio.lm2:50789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50789) · [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79438) · [LMX adapter: audio.lm2:50789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50789)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f83cd270cf52b45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L50815)

  **Call shape [`ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L50815):**

  ```lm2
  audio\miniaudio\ma_sound_set_direction(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79276) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804)

  Source: [miniaudio.h:11440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11440) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1154da2a655f6808).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50671)

  **Call shape [`ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50671):**

  ```lm2
  audio\miniaudio\ma_sound_set_directional_attenuation_factor(input_pSound input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79486) · [LMX adapter: audio.lm2:50664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50664)

  Source: [miniaudio.h:11462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11462) · [LMX adapter: audio.lm2:50664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50664) · [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79486) · [LMX adapter: audio.lm2:50664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50664)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_93a493f9b20454fd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50682)

  **Call shape [`ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50682):**

  ```lm2
  audio\miniaudio\ma_sound_set_doppler_factor(input_pSound input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79468) · [LMX adapter: audio.lm2:50675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50675)

  Source: [miniaudio.h:11460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11460) · [LMX adapter: audio.lm2:50675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50675) · [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79468) · [LMX adapter: audio.lm2:50675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50675)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d7ce3c6958b31c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L50737)

  **Call shape [`ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L50737):**

  ```lm2
  audio\miniaudio\ma_sound_set_pan(input_pSound input_pan)
  ```

  **Implementation in header:** [miniaudio.h:79128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79128) · [LMX adapter: audio.lm2:50730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50730)

  Source: [miniaudio.h:11426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11426) · [LMX adapter: audio.lm2:50730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50730) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50730)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_17dc83d346219229).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51248)

  **Call shape [`ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51248):**

  ```lm2
  audio\miniaudio\ma_sound_set_pan_mode(input_pSound input_panMode)
  ```

  **Implementation in header:** [miniaudio.h:79146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79146) · [LMX adapter: audio.lm2:51241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51241)

  Source: [miniaudio.h:11428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11428) · [LMX adapter: audio.lm2:51241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51241) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6e6abc972df15d1d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L50824)

  **Call shape [`ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L50824):**

  ```lm2
  audio\miniaudio\ma_sound_set_position(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79258) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804)

  Source: [miniaudio.h:11438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11438) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c85ede509dfa6dec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51261)

  **Call shape [`ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51261):**

  ```lm2
  audio\miniaudio\ma_sound_set_positioning(input_pSound input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:79330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79330) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253)

  Source: [miniaudio.h:11446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11446) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:51253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51253)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3d7d378a8247cc7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51225)

  **Call shape [`ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51225):**

  ```lm2
  audio\miniaudio\ma_sound_set_spatialization_enabled(input_pSound input_enabled)
  ```

  **Implementation in header:** [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79186) · [LMX adapter: audio.lm2:51218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51218)

  Source: [miniaudio.h:11432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11432) · [LMX adapter: audio.lm2:51218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51218) · [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79186) · [LMX adapter: audio.lm2:51218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51218)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2e33e4b2a6b8b26e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50833)

  **Call shape [`ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50833):**

  ```lm2
  audio\miniaudio\ma_sound_set_velocity(input_pSound input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:79294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79294) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804)

  Source: [miniaudio.h:11442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11442) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:50804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50804)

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

- [`audio\ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43370)

  Helper for determining whether or not a channel is present in the given channel map.

  **Call shape [`ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43370):**

  ```lm2
  audio\miniaudio\ma_channel_map_contains_channel_position(input_channels input_pChannelMap input_channelPosition)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The channel map buffer must have a capacity of at least `channels`.

  </details>

  **Implementation in header:** [miniaudio.h:58104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58104) · [LMX adapter: audio.lm2:43359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43359)

  Source: [miniaudio.h:5782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5782) · [LMX adapter: audio.lm2:43359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43359) · [miniaudio.h:5787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5787) · [LMX adapter: audio.lm2:43359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43359)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2fec6b1672d9413).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43389)

  Find a channel position in the given channel map. Returns MA_TRUE if the channel is found; MA_FALSE otherwise. The index of the channel is output to `pChannelIndex`.

  **Call shape [`ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43389):**

  ```lm2
  audio\miniaudio\ma_channel_map_find_channel_position(input_channels input_pChannelMap input_channelPosition input_pChannelIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The channel map buffer must have a capacity of at least `channels`.

  </details>

  **Implementation in header:** [miniaudio.h:58109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58109) · [LMX adapter: audio.lm2:43375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43375)

  Source: [miniaudio.h:5789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5789) · [LMX adapter: audio.lm2:43375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43375) · [miniaudio.h:5795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5795) · [LMX adapter: audio.lm2:43375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43375)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d8b74270b8b015f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L40537)

  Retrieves a human readable version of a channel position.

  **Call shape [`ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L40537):**

  ```lm2
  audio\miniaudio\ma_channel_position_to_string(input_channel)
  ```

  <a id="worked-capi_4f1541dc58a1e028"></a>
  **LMX example · `ma_channel_position_to_string`**

  Label the front left speaker. The miniaudio channel enumeration assigns it value 2.

  ```lm2
  ChannelName:
      return: const: @char
      run:
          audio\miniaudio\ma_channel: channel := 2
          return: audio\miniaudio\ma_channel_position_to_string(channel)
  ```

  The result is CHANNEL_FRONT_LEFT, the speaker’s position label.

  **Implementation in header:** [miniaudio.h:58169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-58169) · [LMX adapter: audio.lm2:40531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40531)

  Source: [miniaudio.h:5806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5806) · [LMX adapter: audio.lm2:40531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40531) · [miniaudio.h:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5809) · [LMX adapter: audio.lm2:40531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40531)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4f1541dc58a1e028).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42585)

  **Call shape [`ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42585):**

  ```lm2
  audio\miniaudio\ma_panner_config_init(input_format input_channels)
  ```

  **Implementation in header:** [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51277) · [LMX adapter: audio.lm2:42578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42578)

  Source: [miniaudio.h:5090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5090) · [LMX adapter: audio.lm2:42578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42578) · [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51277) · [LMX adapter: audio.lm2:42578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42578)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a2d142388f417499).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L52846)

  **Call shape [`ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L52846):**

  ```lm2
  audio\miniaudio\ma_panner_get_mode(input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51455) · [LMX adapter: audio.lm2:52840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52840)

  Source: [miniaudio.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5104) · [LMX adapter: audio.lm2:52840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52840) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:52840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52840)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_acd4e269377cdfb9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L52836)

  **Call shape [`ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L52836):**

  ```lm2
  audio\miniaudio\ma_panner_get_pan(input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51473) · [LMX adapter: audio.lm2:52830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52830)

  Source: [miniaudio.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5106) · [LMX adapter: audio.lm2:52830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52830) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:52830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52830)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_079d39a3ad42c0ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L45757)

  **Call shape [`ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L45757):**

  ```lm2
  audio\miniaudio\ma_panner_init(input_pConfig input_pPanner)
  ```

  **Implementation in header:** [miniaudio.h:51291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51291) · [LMX adapter: audio.lm2:45748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45748)

  Source: [miniaudio.h:5101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5101) · [LMX adapter: audio.lm2:45748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45748) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:45748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45748)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5c1125d7f9bf738f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49472)

  **Call shape [`ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49472):**

  ```lm2
  audio\miniaudio\ma_panner_process_pcm_frames(input_pPanner input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51420) · [LMX adapter: audio.lm2:49458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49458)

  Source: [miniaudio.h:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5102) · [LMX adapter: audio.lm2:49458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49458) · [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51420) · [LMX adapter: audio.lm2:49458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49458)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_39a00eaaa2cccfbf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L49453)

  **Call shape [`ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L49453):**

  ```lm2
  audio\miniaudio\ma_panner_set_mode(input_pPanner input_mode)
  ```

  **Implementation in header:** [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51446) · [LMX adapter: audio.lm2:49446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49446)

  Source: [miniaudio.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5103) · [LMX adapter: audio.lm2:49446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49446) · [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51446) · [LMX adapter: audio.lm2:49446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49446)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ab568f8c76eaac53).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L49441)

  **Call shape [`ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L49441):**

  ```lm2
  audio\miniaudio\ma_panner_set_pan(input_pPanner input_pan)
  ```

  **Implementation in header:** [miniaudio.h:51464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51464) · [LMX adapter: audio.lm2:49434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49434)

  Source: [miniaudio.h:5105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5105) · [LMX adapter: audio.lm2:49434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49434) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5088) · [LMX adapter: audio.lm2:49434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49434)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8203ea9afe1772c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-engine"></a>
### Engine

| Arguments | Meaning and use |
| --- | --- |
| `pEngine`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |

- [`audio\ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L44633)

  **Call shape [`ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L44633):**

  ```lm2
  audio\miniaudio\ma_engine_find_closest_listener(input_pEngine input_absolutePosX input_absolutePosY input_absolutePosZ)
  ```

  **Implementation in header:** [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78364) · [LMX adapter: audio.lm2:44621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44621)

  Source: [miniaudio.h:11387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11387) · [LMX adapter: audio.lm2:44621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44621) · [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78364) · [LMX adapter: audio.lm2:44621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44621)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ae33d21dcffebe79).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L52595)

  **Call shape [`ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L52595):**

  ```lm2
  audio\miniaudio\ma_engine_get_listener_count(input_pEngine)
  ```

  <a id="worked-capi_d741bd2febb61f89"></a>
  **LMX example · `ma_engine_get_listener_count`**

  In a split-screen scene each player has a listening position. Check for two listeners.

  ```lm2
  StereoView:
      const: @audio\miniaudio\ma_engine: engine
      return: int
      run:
          audio\miniaudio\ma_uint32: listeners := audio\miniaudio\ma_engine_get_listener_count(engine)
          return: listeners >= 2
  ```

  An engine with one listener returns false even with stereo output.

  **Implementation in header:** [miniaudio.h:78355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78355) · [LMX adapter: audio.lm2:52583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52583)

  Source: [miniaudio.h:11386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11386) · [LMX adapter: audio.lm2:52583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52583) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:52583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52583)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d741bd2febb61f89).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L44697)

  **Call shape [`ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L44697):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_cone(input_pEngine input_listenerIndex input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78452) · [LMX adapter: audio.lm2:44684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44684)

  Source: [miniaudio.h:11395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11395) · [LMX adapter: audio.lm2:44684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44684) · [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78452) · [LMX adapter: audio.lm2:44684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44684)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6cb0db50a8ac2bfa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L44658)

  **Call shape [`ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L44658):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_direction(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78416) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650)

  Source: [miniaudio.h:11391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11391) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650) · [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78416) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_97c6572ac724f9c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L44665)

  **Call shape [`ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L44665):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_position(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78398) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650)

  Source: [miniaudio.h:11389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11389) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650) · [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78398) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_314be0b86efa28b8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L44672)

  **Call shape [`ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L44672):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_velocity(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78434) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650)

  Source: [miniaudio.h:11393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11393) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650) · [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78434) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a78994b87f7ae6c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L44679)

  **Call shape [`ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L44679):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_world_up(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78482) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650)

  Source: [miniaudio.h:11397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11397) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650) · [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78482) · [LMX adapter: audio.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44650)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e4accfe915e0cc20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L44646)

  **Call shape [`ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L44646):**

  ```lm2
  audio\miniaudio\ma_engine_listener_is_enabled(input_pEngine input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78500) · [LMX adapter: audio.lm2:44638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44638)

  Source: [miniaudio.h:11399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11399) · [LMX adapter: audio.lm2:44638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44638) · [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78500) · [LMX adapter: audio.lm2:44638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44638)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f45c476a014b171f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L47710)

  **Call shape [`ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L47710):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_cone(input_pEngine input_listenerIndex input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78443) · [LMX adapter: audio.lm2:47697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47697)

  Source: [miniaudio.h:11394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11394) · [LMX adapter: audio.lm2:47697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47697) · [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78443) · [LMX adapter: audio.lm2:47697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47697)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8abf044abf7869d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L47727)

  **Call shape [`ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L47727):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_direction(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78407) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714)

  Source: [miniaudio.h:11390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11390) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714) · [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78407) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_775d2ce4a74578c9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L47771)

  **Call shape [`ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L47771):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_enabled(input_pEngine input_listenerIndex input_isEnabled)
  ```

  **Implementation in header:** [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78491) · [LMX adapter: audio.lm2:47762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47762)

  Source: [miniaudio.h:11398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11398) · [LMX adapter: audio.lm2:47762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47762) · [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78491) · [LMX adapter: audio.lm2:47762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47762)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8a5f4fa8d5e4211a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L47737)

  **Call shape [`ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L47737):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_position(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78389) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714)

  Source: [miniaudio.h:11388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11388) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714) · [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78389) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_baf56f70438259d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L47747)

  **Call shape [`ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L47747):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_velocity(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78425) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714)

  Source: [miniaudio.h:11392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11392) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714) · [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78425) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe8667a9570c1ab3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L47757)

  **Call shape [`ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L47757):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_world_up(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78473) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714)

  Source: [miniaudio.h:11396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11396) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714) · [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78473) · [LMX adapter: audio.lm2:47714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47714)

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

- [`audio\ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53145)

  **Call shape [`ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53145):**

  ```lm2
  audio\miniaudio\ma_sound_get_direction_to_listener(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79239) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133)

  Source: [miniaudio.h:11437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11437) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53133)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2ca73dbab0fde1b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53107)

  **Call shape [`ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53107):**

  ```lm2
  audio\miniaudio\ma_sound_get_listener_index(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79222) · [LMX adapter: audio.lm2:53101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53101)

  Source: [miniaudio.h:11436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11436) · [LMX adapter: audio.lm2:53101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53101) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53101)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a91d943b2c7e83d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53113)

  **Call shape [`ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53113):**

  ```lm2
  audio\miniaudio\ma_sound_get_pinned_listener_index(input_pSound)
  ```

  **Implementation in header:** [miniaudio.h:79213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79213) · [LMX adapter: audio.lm2:53101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53101)

  Source: [miniaudio.h:11435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11435) · [LMX adapter: audio.lm2:53101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53101) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11257) · [LMX adapter: audio.lm2:53101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53101)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd8890ac99efa8ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53330)

  **Call shape [`ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53330):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_direction_to_listener(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79988) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318)

  Source: [miniaudio.h:11509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11509) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53318)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a1749ab15da54f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53298)

  **Call shape [`ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53298):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_listener_index(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79983) · [LMX adapter: audio.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53292)

  Source: [miniaudio.h:11508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11508) · [LMX adapter: audio.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53292) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53292)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f0f1836066f14654).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53304)

  **Call shape [`ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53304):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pinned_listener_index(input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:79978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79978) · [LMX adapter: audio.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53292)

  Source: [miniaudio.h:11507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11507) · [LMX adapter: audio.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53292) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11290) · [LMX adapter: audio.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53292)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6948b25c30b56578).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51160)

  **Call shape [`ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51160):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pinned_listener_index(input_pGroup input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79973) · [LMX adapter: audio.lm2:51153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51153)

  Source: [miniaudio.h:11506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11506) · [LMX adapter: audio.lm2:51153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51153) · [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79973) · [LMX adapter: audio.lm2:51153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a9643dde75c98162).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51288)

  **Call shape [`ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51288):**

  ```lm2
  audio\miniaudio\ma_sound_set_pinned_listener_index(input_pSound input_listenerIndex)
  ```

  **Implementation in header:** [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79204) · [LMX adapter: audio.lm2:51281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51281)

  Source: [miniaudio.h:11434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11434) · [LMX adapter: audio.lm2:51281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51281) · [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-79204) · [LMX adapter: audio.lm2:51281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51281)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_df7628aaff151465).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42146)

  **Call shape [`ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42146):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_config_init(input_channelsOut)
  ```

  **Implementation in header:** [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51945) · [LMX adapter: audio.lm2:42141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42141)

  Source: [miniaudio.h:5185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5185) · [LMX adapter: audio.lm2:42141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42141) · [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51945) · [LMX adapter: audio.lm2:42141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42141)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78365e9d774232a9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L54449)

  **Call shape [`ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L54449):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_channel_map(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52100) · [LMX adapter: audio.lm2:54443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54443)

  Source: [miniaudio.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5205) · [LMX adapter: audio.lm2:54443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54443) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:54443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54443)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e10b865fbace0e57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46212)

  **Call shape [`ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46212):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_cone(input_pListener input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52120) · [LMX adapter: audio.lm2:46201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46201)

  Source: [miniaudio.h:5207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5207) · [LMX adapter: audio.lm2:46201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46201) · [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52120) · [LMX adapter: audio.lm2:46201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46201)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4901168c56cec579).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53488)

  **Call shape [`ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53488):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_direction(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52166) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482)

  Source: [miniaudio.h:5211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5211) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3b534c02af444b57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46196)

  **Call shape [`ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46196):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_9ab380350d17bf52"></a>
  **LMX example · `ma_spatializer_listener_get_heap_size`**

  Check whether a six-channel listener fits a 128-byte workspace.

  ```lm2
  ListenerLayout:
      const: @audio\miniaudio\ma_spatializer_listener_config: listener
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_spatializer_listener_get_heap_size(listener, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 128
  ```

  The required size depends on the output layout. Query it again when switching to stereo.

  **Implementation in header:** [miniaudio.h:51993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51993) · [LMX adapter: audio.lm2:46187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46187)

  Source: [miniaudio.h:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5201) · [LMX adapter: audio.lm2:46187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46187) · [miniaudio.h:5183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5183) · [LMX adapter: audio.lm2:46187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46187)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ab380350d17bf52).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53494)

  **Call shape [`ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53494):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_position(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52148) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482)

  Source: [miniaudio.h:5209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5209) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_86f1f8d504d0a7b0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L53468)

  **Call shape [`ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L53468):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_speed_of_sound(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52202) · [LMX adapter: audio.lm2:53462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53462)

  Source: [miniaudio.h:5215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5215) · [LMX adapter: audio.lm2:53462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53462) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53462)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aa430bef239d0bab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53500)

  **Call shape [`ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53500):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_velocity(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52184) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482)

  Source: [miniaudio.h:5213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5213) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b5fe9a3c308ea332).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L53506)

  **Call shape [`ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L53506):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_world_up(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52220) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482)

  Source: [miniaudio.h:5217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5217) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53482)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bd376b9afb7c9343).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L46182)

  **Call shape [`ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L46182):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_init(input_pConfig input_pAllocationCallbacks input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52059) · [LMX adapter: audio.lm2:46170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46170)

  Source: [miniaudio.h:5203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5203) · [LMX adapter: audio.lm2:46170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46170) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46170)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_158170ec807aceec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46165)

  **Call shape [`ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46165):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_init_preallocated(input_pConfig input_pHeap input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52014) · [LMX adapter: audio.lm2:46153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46153)

  Source: [miniaudio.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5202) · [LMX adapter: audio.lm2:46153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46153) · [miniaudio.h:5183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5183) · [LMX adapter: audio.lm2:46153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a8540b12fcf7d285).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53478)

  **Call shape [`ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53478):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_is_enabled(input_pListener)
  ```

  **Implementation in header:** [miniaudio.h:52238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52238) · [LMX adapter: audio.lm2:53472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53472)

  Source: [miniaudio.h:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5219) · [LMX adapter: audio.lm2:53472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53472) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:53472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53472)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67e33591feeab95e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51563)

  **Call shape [`ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51563):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_cone(input_pListener input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52109) · [LMX adapter: audio.lm2:51552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51552)

  Source: [miniaudio.h:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5206) · [LMX adapter: audio.lm2:51552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51552) · [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52109) · [LMX adapter: audio.lm2:51552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51552)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1628cb8c6c563102).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51578)

  **Call shape [`ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51578):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_direction(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52157) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567)

  Source: [miniaudio.h:5210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5210) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b27093219e747017).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51617)

  **Call shape [`ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51617):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_enabled(input_pListener input_isEnabled)
  ```

  **Implementation in header:** [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52229) · [LMX adapter: audio.lm2:51610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51610)

  Source: [miniaudio.h:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5218) · [LMX adapter: audio.lm2:51610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51610) · [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52229) · [LMX adapter: audio.lm2:51610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51610)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c68039c7186015b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51587)

  **Call shape [`ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51587):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_position(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52139) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567)

  Source: [miniaudio.h:5208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5208) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4aaef29ef8c5ba8b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L51547)

  **Call shape [`ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L51547):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_speed_of_sound(input_pListener input_speedOfSound)
  ```

  **Implementation in header:** [miniaudio.h:52193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52193) · [LMX adapter: audio.lm2:51539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51539)

  Source: [miniaudio.h:5214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5214) · [LMX adapter: audio.lm2:51539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51539) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:51539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51539)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_735dc062050d17cc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51596)

  **Call shape [`ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51596):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_velocity(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52175) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567)

  Source: [miniaudio.h:5212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5212) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e276859a4c8f0ccc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L51605)

  **Call shape [`ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L51605):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_world_up(input_pListener input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:52211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52211) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567)

  Source: [miniaudio.h:5216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5216) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:51567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51567)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9474cf2393becd86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51630)

  **Call shape [`ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51630):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_uninit(input_pListener input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:52089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52089) · [LMX adapter: audio.lm2:51622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51622)

  Source: [miniaudio.h:5204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5204) · [LMX adapter: audio.lm2:51622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51622) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:51622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51622)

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

- [`audio\ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42137)

  **Call shape [`ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42137):**

  ```lm2
  audio\miniaudio\ma_spatializer_config_init(input_channelsIn input_channelsOut)
  ```

  **Implementation in header:** [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52250) · [LMX adapter: audio.lm2:42130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42130)

  Source: [miniaudio.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5244) · [LMX adapter: audio.lm2:42130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42130) · [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52250) · [LMX adapter: audio.lm2:42130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e8632896e86651b9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53409)

  **Call shape [`ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53409):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_attenuation_model(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52885) · [LMX adapter: audio.lm2:53403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53403)

  Source: [miniaudio.h:5289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5289) · [LMX adapter: audio.lm2:53403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53403) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53403)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_82e1220098553ced).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46258)

  **Call shape [`ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46258):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_cone(input_pSpatializer input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Implementation in header:** [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53013) · [LMX adapter: audio.lm2:46247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46247)

  Source: [miniaudio.h:5303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5303) · [LMX adapter: audio.lm2:46247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46247) · [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53013) · [LMX adapter: audio.lm2:46247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46247)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_42e42171b9d81275).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53445)

  **Call shape [`ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53445):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_direction(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53095) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439)

  Source: [miniaudio.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5311) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ea7a5598c2636019).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53363)

  **Call shape [`ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53363):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_directional_attenuation_factor(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53059) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  Source: [miniaudio.h:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5307) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f7680dc46890c3bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53369)

  **Call shape [`ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53369):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_doppler_factor(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53041) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  Source: [miniaudio.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5305) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_68463ec0b9f10c57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46148)

  **Call shape [`ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46148):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_b9d51b47c6d6f568"></a>
  **LMX example · `ma_spatializer_get_heap_size`**

  Position one mono source between left and right speakers. Check a 256-byte workspace before creating the spatializer.

  ```lm2
  PlaceSound:
      const: @audio\miniaudio\ma_spatializer_config: monoToStereo
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_spatializer_get_heap_size(monoToStereo, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 256
  ```

  The query sizes the selected layout of one input and two outputs.

  **Implementation in header:** [miniaudio.h:52352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52352) · [LMX adapter: audio.lm2:46139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46139)

  Source: [miniaudio.h:5279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5279) · [LMX adapter: audio.lm2:46139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46139) · [miniaudio.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5242) · [LMX adapter: audio.lm2:46139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46139)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9d51b47c6d6f568).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L53429)

  **Call shape [`ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L53429):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_input_channels(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52858) · [LMX adapter: audio.lm2:53423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53423)

  Source: [miniaudio.h:5286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5286) · [LMX adapter: audio.lm2:53423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53423) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53423)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e6fe9642584220d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L46242)

  **Call shape [`ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L46242):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_master_volume(input_pSpatializer input_pVolume)
  ```

  **Implementation in header:** [miniaudio.h:52849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52849) · [LMX adapter: audio.lm2:46234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46234)

  Source: [miniaudio.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5285) · [LMX adapter: audio.lm2:46234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46234) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:46234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46234)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a1dfde1e6d7ab78e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53375)

  **Call shape [`ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53375):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_max_distance(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52993) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  Source: [miniaudio.h:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5301) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9c8b96516f57451).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53381)

  **Call shape [`ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53381):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_max_gain(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52957) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  Source: [miniaudio.h:5297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5297) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_71747e08d7747322).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53387)

  **Call shape [`ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53387):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_min_distance(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52975) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  Source: [miniaudio.h:5299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5299) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_192fc6c2bb762317).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53393)

  **Call shape [`ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53393):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_min_gain(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52939) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  Source: [miniaudio.h:5295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5295) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fac289ca702cb28a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L53435)

  **Call shape [`ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L53435):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_output_channels(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52867) · [LMX adapter: audio.lm2:53423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53423)

  Source: [miniaudio.h:5287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5287) · [LMX adapter: audio.lm2:53423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53423) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53423)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_358e3ed249959666).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53451)

  **Call shape [`ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53451):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_position(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53077) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439)

  Source: [miniaudio.h:5309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5309) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e95ef7544289afcd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53419)

  **Call shape [`ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53419):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_positioning(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52903) · [LMX adapter: audio.lm2:53413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53413)

  Source: [miniaudio.h:5291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5291) · [LMX adapter: audio.lm2:53413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53413) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53413)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2f366b600d790563).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L46229)

  **Call shape [`ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L46229):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_relative_position_and_direction(input_pSpatializer input_pListener input_pRelativePos input_pRelativeDir)
  ```

  **Implementation in header:** [miniaudio.h:53122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53122) · [LMX adapter: audio.lm2:46217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46217)

  Source: [miniaudio.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5314) · [LMX adapter: audio.lm2:46217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46217) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5199) · [LMX adapter: audio.lm2:46217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09a4343e6e7fa083).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53399)

  **Call shape [`ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53399):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_rolloff(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52921) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  Source: [miniaudio.h:5293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5293) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53357)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_69d4e13c583315b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53457)

  **Call shape [`ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53457):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_velocity(input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:53113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53113) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439)

  Source: [miniaudio.h:5313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5313) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:53439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53439)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6e95a2e5b73334fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L46134)

  **Call shape [`ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L46134):**

  ```lm2
  audio\miniaudio\ma_spatializer_init(input_pConfig input_pAllocationCallbacks input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52446) · [LMX adapter: audio.lm2:46122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46122)

  Source: [miniaudio.h:5281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5281) · [LMX adapter: audio.lm2:46122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46122) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46122)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c73b84bb907b2a3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46117)

  **Call shape [`ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46117):**

  ```lm2
  audio\miniaudio\ma_spatializer_init_preallocated(input_pConfig input_pHeap input_pSpatializer)
  ```

  **Implementation in header:** [miniaudio.h:52374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52374) · [LMX adapter: audio.lm2:46105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46105)

  Source: [miniaudio.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5280) · [LMX adapter: audio.lm2:46105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46105) · [miniaudio.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5242) · [LMX adapter: audio.lm2:46105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46105)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c87aa88681bf0848).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51690)

  **Call shape [`ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51690):**

  ```lm2
  audio\miniaudio\ma_spatializer_process_pcm_frames(input_pSpatializer input_pListener input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52534) · [LMX adapter: audio.lm2:51673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51673)

  Source: [miniaudio.h:5283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5283) · [LMX adapter: audio.lm2:51673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51673) · [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52534) · [LMX adapter: audio.lm2:51673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51673)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b91a456fe125378).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51642)

  **Call shape [`ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51642):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_attenuation_model(input_pSpatializer input_attenuationModel)
  ```

  **Implementation in header:** [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52876) · [LMX adapter: audio.lm2:51635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51635)

  Source: [miniaudio.h:5288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5288) · [LMX adapter: audio.lm2:51635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51635) · [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52876) · [LMX adapter: audio.lm2:51635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51635)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7a554a67d51ccb2b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51501)

  **Call shape [`ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51501):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_cone(input_pSpatializer input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Implementation in header:** [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53002) · [LMX adapter: audio.lm2:51490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51490)

  Source: [miniaudio.h:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5302) · [LMX adapter: audio.lm2:51490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51490) · [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53002) · [LMX adapter: audio.lm2:51490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51490)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e295d892de072637).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51516)

  **Call shape [`ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51516):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_direction(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53086) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505)

  Source: [miniaudio.h:5310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5310) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_606de4b19c90b35a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51406)

  **Call shape [`ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51406):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_directional_attenuation_factor(input_pSpatializer input_directionalAttenuationFactor)
  ```

  **Implementation in header:** [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53050) · [LMX adapter: audio.lm2:51399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51399)

  Source: [miniaudio.h:5306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5306) · [LMX adapter: audio.lm2:51399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51399) · [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53050) · [LMX adapter: audio.lm2:51399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51399)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_775ec5c62b2923e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51417)

  **Call shape [`ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51417):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_doppler_factor(input_pSpatializer input_dopplerFactor)
  ```

  **Implementation in header:** [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53032) · [LMX adapter: audio.lm2:51410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51410)

  Source: [miniaudio.h:5304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5304) · [LMX adapter: audio.lm2:51410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51410) · [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53032) · [LMX adapter: audio.lm2:51410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51410)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_888f654ae1ef9818).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51485)

  **Call shape [`ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51485):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_master_volume(input_pSpatializer input_volume)
  ```

  **Implementation in header:** [miniaudio.h:52840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52840) · [LMX adapter: audio.lm2:51476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51476)

  Source: [miniaudio.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5284) · [LMX adapter: audio.lm2:51476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51476) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:51476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51476)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5a0c7284301dab4e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51428)

  **Call shape [`ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51428):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_max_distance(input_pSpatializer input_maxDistance)
  ```

  **Implementation in header:** [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52984) · [LMX adapter: audio.lm2:51421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51421)

  Source: [miniaudio.h:5300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5300) · [LMX adapter: audio.lm2:51421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51421) · [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52984) · [LMX adapter: audio.lm2:51421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51421)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ecfbe209202cea1b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51439)

  **Call shape [`ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51439):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_max_gain(input_pSpatializer input_maxGain)
  ```

  **Implementation in header:** [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52948) · [LMX adapter: audio.lm2:51432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51432)

  Source: [miniaudio.h:5296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5296) · [LMX adapter: audio.lm2:51432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51432) · [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52948) · [LMX adapter: audio.lm2:51432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51432)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_84f3f9c0f04c2c28).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51450)

  **Call shape [`ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51450):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_min_distance(input_pSpatializer input_minDistance)
  ```

  **Implementation in header:** [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52966) · [LMX adapter: audio.lm2:51443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51443)

  Source: [miniaudio.h:5298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5298) · [LMX adapter: audio.lm2:51443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51443) · [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52966) · [LMX adapter: audio.lm2:51443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51443)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9b9afce00dc5df06).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51461)

  **Call shape [`ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51461):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_min_gain(input_pSpatializer input_minGain)
  ```

  **Implementation in header:** [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52930) · [LMX adapter: audio.lm2:51454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51454)

  Source: [miniaudio.h:5294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5294) · [LMX adapter: audio.lm2:51454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51454) · [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52930) · [LMX adapter: audio.lm2:51454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51454)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ae8d46e9ffdecd32).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51525)

  **Call shape [`ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51525):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_position(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53068) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505)

  Source: [miniaudio.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5308) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_001e7b913ab0ac2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51655)

  **Call shape [`ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51655):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_positioning(input_pSpatializer input_positioning)
  ```

  **Implementation in header:** [miniaudio.h:52894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52894) · [LMX adapter: audio.lm2:51647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51647)

  Source: [miniaudio.h:5290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5290) · [LMX adapter: audio.lm2:51647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51647) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:51647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51647)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77d6b4c5bb2e7c4f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51472)

  **Call shape [`ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51472):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_rolloff(input_pSpatializer input_rolloff)
  ```

  **Implementation in header:** [miniaudio.h:52912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52912) · [LMX adapter: audio.lm2:51465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51465)

  Source: [miniaudio.h:5292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5292) · [LMX adapter: audio.lm2:51465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51465) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:51465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51465)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f1994acc51bdcbba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51534)

  **Call shape [`ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51534):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_velocity(input_pSpatializer input_x input_y input_z)
  ```

  **Implementation in header:** [miniaudio.h:53104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-53104) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505)

  Source: [miniaudio.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5312) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5277) · [LMX adapter: audio.lm2:51505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51505)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2288b7ede4691ce0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51668)

  **Call shape [`ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51668):**

  ```lm2
  audio\miniaudio\ma_spatializer_uninit(input_pSpatializer input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:52477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-52477) · [LMX adapter: audio.lm2:51660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51660)

  Source: [miniaudio.h:5282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5282) · [LMX adapter: audio.lm2:51660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51660) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:51660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51660)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e7b51af7f515e623).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
